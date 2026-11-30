"""Select a fixed image budget by random sampling and embedding clustering.

This program intentionally reads only pool.csv and image pixels. It never reads
labels or verify/hard_from_labels.csv, so hard-sample labels cannot leak into
the selection step.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

# On Windows, the required filename ``select.py`` can shadow Python's standard
# ``select`` extension when pandas/torch imports socket. Preload the standard
# module while this script's directory is temporarily absent from sys.path.
if sys.platform == "win32" and "select" not in sys.modules:
    _script_directory = os.path.dirname(os.path.abspath(__file__))
    _original_sys_path = sys.path.copy()
    try:
        sys.path[:] = [
            entry
            for entry in sys.path
            if os.path.abspath(entry or os.curdir) != _script_directory
        ]
        __import__("select")
    finally:
        sys.path[:] = _original_sys_path

import numpy as np
import pandas as pd
import torch
from PIL import Image
from sklearn.cluster import KMeans
from torch import nn
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms
from torchvision.models import ResNet18_Weights, resnet18


ROOT = Path(__file__).resolve().parent
DEFAULT_POOL = ROOT / "pool.csv"
DEFAULT_IMAGE_DIR = ROOT / "data" / "dem" / "du_lieu" / "images"
DEFAULT_EMBEDDINGS = ROOT / "emb.npy"
DEFAULT_EMBEDDING_INDEX = ROOT / "emb_index.json"
DEFAULT_OUTPUT = ROOT / "evidence" / "selected.csv"
DEFAULT_SEED_OUTPUT = ROOT / "evidence" / "seed_scene_counts.csv"

REQUIRED_POOL_COLUMNS = {"sample_id", "filename", "scene_id", "condition"}
IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


class PoolImageDataset(Dataset[torch.Tensor]):
    def __init__(self, filenames: list[str], image_dir: Path) -> None:
        self.paths = [image_dir / filename for filename in filenames]
        self.transform = transforms.Compose(
            [
                transforms.Resize((224, 224), antialias=True),
                transforms.ToTensor(),
                transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
            ]
        )

    def __len__(self) -> int:
        return len(self.paths)

    def __getitem__(self, index: int) -> torch.Tensor:
        with Image.open(self.paths[index]) as image:
            return self.transform(image.convert("RGB"))


def read_and_validate_pool(pool_path: Path, image_dir: Path, k: int) -> pd.DataFrame:
    pool = pd.read_csv(pool_path, dtype=str)
    missing_columns = REQUIRED_POOL_COLUMNS.difference(pool.columns)
    if missing_columns:
        raise ValueError(f"pool.csv is missing columns: {sorted(missing_columns)}")
    if len(pool) < k:
        raise ValueError(f"Pool has {len(pool)} rows, fewer than K={k}")
    if pool["sample_id"].duplicated().any():
        duplicates = pool.loc[pool["sample_id"].duplicated(), "sample_id"].tolist()
        raise ValueError(f"Duplicate sample_id values: {duplicates}")

    missing_images = [
        filename
        for filename in pool["filename"].tolist()
        if not (image_dir / filename).is_file()
    ]
    if missing_images:
        preview = ", ".join(missing_images[:5])
        raise FileNotFoundError(f"Missing {len(missing_images)} images, e.g. {preview}")
    return pool


def embedding_index(pool: pd.DataFrame) -> list[dict[str, str]]:
    return pool[["sample_id", "filename"]].to_dict(orient="records")


def cache_is_valid(
    embeddings_path: Path,
    index_path: Path,
    expected_index: list[dict[str, str]],
) -> bool:
    if not embeddings_path.is_file() or not index_path.is_file():
        return False
    try:
        saved_index = json.loads(index_path.read_text(encoding="utf-8"))
        embeddings = np.load(embeddings_path, mmap_mode="r")
    except (OSError, ValueError, json.JSONDecodeError):
        return False
    return saved_index == expected_index and embeddings.shape == (len(expected_index), 512)


def compute_embeddings(
    pool: pd.DataFrame,
    image_dir: Path,
    embeddings_path: Path,
    index_path: Path,
    batch_size: int,
) -> np.ndarray:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Computing embeddings on {device} ...")

    # IMAGENET1K_V1 is fixed by the protocol. Replacing fc with Identity returns
    # the 512-dimensional feature vector immediately before classification.
    model = resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
    model.fc = nn.Identity()
    model.eval().to(device)

    dataset = PoolImageDataset(pool["filename"].tolist(), image_dir)
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=False, num_workers=0)
    batches: list[np.ndarray] = []

    with torch.inference_mode():
        for batch_number, batch in enumerate(loader, start=1):
            features = model(batch.to(device))
            features = torch.nn.functional.normalize(features, p=2, dim=1)
            batches.append(features.cpu().numpy().astype(np.float32, copy=False))
            print(f"  batch {batch_number}/{len(loader)}", end="\r", flush=True)

    embeddings = np.concatenate(batches, axis=0)
    if embeddings.shape != (len(pool), 512):
        raise RuntimeError(f"Unexpected embedding shape: {embeddings.shape}")

    embeddings_path.parent.mkdir(parents=True, exist_ok=True)
    np.save(embeddings_path, embeddings)
    index_path.write_text(
        json.dumps(embedding_index(pool), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\nSaved embeddings to {embeddings_path}")
    return embeddings


def load_or_compute_embeddings(
    pool: pd.DataFrame,
    image_dir: Path,
    embeddings_path: Path,
    index_path: Path,
    batch_size: int,
    force: bool,
) -> np.ndarray:
    expected_index = embedding_index(pool)
    if not force and cache_is_valid(embeddings_path, index_path, expected_index):
        print(f"Using cached embeddings from {embeddings_path}")
        return np.load(embeddings_path)
    return compute_embeddings(
        pool, image_dir, embeddings_path, index_path, batch_size
    )


def select_indices(
    embeddings: np.ndarray, k: int, seed: int
) -> tuple[list[int], list[int]]:
    rng = np.random.default_rng(seed)
    baseline = rng.choice(len(embeddings), k, replace=False).tolist()

    kmeans = KMeans(n_clusters=k, random_state=seed, n_init=10).fit(embeddings)
    representatives: list[tuple[int, int, int]] = []
    for cluster_id in range(k):
        members = np.flatnonzero(kmeans.labels_ == cluster_id)
        distances = np.linalg.norm(
            embeddings[members] - kmeans.cluster_centers_[cluster_id], axis=1
        )
        representative = int(members[int(np.argmin(distances))])
        representatives.append((cluster_id, len(members), representative))

    # The protocol ranks proposed samples by decreasing cluster size. Cluster ID
    # is a deterministic tie-breaker when two clusters have the same size.
    representatives.sort(key=lambda item: (-item[1], item[0]))
    proposed = [representative for _, _, representative in representatives]
    return baseline, proposed


def selected_rows(
    pool: pd.DataFrame,
    method: str,
    indices: list[int],
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for rank, index in enumerate(indices, start=1):
        item = pool.iloc[index]
        rows.append(
            {
                "method": method,
                "rank": rank,
                "sample_id": item["sample_id"],
                "verified": "",
                "reference": "",
                "scene_id": item["scene_id"],
            }
        )
    return rows


def write_selected(
    pool: pd.DataFrame,
    baseline: list[int],
    proposed: list[int],
    output_path: Path,
) -> None:
    rows = selected_rows(pool, "baseline", baseline)
    rows.extend(selected_rows(pool, "proposed", proposed))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(output_path, index=False, encoding="utf-8")
    print(f"Wrote {len(rows)} rows to {output_path}")


def run_seed_sweep(
    pool: pd.DataFrame,
    embeddings: np.ndarray,
    k: int,
    output_path: Path,
) -> None:
    rows: list[dict[str, int | str]] = []
    for seed in range(10):
        baseline, proposed = select_indices(embeddings, k, seed)
        for method, indices in (("baseline", baseline), ("proposed", proposed)):
            scene_count = int(pool.iloc[indices]["scene_id"].nunique())
            rows.append(
                {"seed": seed, "method": method, "scene_count": scene_count}
            )

    results = pd.DataFrame(rows)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(output_path, index=False, encoding="utf-8")
    print(f"Wrote seed sweep to {output_path}")
    for method in ("baseline", "proposed"):
        values = results.loc[results["method"] == method, "scene_count"].to_numpy()
        print(f"{method}: {values.mean():.2f} +/- {values.std(ddof=0):.2f} scenes")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=16)
    parser.add_argument("--k", type=int, default=20)
    parser.add_argument("--pool", type=Path, default=DEFAULT_POOL)
    parser.add_argument("--image-dir", type=Path, default=DEFAULT_IMAGE_DIR)
    parser.add_argument("--embeddings", type=Path, default=DEFAULT_EMBEDDINGS)
    parser.add_argument("--embedding-index", type=Path, default=DEFAULT_EMBEDDING_INDEX)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--force-embeddings", action="store_true")
    parser.add_argument(
        "--seed-sweep",
        action="store_true",
        help="Also evaluate scene coverage for seeds 0 through 9.",
    )
    parser.add_argument("--seed-output", type=Path, default=DEFAULT_SEED_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.k <= 0:
        raise ValueError("K must be positive")
    if args.batch_size <= 0:
        raise ValueError("batch size must be positive")

    pool = read_and_validate_pool(args.pool, args.image_dir, args.k)
    embeddings = load_or_compute_embeddings(
        pool,
        args.image_dir,
        args.embeddings,
        args.embedding_index,
        args.batch_size,
        args.force_embeddings,
    )
    baseline, proposed = select_indices(embeddings, args.k, args.seed)
    write_selected(pool, baseline, proposed, args.output)

    print(
        f"seed={args.seed}, K={args.k}, "
        f"baseline scenes={pool.iloc[baseline]['scene_id'].nunique()}, "
        f"proposed scenes={pool.iloc[proposed]['scene_id'].nunique()}"
    )
    if args.seed_sweep:
        run_seed_sweep(pool, embeddings, args.k, args.seed_output)


if __name__ == "__main__":
    main()
