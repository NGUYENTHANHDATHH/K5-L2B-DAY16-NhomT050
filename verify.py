"""P4 - Kiem chung: pHash cac cap, kiem bang mat, dien verified, tinh chi so, luoi anh.

Thu tu chay (tu goc repo):

    # 1. Chot nguong pHash TRUOC khi xem ket qua that (5 cap cung clip, 5 cap khac clip)
    python verify.py calibrate

    # 2. pHash 190 cap moi cach + luoi 4x5 + anh ghep cac cap can xem bang mat
    python verify.py pairs

    # 3. Xem tung anh trong evidence/pair_review/, ghi quyet dinh vao evidence/pair_review.csv
    #    (cot confirmed = true/false). Sau do:
    python verify.py finalize

    # Chi so khong can anh (scene_id, mau kho, phu dieu kien, 10 seed):
    python verify.py metrics

Script chi DOC nhan (verify/hard_from_labels.csv) sau khi select.py da chon xong;
select.py khong bao gio doc tep nay.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import random
import statistics
import sys
from pathlib import Path

# The repo's select.py shadows the stdlib ``select`` module (imported by socket via
# scipy, which imagehash needs). verify.py imports nothing local, so drop its folder.
_HERE = str(Path(__file__).resolve().parent)
sys.path[:] = [p for p in sys.path if str(Path(p or ".").resolve()) != _HERE]

ROOT = Path(__file__).resolve().parent
POOL = ROOT / "pool.csv"
SELECTED = ROOT / "evidence" / "selected.csv"
HARD = ROOT / "verify" / "hard_from_labels.csv"
SEEDS = ROOT / "evidence" / "seed_scene_counts.csv"
PAIRS = ROOT / "evidence" / "pairs.csv"
CANDIDATES = ROOT / "evidence" / "pair_candidates.csv"
REVIEW = ROOT / "evidence" / "pair_review.csv"
REVIEW_DIR = ROOT / "evidence" / "pair_review"
CALIBRATION = ROOT / "evidence" / "phash_calibration.csv"
OVERRIDES = ROOT / "verify" / "visual_overrides.csv"
VISUAL = ROOT / "verify" / "visual_check.csv"
METRICS = ROOT / "evidence" / "metrics.md"
IMAGE_DIR = ROOT / "data" / "dem" / "du_lieu" / "images"
THRESHOLD = 10          # chot truoc khi co ket qua that (xem plan, muc "Gan trung")
METHODS = ("baseline", "proposed")


# ------------------------------------------------------------------ I/O

def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def load_pool() -> dict[str, dict[str, str]]:
    return {r["sample_id"]: r for r in read_csv(POOL)}


def load_selected() -> dict[str, list[dict[str, str]]]:
    rows = read_csv(SELECTED)
    out = {m: sorted((r for r in rows if r["method"] == m), key=lambda r: int(r["rank"])) for m in METHODS}
    for m, items in out.items():
        if not items:
            sys.exit(f"selected.csv khong co dong nao cho method={m}.")
    return out


def image_path(pool: dict, sample_id: str, image_dir: Path) -> Path:
    path = image_dir / pool[sample_id]["filename"]
    if not path.is_file():
        sys.exit(f"Khong thay anh {path}. Giai nen dem.zip vao data/dem/ hoac dung --image-dir.")
    return path


def phash(path: Path):
    import imagehash
    from PIL import Image
    with Image.open(path) as im:
        return imagehash.phash(im.convert("RGB"))


# ------------------------------------------------------------- drawing

def thumb(path: Path, size=(320, 180)):
    from PIL import Image
    with Image.open(path) as im:
        im = im.convert("RGB")
        im.thumbnail(size)
        canvas = Image.new("RGB", size, (20, 20, 20))
        canvas.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2))
        return canvas


def draw_grid(items: list[dict], pool: dict, image_dir: Path, out: Path, title: str) -> None:
    from PIL import Image, ImageDraw
    cols, tw, th, cap = 5, 320, 180, 34
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + cap) + 30), (255, 255, 255))
    draw = ImageDraw.Draw(sheet)
    draw.text((8, 8), title, fill=(0, 0, 0))
    for n, item in enumerate(items):
        x, y = (n % cols) * tw, 30 + (n // cols) * (th + cap)
        sheet.paste(thumb(image_path(pool, item["sample_id"], image_dir)), (x, y))
        draw.text((x + 4, y + th + 2), f"#{item['rank']} {item['sample_id']}", fill=(0, 0, 0))
        draw.text((x + 4, y + th + 17), item["scene_id"], fill=(90, 90, 90))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


def draw_pair(left: str, right: str, pool: dict, image_dir: Path, out: Path, caption: str) -> None:
    from PIL import Image, ImageDraw
    size = (640, 360)
    sheet = Image.new("RGB", (size[0] * 2, size[1] + 40), (255, 255, 255))
    for n, sid in enumerate((left, right)):
        sheet.paste(thumb(image_path(pool, sid, image_dir), size), (n * size[0], 40))
    ImageDraw.Draw(sheet).text((8, 8), caption, fill=(0, 0, 0))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


# ------------------------------------------------------------ commands

def cmd_calibrate(args) -> None:
    """5 cap cung clip (cung scene_id) va 5 cap khac clip trong kho, seed 16."""
    pool = load_pool()
    rng = random.Random(16)
    by_scene: dict[str, list[str]] = {}
    for sid, r in pool.items():
        by_scene.setdefault(r["scene_id"], []).append(sid)
    multi = sorted(s for s, ids in by_scene.items() if len(ids) >= 2)
    same = [tuple(sorted(rng.sample(by_scene[s], 2))) for s in rng.sample(multi, 5)]
    ids = sorted(pool)
    diff = []
    while len(diff) < 5:
        a, b = rng.sample(ids, 2)
        if pool[a]["scene_id"] != pool[b]["scene_id"]:
            diff.append(tuple(sorted((a, b))))
    rows = []
    for kind, pairs in (("same_clip", same), ("diff_clip", diff)):
        for a, b in pairs:
            d = phash(image_path(pool, a, args.image_dir)) - phash(image_path(pool, b, args.image_dir))
            rows.append({"kind": kind, "left_id": a, "right_id": b, "phash_dist": d})
            print(f"{kind:9} {a} {b}  pHash={d}")
    write_csv(CALIBRATION, ["kind", "left_id", "right_id", "phash_dist"], rows)
    same_d = [r["phash_dist"] for r in rows if r["kind"] == "same_clip"]
    diff_d = [r["phash_dist"] for r in rows if r["kind"] == "diff_clip"]
    print(f"\ncung clip: {min(same_d)}..{max(same_d)}   khac clip: {min(diff_d)}..{max(diff_d)}")
    print(f"Nguong mac dinh {THRESHOLD}. Neu doi, ghi ly do vao README TRUOC khi chay 'pairs'.")
    print(f"Da ghi {CALIBRATION.relative_to(ROOT)}")


def cmd_pairs(args) -> None:
    pool, selected = load_pool(), load_selected()
    hashes, rows = {}, []
    for method, items in selected.items():
        draw_grid(items, pool, args.image_dir, ROOT / "evidence" / f"grid_{method}.png",
                  f"{method}: {len(items)} anh (rank, sample_id, scene_id)")
        for it in items:
            sid = it["sample_id"]
            if sid not in hashes:
                hashes[sid] = phash(image_path(pool, sid, args.image_dir))
        for a, b in itertools.combinations(items, 2):
            d = hashes[a["sample_id"]] - hashes[b["sample_id"]]
            same = a["scene_id"] == b["scene_id"]
            rows.append({"method": method, "left_id": a["sample_id"], "right_id": b["sample_id"],
                         "phash_dist": d, "same_scene": str(same).lower(),
                         "needs_review": str(d <= args.threshold or same).lower()})
    write_csv(CANDIDATES, ["method", "left_id", "right_id", "phash_dist", "same_scene", "needs_review"], rows)
    review = [r for r in rows if r["needs_review"] == "true"]
    for r in review:
        draw_pair(r["left_id"], r["right_id"], pool, args.image_dir,
                  REVIEW_DIR / f"{r['method']}_{r['left_id']}_{r['right_id']}.png",
                  f"{r['method']}  {r['left_id']} vs {r['right_id']}  pHash={r['phash_dist']}  "
                  f"cung scene_id={r['same_scene']}")
    if not REVIEW.exists():
        write_csv(REVIEW, ["method", "left_id", "right_id", "phash_dist", "same_scene", "confirmed", "note"],
                  [{**{k: r[k] for k in ("method", "left_id", "right_id", "phash_dist", "same_scene")},
                    "confirmed": "", "note": ""} for r in review])
        print(f"Da tao {REVIEW.relative_to(ROOT)}: dien confirmed=true/false sau khi xem anh.")
    else:
        print(f"{REVIEW.relative_to(ROOT)} da ton tai, khong ghi de.")
    for m in METHODS:
        n = sum(1 for r in rows if r["method"] == m)
        k = sum(1 for r in review if r["method"] == m)
        print(f"{m}: {n} cap, {k} cap can xem bang mat")
    print("Luoi anh: evidence/grid_baseline.png, evidence/grid_proposed.png")
    print(f"Anh ghep can xem: {REVIEW_DIR.relative_to(ROOT)}/")


def fill_verified(selected: dict[str, list[dict[str, str]]]) -> dict[str, list[dict[str, str]]]:
    """verified = is_hard tu nhan, sau do ap dung cac dieu chinh bang mat (neu co)."""
    hard = {r["sample_id"]: r["is_hard"].strip().lower() for r in read_csv(HARD)}
    overrides = {}
    if OVERRIDES.exists():
        overrides = {r["sample_id"]: r for r in read_csv(OVERRIDES)}
    checked = {}
    if VISUAL.exists():
        checked = {r["sample_id"]: r["visual_confirmed"].strip().lower() for r in read_csv(VISUAL)}
    for items in selected.values():
        for it in items:
            sid = it["sample_id"]
            if sid not in hard:
                sys.exit(f"{sid} khong co trong {HARD.relative_to(ROOT)}.")
            value, ref = hard[sid], "verify/hard_from_labels.csv"
            if value == "true":
                if checked.get(sid) == "true":
                    ref = "verify/hard_from_labels.csv; xem bang mat: verify/visual_check.csv"
                elif checked.get(sid) == "false" and sid not in overrides:
                    sys.exit(f"{sid}: visual_check.csv noi khong thay VRU nho; ghi vao visual_overrides.csv.")
            if sid in overrides:
                value = overrides[sid]["verified"].strip().lower()
                ref = f"verify/visual_overrides.csv ({overrides[sid].get('note', '').strip()})"
            if value not in ("true", "false"):
                sys.exit(f"{sid}: verified phai la true/false, nhan {value!r}.")
            it["verified"], it["reference"] = value, ref
    rows = [it for m in METHODS for it in selected[m]]
    write_csv(SELECTED, ["method", "rank", "sample_id", "verified", "reference", "scene_id"], rows)
    return selected


def frac(num: int, den: int) -> str:
    return f"{num}/{den} ({num / den:.0%})" if den else f"{num}/0"


def compute_metrics(selected, pool, pairs_rows=None) -> str:
    hard_all = read_csv(HARD)
    pool_hard = sum(r["is_hard"].strip().lower() == "true" for r in hard_all)
    night_pool = sum(r["condition"] == "night" for r in pool.values())
    rain_pool = len(pool) - night_pool
    pool_scenes = len({r["scene_id"] for r in pool.values()})
    lines = ["| Chi so | Cach tinh | Ngau nhien | De xuat | Muc nen cua kho |", "|---|---|---|---|---|"]
    vals = {}
    for m in METHODS:
        items = selected[m]
        k = len(items)
        conds = [pool[it["sample_id"]]["condition"] for it in items]
        vals[m] = {
            "scene": f"{len({it['scene_id'] for it in items})}/{k}",
            "hard": frac(sum(it["verified"] == "true" for it in items), k),
            "cond": f"{conds.count('night')} / {k - conds.count('night')}",
            "dup": "chua kiem",
        }
        if pairs_rows is not None:
            mine = [r for r in pairs_rows if r["method"] == m]
            vals[m]["dup"] = f"{sum(r['near_duplicate'] == 'true' for r in mine)}/{len(mine)}"
    seed_line = ""
    if SEEDS.exists():
        sr = read_csv(SEEDS)
        s = {}
        for m in METHODS:
            v = [int(r["scene_count"]) for r in sr if r["method"] == m]
            s[m] = f"{statistics.mean(v):.1f} ± {statistics.pstdev(v):.2f} (n={len(v)})"
        seed_line = f"| Thu thach: 10 seed | TB ± do lech chuan so scene_id | {s['baseline']} | {s['proposed']} | — |"
    b, p = vals["baseline"], vals["proposed"]
    lines += [
        f"| So nhom canh | So scene_id khac nhau / K | {b['scene']} | {p['scene']} | {pool_scenes} scene_id trong kho |",
        f"| Cap gan trung | near_duplicate=true / so cap da kiem | {b['dup']} | {p['dup']} | — |",
        f"| Ty le mau kho | verified=true / K | {b['hard']} | {p['hard']} | {frac(pool_hard, len(hard_all))} |",
        f"| Phu dieu kien | so anh dem / so anh mua | {b['cond']} | {p['cond']} | {night_pool} / {rain_pool} |",
    ]
    if seed_line:
        lines.append(seed_line)
    return "\n".join(lines)


def cmd_metrics(_args, pairs_rows=None) -> None:
    pool = load_pool()
    selected = fill_verified(load_selected())
    table = compute_metrics(selected, pool, pairs_rows)
    METRICS.write_text("# Bang chi so (P4)\n\n" + table + "\n", encoding="utf-8")
    print(table)
    print(f"\nDa ghi {METRICS.relative_to(ROOT)} va cot verified trong {SELECTED.relative_to(ROOT)}.")
    hard_sel = {it["sample_id"] for m in METHODS for it in selected[m] if it["verified"] == "true"}
    seen = {r["sample_id"] for r in read_csv(VISUAL)} if VISUAL.exists() else set()
    unchecked = sorted(hard_sel - seen)
    if unchecked:
        print(f"Nho: {len(unchecked)} anh verified=true chua xem bang mat ({', '.join(unchecked)}).")
    if unchecked and not OVERRIDES.exists():
        print("Nho: verified dang lay tu nhan. Xem anh; neu nguoi nho khong that su co trong anh, "
              "ghi vao verify/visual_overrides.csv (sample_id,verified,note) roi chay lai.")


def cmd_finalize(args) -> None:
    if not CANDIDATES.exists() or not REVIEW.exists():
        sys.exit("Chay 'python verify.py pairs' truoc.")
    cands = read_csv(CANDIDATES)
    review = {(r["method"], r["left_id"], r["right_id"]): r for r in read_csv(REVIEW)}
    pending = [k for k, r in review.items() if r["confirmed"].strip().lower() not in ("true", "false")]
    if pending:
        sys.exit(f"{len(pending)} cap chua co quyet dinh trong pair_review.csv, vi du {pending[0]}.")
    selected_ids = {m: {it["sample_id"] for it in items} for m, items in load_selected().items()}
    rows = []
    for c in cands:
        key = (c["method"], c["left_id"], c["right_id"])
        if c["left_id"] not in selected_ids[c["method"]] or c["right_id"] not in selected_ids[c["method"]]:
            sys.exit(f"Cap {key} khong khop selected.csv; chay lai 'pairs'.")
        if c["needs_review"] == "true":
            if key not in review:
                sys.exit(f"Cap {key} can xem nhung thieu trong pair_review.csv.")
            dup = review[key]["confirmed"].strip().lower()
            ref = f"evidence/pair_review/{c['method']}_{c['left_id']}_{c['right_id']}.png"
        else:
            dup, ref = "false", f"evidence/pair_candidates.csv (pHash={c['phash_dist']}>{args.threshold})"
        rows.append({"method": c["method"], "left_id": c["left_id"], "right_id": c["right_id"],
                     "near_duplicate": dup, "reference": ref})
    write_csv(PAIRS, ["method", "left_id", "right_id", "near_duplicate", "reference"], rows)
    print(f"Da ghi {PAIRS.relative_to(ROOT)}: {len(rows)} cap.\n")
    cmd_metrics(args, rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["calibrate", "pairs", "finalize", "metrics"])
    ap.add_argument("--image-dir", type=Path, default=IMAGE_DIR)
    ap.add_argument("--threshold", type=int, default=THRESHOLD)
    args = ap.parse_args()
    {"calibrate": cmd_calibrate, "pairs": cmd_pairs, "finalize": cmd_finalize, "metrics": cmd_metrics}[args.command](args)


if __name__ == "__main__":
    main()
