"""Sinh data_manifest.csv cho 200 ảnh trong pool.csv, theo bảng ánh xạ cột trong hướng dẫn nhóm."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "dem" / "du_lieu"
CHECKED_ON, CHECKED_BY = "2026-11-30", "Dat"
COLS = ["sample_id", "source_name", "source_url", "source_version", "source_item_id", "access_date",
        "license_ref", "rights_status", "approved_use", "rights_checked_on", "rights_checked_by",
        "share_allowed", "transformations", "checksum", "role", "group_id"]

with open(DATA / "nguon_anh.csv", encoding="utf-8-sig", newline="") as f:
    src = {r["filename"]: r for r in csv.DictReader(f)}


def scene_id(name):
    parts = Path(name).stem.split("_")
    if parts[0] == "dem":  # dem_001_04d9145e_500_clip_... -> 04d9145e_500
        return f"{parts[2]}_{parts[3]}"
    return parts[2].split("-")[0]  # mua_005_06791257-f88c4bac -> 06791257


assert scene_id("dem_001_04d9145e_500_clip_024_0172_0180_Y_frame_0.jpg") == "04d9145e_500"
assert scene_id("mua_005_06791257-f88c4bac.jpg") == "06791257"

rows = []
for img in sorted((DATA / "images").glob("*.jpg")):  # kho = các ảnh còn lại trong thư mục
    name = img.name
    s = src[name]
    sha = hashlib.sha256(img.read_bytes()).hexdigest()
    assert sha == s["sha256"], f"sha256 lệch: {name}"
    p = {"condition": name[:3], "scene_id": scene_id(name)}
    rows.append({
        "sample_id": "_".join(name.split("_")[:2]),
        "source_name": s["dataset"],
        "source_url": s["source_url"],
        "source_version": "RoadBuddy Training Data V2" if p["condition"] == "dem" else "BDD100K",
        "source_item_id": s["original_path"],
        "access_date": CHECKED_ON,
        "license_ref": f"{s['license']}; {s['license_url']}",
        "rights_status": "allowed",
        "approved_use": "lab, phi thương mại",
        "rights_checked_on": CHECKED_ON,
        "rights_checked_by": CHECKED_BY,
        "share_allowed": "yes" if p["condition"] == "dem" else "review",
        "transformations": "CVAT polygon -> YOLO seg; resize 224 khi tính embedding",
        "checksum": sha,
        "role": "pool",
        "group_id": p["scene_id"],
    })

assert len(rows) == 200 and len({r["sample_id"] for r in rows}) == 200
with open(ROOT / "data_manifest.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
print(f"data_manifest.csv: {len(rows)} dòng, sha256 khớp cả {len(rows)} ảnh")
