"""Sinh verify/hard_from_labels.csv. Chỉ P4 dùng; select.py không được đọc tệp này.
Mẫu khó: có ít nhất 1 Pedestrian/Motorcyclist/Cyclist (lớp 8, 5, 7) với box cao < 5% chiều cao ảnh;
box lấy từ min/max của polygon (tọa độ YOLO đã chuẩn hóa nên so thẳng với 0.05)."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent.parent
LABELS = ROOT / "data" / "dem" / "du_lieu" / "labels"
VRU, MAX_H = {5, 7, 8}, 0.05


def n_small_vru(label_file):
    n = 0
    for line in label_file.read_text(encoding="utf-8").splitlines():
        v = line.split()
        if v and int(v[0]) in VRU:
            ys = [float(y) for y in v[2::2]]
            n += max(ys) - min(ys) < MAX_H
    return n


# tự kiểm: 1 người nhỏ (cao 0.03), 1 người lớn (cao 0.2), 1 xe con nhỏ -> 1
_t =ROOT / "verify" / "_selfcheck.txt"
_t.write_text("8 0.1 0.50 0.2 0.53 0.1 0.52\n8 0.1 0.1 0.2 0.3\n0 0 0 1 0.01\n", encoding="utf-8")
assert n_small_vru(_t) == 1
_t.unlink()

rows = []
for f in sorted(LABELS.glob("*.txt")):
    n = n_small_vru(f)
    rows.append(["_".join(f.stem.split("_")[:2]), "true" if n else "false", n])

with open(ROOT / "verify" / "hard_from_labels.csv", "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["sample_id", "is_hard", "n_small_vru"])
    w.writerows(rows)

for cond in ("dem", "mua"):
    sub = [r for r in rows if r[0].startswith(cond)]
    print(f"{cond}: {sum(r[1] == 'true' for r in sub)}/{len(sub)} ảnh khó")
print(f"Mức nền cả kho: {sum(r[1] == 'true' for r in rows)}/{len(rows)}")
