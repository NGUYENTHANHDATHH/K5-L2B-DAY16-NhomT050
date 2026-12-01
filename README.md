# Day 16 · Đề C · Chọn mẫu đa dạng trong ngân sách gán nhãn

So sánh hai cách chọn cùng số ảnh. Đo mức đa dạng và xem mỗi cách còn giữ được bao nhiêu mẫu khó. Đây là bài làm theo nhóm.

## Nộp bài theo 4 bước

1. Sao chép cả thư mục mẫu của đề C. Giữ nguyên tên tệp và tiêu đề cột CSV.
2. Mở `submission.json`. Điền mã nhóm vào `group_id` và cấu hình thử nghiệm vào mục `protocol`. Giữ nguyên `schema` và `track`. Đổi `status` thành `completed` nếu đã hoàn thành, hoặc `partial` nếu nộp phần đã làm. Với bài chạy lỗi, ghi bước lỗi, log và hướng sửa trong báo cáo.
3. Điền `data_manifest.csv` và các bảng trong `evidence/` rồi lưu CSV dạng UTF-8. Hoàn thành phần **Khung báo cáo nộp bài** bên dưới.
4. Chuẩn bị một link repo hoặc notebook mà người chấm có quyền xem. Đặt README, JSON và CSV cùng bài nộp. Nếu dùng notebook, đính kèm hoặc liên kết tới các tệp minh chứng từ notebook. Xem thông báo của Lab Coach về kênh nộp, thời hạn và ai cần gửi link.

## Cách làm và ghi kết quả

- Chốt `K` trong khoảng **15–25 ảnh** và dùng cùng kho cho cả hai cách. Đối chứng có thể chọn ngẫu nhiên hoặc chỉ chọn theo điểm tin cậy thấp.
- Điền `evidence/selected.csv`. Ghi `method=baseline` hoặc `method=proposed`, đánh `rank` từ 1 đến `K` cho mỗi cách. `verified=true` khi đã xác minh ảnh là mẫu khó, `false` khi đã kiểm và ảnh không khó. Dùng `scene_id=unknown` nếu chưa xác định được cảnh.
- Trong `evidence/pairs.csv`, cả `left_id` và `right_id` phải có trong `selected.csv` với cùng `method`. Ghi mỗi cặp một lần. Cùng cách lấy và kiểm cặp cho hai phương pháp. Nếu chỉ kiểm một phần, ghi số cặp đã kiểm của mỗi cách.
- Báo số nhóm cảnh, số cặp gần trùng trên số cặp đã kiểm và tỷ lệ mẫu khó. Hiển thị các ảnh đã chọn bằng tư liệu được phép chia sẻ. Dùng nhãn hoặc nhận xét độc lập để kiểm chứng độ đa dạng.

## Các cột dễ nhầm

| Trường | Cách điền |
| --- | --- |
| `group_id` | Trong `submission.json` là mã **nhóm học viên**. Trong `data_manifest.csv` là mã **cảnh, chuyến, phiên thu hoặc người tham gia** dùng để gom mẫu liên quan. Dùng `unknown` khi chưa xác định. |
| `sample_id`, `source_item_id` | `sample_id` là mã nhóm đặt để nối manifest với các bảng minh chứng. `source_item_id` là mã mẫu tại nguồn. |
| `role` | `train` = huấn luyện, `dev` = phát triển, `pool` = kho ứng viên hoặc nguồn đang phân tích, `test` = kiểm tra độc lập, `excluded` = loại khỏi thử nghiệm. Mẫu trong danh sách đã chọn phải thuộc `pool`. Tách các nhóm mẫu liên quan khi chúng thuộc những tập cần độc lập. |
| Quyền sử dụng | Ghi nguồn, URL, giấy phép hoặc điều khoản dùng, mục đích dùng, ngày và người kiểm quyền. `rights_status` dùng `allowed`, `review` hoặc `blocked`. `share_allowed` dùng `yes`, `no` hoặc `review`. Đưa mẫu chưa rõ quyền dùng vào `excluded`. Chỉ chia sẻ tư liệu gốc khi có quyền chia sẻ. |
| `seed`, `reference` | `seed` là số nguyên để có thể lặp lại lựa chọn ngẫu nhiên. Dùng `null` cho cách chạy tất định. `reference` ghi vị trí bằng chứng đã kiểm trong báo cáo hoặc tệp được phép chia sẻ. Các cờ trong CSV dùng `true` hoặc `false`. |

## Ví dụ điền mẫu

Các ID, số liệu và nguồn dưới đây là dữ liệu giả lập. Khi nộp, thay bằng dữ liệu của nhóm.

`submission.json`

```json
{
  "schema": "day16-codex-v1",
  "group_id": "NHOM-DEMO",
  "track": "C",
  "status": "completed",
  "protocol": {
    "pool": "kho-demo-v1",
    "evaluation_unit": "image",
    "baseline": {
      "name": "Chọn ngẫu nhiên",
      "seed": 16
    },
    "proposed": {
      "name": "Chọn từ nhiều cụm ảnh",
      "seed": 16
    },
    "split_rule": "Cả hai cách chọn từ cùng kho ứng viên.",
    "verification_rule": "Dùng nhãn xem lại bằng mắt để xác nhận cảnh và các mẫu khó.",
    "k": 15,
    "pair_review_rule": "Lấy cùng số cặp theo một quy tắc cho mỗi cách rồi kiểm bằng mắt.",
    "hard_sample_rule": "Mẫu khó có đối tượng mục tiêu bị che khuất một phần."
  }
}
```

`data_manifest.csv` minh họa một dòng. Thêm một dòng cho mỗi mẫu dùng trong các bảng minh chứng.

```csv
sample_id,source_name,source_url,source_version,source_item_id,access_date,license_ref,rights_status,approved_use,rights_checked_on,rights_checked_by,share_allowed,transformations,checksum,role,group_id
img-01,DuLieuDemo,https://example.org/day16-demo,v1,goc-01,2026-11-29,Giay-phep-demo,allowed,lab,2026-11-29,Nguoi-kiem-demo,no,none,,pool,scene-01
```

Bảng `selected.csv` trích hai dòng đầu của mỗi cách. Với `K=15`, tiếp tục điền hạng 3 đến 15 cho mỗi cách, rồi thêm các cặp thực sự đã kiểm.

`evidence/selected.csv`

```csv
method,rank,sample_id,verified,reference,scene_id
baseline,1,img-01,true,README.md,scene-01
baseline,2,img-02,false,README.md,scene-01
proposed,1,img-16,true,README.md,scene-08
proposed,2,img-17,false,README.md,scene-09
```

`evidence/pairs.csv`

```csv
method,left_id,right_id,near_duplicate,reference
baseline,img-01,img-02,true,README.md
proposed,img-16,img-17,false,README.md
```

Trong các dòng minh họa, cặp đối chứng gần trùng còn cặp đề xuất không gần trùng. Tính tỷ lệ mẫu khó và số nhóm cảnh sau khi điền đủ danh sách của hai cách.

## Khung báo cáo nộp bài

Điền nội dung thật dưới từng mục sau.

### Vấn đề và nghiên cứu

- **Phạm vi bài toán**: Từ kho ứng viên gồm **200 ảnh** lái xe trong điều kiện ánh sáng yếu và thời tiết xấu (`pool.csv`: 127 ảnh ban đêm `dem_*` từ RoadBuddy Training Data V2 và 73 ảnh trời mưa `mua_*` từ BDD100K, trải trên **108 `scene_id`** khác nhau), nhóm cần chọn cố định **$K = 20$ ảnh** để đưa vào gán nhãn. Do nhiều khung hình được cắt từ cùng một đoạn video hành trình, phương pháp chọn ngẫu nhiên dễ bốc lặp các frame cùng cảnh/gần trùng, gây lãng phí ngân sách gán nhãn.
- **Giả thuyết**: *"Chọn theo cụm embedding cho nhiều `scene_id` hơn và ít cặp gần trùng hơn ngẫu nhiên, không làm giảm tỷ lệ mẫu khó."*
- **Cơ sở tài liệu kỹ thuật & lý do chọn phương pháp**:
  1. **[R03] *Uncertainty Meets Diversity: A Comprehensive Active Learning Framework for Indoor 3D Object Detection* (Jiangyi & Na Zhao, CVPR 2025)**: Nghiên cứu chỉ ra rằng trong kịch bản active learning có ngân sách gán nhãn hạn chế (chỉ dùng ~10% ngân sách đã đạt >85% hiệu năng toàn phần trên SUN RGB-D và ScanNetV2), việc tối ưu một chiều dễ chọn phải các mẫu dư thừa/trùng lặp cấu trúc. Kết hợp cơ chế chọn mẫu theo cụm/prototype đại diện giúp tối đa hóa độ phủ loại cảnh (*scene-type diversity*) và đa dạng nội lớp (*intra-class variance*). Nhóm áp dụng trực tiếp nguyên lý phân bổ ngân sách theo cụm đặc trưng vào bài toán chọn 20 ảnh 2D từ kho 200 ảnh.
  2. **Trích xuất embedding `ResNet18` (`IMAGENET1K_V1`) và phân cụm `sklearn.cluster.KMeans`**:
     - Mỗi ảnh trong `pool.csv` được resize về $224 \times 224$, trích vector đặc trưng 512 chiều từ lớp áp chót của `resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)` (thay `fc` bằng `nn.Identity()`) và chuẩn hóa $L_2$. Trên không gian vector đơn vị ($\|e\|_2 = 1$), khoảng cách Euclid bình phương tỷ lệ thuận với $1 - \cos(\theta)$, phản ánh tương đồng bối cảnh thị giác mà không hề sử dụng nhãn.
     - Theo tài liệu `scikit-learn` cho `KMeans`: đặt `n_clusters=K` (20 cụm tương ứng ngân sách 20 ảnh), `n_init=10` để chạy 10 lần khởi tạo tâm cụm khác nhau (`k-means++`) và chọn nghiệm có tổng bình phương khoảng cách trong cụm (*inertia*) nhỏ nhất, đồng thời cố định `random_state=seed` để đảm bảo khả năng tái lập (*reproducibility*). Với mỗi cụm, chọn đúng 1 ảnh có khoảng cách Euclid gần tâm cụm nhất làm đại diện và sắp xếp thứ tự ưu tiên theo kích thước cụm giảm dần (`select.py`).
     - Để đảm bảo tính công bằng thí nghiệm (*data leakage prevention*), `select.py` chỉ đọc `pool.csv` và pixel ảnh, tuyệt đối không đọc tệp nhãn YOLO hay `verify/hard_from_labels.csv`.

### Dữ liệu và quyền sử dụng

- **Lý do chọn dữ liệu và quy mô kho**: Nhóm sử dụng tập ảnh giao thông trong điều kiện thiếu sáng và thời tiết xấu gồm **200 ảnh** ([`pool.csv`](pool.csv), [`data_manifest.csv`](data_manifest.csv)) trải trên **108 `scene_id`**, gồm **127 ảnh ban đêm** (`dem_*`) và **73 ảnh trời mưa** (`mua_*`). Đây là bối cảnh thực tế dễ phát sinh các frame liên tiếp gần trùng từ video hành trình và chứa các đối tượng dễ tổn thương (VRU) kích thước nhỏ khó phát hiện.
- **Cách chia vai và kiểm soát rò rỉ**: Toàn bộ 200 ảnh được gán `role=pool` và gom nhóm theo `group_id=scene_id` (mã clip đối với `dem_*`, mã video trước dấu `-` đối với `mua_*`). Cả `baseline` và `proposed` cùng chọn $K = 20$ ảnh từ chung kho `pool.csv`; chương trình chọn mẫu [`select.py`](select.py) chỉ đọc `pool.csv` và pixel ảnh, tuyệt đối không đọc nhãn YOLO hay [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) (`48/200` ảnh khó toàn kho: `45/127` ảnh đêm, `3/73` ảnh mưa).
- **Giới hạn dữ liệu**:
  - Số lượng mỗi nguồn không cân đối theo điều kiện và mật độ người nhỏ (`dem_*` có 45/127 ảnh khó; `mua_*` chỉ có 3/73 ảnh khó).
  - Tập ảnh đêm thực chất đến từ 2 độ phân giải/phiên quay khác nhau (`82` ảnh `2592×1944` và `45` ảnh `1920×1080`), còn ảnh mưa có độ phân giải `1280×720` (`73` ảnh).
  - Nhãn được chuyển đổi từ CVAT COCO polygon sang YOLO segmentation (`11` lớp, `data/dem/du_lieu/report.json`), còn tồn tại một số sai lệch nhãn lớp nhỏ (ví dụ người ngồi trên xe máy bị gán `Pedestrian`).
- **Quyền sử dụng dữ liệu, nhãn và mô hình**:
  - Ảnh `dem_*` (127 ảnh): Nguồn **RoadBuddy Training Data V2** (OpenHay / Zalo AI Challenge 2025, `https://huggingface.co/datasets/OpenHay/zalo-ai-2025-training-data-v2`), giấy phép **CC BY-NC 4.0** (`rights_status=allowed`, `approved_use="lab, phi thương mại"`, `share_allowed=yes` khi ghi công đầy đủ).
  - Ảnh `mua_*` (73 ảnh): Nguồn **BDD100K** (`https://bdd-data.berkeley.edu/`), giấy phép **BDD100K Data License** (Copyright ©2018 Regents of the University of California — cho phép dùng cho mục đích giáo dục, nghiên cứu phi lợi nhuận; `rights_status=allowed`, `approved_use="lab, phi thương mại"`, `share_allowed=review` nên không đưa ảnh gốc lên repo công khai, thư mục `data` được khai báo trong `.gitignore`).
  - Nhãn và toàn vẹn tệp: Toàn bộ 200 ảnh trong [`data_manifest.csv`](data_manifest.csv) đã được kiểm tra `sha256` khớp 100% với `nguon_anh.csv` qua [`make_manifest.py`](make_manifest.py). Mô hình trích xuất đặc trưng dùng trọng số công khai `ResNet18_Weights.IMAGENET1K_V1` của `torchvision` (không huấn luyện lại mô hình). Nhóm không tự thu dữ liệu mới từ người tham gia.

### Cài đặt và chạy lại

- **Môi trường & phiên bản thư viện** (`Python 3.12.10`, liệt kê đầy đủ trong [`requirements.txt`](requirements.txt)):
  - `torch==2.15.0`, `torchvision==0.29.2`
  - `scikit-learn==1.9.1`, `numpy==2.5.5`, `pandas==3.1.1`
  - `pillow==13.0.0`, `ImageHash==4.3.2`, `matplotlib==3.11.2`
- **Cấu hình thực nghiệm**:
  - Trích xuất embedding: `resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)`, thay `fc` bằng `nn.Identity()`, resize ảnh về `224×224`, chuẩn hóa `IMAGENET_MEAN`/`IMAGENET_STD`, chuẩn hóa vector đầu ra theo chuẩn $L_2$ (lưu cache tại [`emb.npy`](emb.npy) và [`emb_index.json`](emb_index.json)).
  - Phân cụm & chọn mẫu: `KMeans(n_clusters=20, random_state=16, n_init=10)` so với đối chứng `np.random.default_rng(16).choice(..., replace=False)`.
- **Lệnh cài đặt và chạy lại khi demo**:
  1. Cài phụ thuộc:
     ```bash
     pip install -r requirements.txt
     ```
  2. Xác thực lại manifest và mã băm SHA-256 (tùy chọn khi có thư mục `data/`):
     ```bash
     python make_manifest.py
     ```
  3. Tái tạo đúng danh sách 40 ảnh chọn [`evidence/selected.csv`](evidence/selected.csv) (`seed=16`, `K=20`):
     ```bash
     python select.py --seed 16
     ```
     *(Chạy thêm thử thách 10 seed `0–9` để tái tạo [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv): `python select.py --seed 16 --seed-sweep`)*
  4. Chạy lại quy trình kiểm chứng pHash và tổng hợp chỉ số của P4 ([`verify.py`](verify.py)):
     ```bash
     python verify.py calibrate
     python verify.py pairs
     python verify.py finalize
     ```

### Đối chứng và kết quả

- **Điều kiện so sánh**: Cả hai phương pháp cùng lấy $K = 20$ ảnh (`evaluation_unit = image`) từ cùng kho `pool.csv` (200 ảnh, 108 `scene_id`) với `seed = 16` (`python select.py --seed 16`).
  - **Đối chứng (`baseline`)**: Chọn ngẫu nhiên không hoàn lại bằng `np.random.default_rng(16)`.
  - **Đề xuất (`proposed`)**: Phân cụm `KMeans(n_clusters=20, random_state=16, n_init=10)` trên vector embedding ResNet18 chuẩn hóa $L_2$ (`emb.npy`), chọn ảnh gần tâm cụm nhất.
- **Đơn vị đếm và đường dẫn bằng chứng**:
  - Danh sách mẫu chọn & xác minh mắt: [`evidence/selected.csv`](evidence/selected.csv) (40 dòng: 20 `baseline`, 20 `proposed`).
  - Kiểm tra cặp gần trùng: [`evidence/pairs.csv`](evidence/pairs.csv) (380 cặp = 190 cặp/phương pháp) và bảng tổng hợp [`evidence/metrics.md`](evidence/metrics.md).
  - Trực quan hóa 4×5 & ca sai: `evidence/grid_baseline.png`, `evidence/grid_proposed.png`, `evidence/case_proposed_failure.png`.
  - Thử thách bổ sung đa seed (`seed = 0..9`): [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv).
  - Nhãn mẫu khó toàn kho (mức nền tham chiếu): [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) (`48/200` = 24,0%, gồm `45/127` ảnh đêm và `3/73` ảnh mưa).

| Chỉ số | Cách tính (đơn vị) | Đối chứng (`baseline`) | Đề xuất (`proposed`) | Mức nền của kho | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| Số nhóm cảnh | số `scene_id` khác nhau / 20 | **18 / 20** | **19 / 20** | 108 `scene_id` | [`evidence/selected.csv`](evidence/selected.csv) |
| Cặp gần trùng | số cặp `near_duplicate=true` / số cặp đã kiểm | **1 / 190** | **1 / 190** | — | [`evidence/pairs.csv`](evidence/pairs.csv), [`evidence/metrics.md`](evidence/metrics.md) |
| Tỷ lệ mẫu khó | số ảnh `verified=true` / 20 | **7 / 20 (35,0%)** | **5 / 20 (25,0%)** | **48 / 200 (24,0%)** | [`evidence/selected.csv`](evidence/selected.csv), [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) |
| Phủ điều kiện | số ảnh đêm / số ảnh mưa | 14 / 6 | 9 / 11 | 127 / 73 | [`evidence/selected.csv`](evidence/selected.csv), [`pool.csv`](pool.csv) |
| Thử thách 10 seed | TB ± độ lệch chuẩn số `scene_id` (`seed 0–9`) | **18,30 ± 1,27** | **20,00 ± 0,00** | — | [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv) |

- **Chênh lệch tuyệt đối (`proposed` so với `baseline`, `seed = 16`)**: Phương pháp đề xuất nhiều hơn **+1 `scene_id`** (`19/20` vs `18/20`), **bằng** số cặp gần trùng (`1/190` vs `1/190`), và **ít hơn 2 ảnh khó** (`5/20` vs `7/20`).
- **Kết luận kiểm định giả thuyết**:
  - *Nhiều `scene_id` hơn*: **Có ủng hộ** (`19/20` vs `18/20` ở `seed=16`; `20,00 ± 0,00` vs `18,30 ± 1,27` khi chạy 10 seed `0–9`).
  - *Ít cặp gần trùng hơn*: **Không ủng hộ** (`1/190` bằng `1/190`), do hai ảnh gần trùng `dem_039` và `dem_038` (`8d38bbd8_416`) rơi vào hai cụm KMeans khác nhau.
  - *Không làm giảm tỷ lệ mẫu khó*: **Không được ủng hộ** ở `seed=16` (`5/20 = 25%` thấp hơn `7/20 = 35%`, tuy vẫn cao hơn mức nền kho `48/200 = 24%`), nguyên nhân là KMeans phân cụm bám theo nguồn camera/độ phân giải (17/20 cụm chỉ chứa một nguồn, lấy 11/20 ảnh mưa — nhóm có tỷ lệ người nhỏ rất thấp `3/73`).
- **Lưu ý phạm vi diễn giải**: Các con số `19/20` và `18/20` `scene_id` vẫn đánh giá quá cao độ đa dạng cảnh thực tế vì toàn bộ ảnh đêm trong kho chỉ xuất phát từ hai phiên quay chính (camera A `2592×1944` ngày 02/10/2025 với 82 ảnh; camera B `1920×1080` ngày 05/10/2025 với 45 ảnh), không phải 20 bối cảnh độc lập hoàn toàn. Thí nghiệm chỉ đánh giá bước chọn mẫu trước gán nhãn (không huấn luyện lại mô hình).

### Phân tích lỗi và bước tiếp theo

Phần này do P4 (kiểm chứng) viết. Chạy lại: `python verify.py calibrate`, `python verify.py pairs`, rồi điền `evidence/pair_review.csv` và chạy `python verify.py finalize`. Bảng chỉ số đầy đủ ở `evidence/metrics.md`.

**Cách kiểm.**
- Ngưỡng pHash chốt là ≤ 10, như đã ghi trong quy tắc. Ở `evidence/phash_calibration.csv`, 5 cặp cùng clip có khoảng cách 2–28, còn 5 cặp khác clip có 24–30. Hai khoảng này chồng nhau, nên pHash một mình không đủ.
- Vì vậy mọi cặp cùng `scene_id` cũng được xem bằng mắt.
- Quy tắc xem bằng mắt (chốt trước khi xem ảnh đã chọn): gần trùng khi hai ảnh cùng chỗ, cùng các đối tượng chính, cách nhau khoảng 1–2 s, nên gán nhãn ảnh thứ hai gần như không thêm thông tin.
- Kết quả: cả 380 cặp không có cặp nào có pHash ≤ 10. Có 3 cặp cùng `scene_id` được xem bằng mắt.
  - Ngẫu nhiên: 1/190 cặp gần trùng (`evidence/case_true_duplicate.png`).
  - Đề xuất: 1/190 cặp gần trùng.
- Mẫu khó: `verified` lấy từ `verify/hard_from_labels.csv`. Đã tính lại từ tệp nhãn cho cả 36 ảnh được chọn, không có sai lệch. Cả 10 ảnh `true` được phóng to vùng có người nhỏ và xác nhận có người thật (`verify/visual_check.csv`).

**Ca sai 1: cách đề xuất chọn hai ảnh gần trùng** (`evidence/case_proposed_failure.png`).
- `dem_039` và `dem_038` cùng clip `8d38bbd8_416`, cách nhau 1 s (18:19:27–28), cùng hai xe máy phía trước.
- Hai ảnh là tâm của hai cụm KMeans khác nhau, nên "mỗi cụm một ảnh" không bảo đảm không trùng.
- Cách sửa: sau khi chọn tâm cụm, bỏ ảnh có cùng `scene_id` hoặc pHash quá gần với ảnh đã chọn rồi lấy ảnh gần tâm kế tiếp. Có thể thay KMeans bằng k-center greedy.

**Ca sai 2: cụm bám theo nguồn camera, không theo cảnh.**
- Kho có ba độ phân giải, không phải hai: đêm 82 ảnh 2592×1944 (camera A) và 45 ảnh 1920×1080 (camera B, VIETMAP), mưa 73 ảnh 1280×720.
- Chạy lại KMeans (K=20, `random_state=16`) trên `emb.npy`:
  - 17/20 cụm chỉ chứa một nguồn.
  - Gom mỗi cụm theo nguồn chiếm đa số thì 194/200 ảnh khớp.
  - Ảnh mưa chiếm 11 cụm, camera A 6 cụm, camera B chỉ 3 cụm.
- Hệ quả: cách đề xuất lấy 11/20 ảnh mưa, trong khi kho chỉ có 73/200 (37%). Tỷ lệ mẫu khó thấp hơn ngẫu nhiên (5/20 so với 7/20). Lý do: trong kho, ảnh mưa gần như không có người nhỏ (3/73 ảnh khó), còn ảnh đêm có 45/127. Vì vậy giả thuyết "không làm giảm tỷ lệ mẫu khó" **không được ủng hộ** ở seed 16.
- Hướng kiểm tiếp:
  - Chia ngân sách theo nguồn rồi phân cụm trong từng nguồn.
  - Hoặc chuẩn hóa ảnh (cắt nắp capo, cùng tỷ lệ khung) trước khi tính embedding.
  - Chạy lại 10 seed để xem chênh lệch mẫu khó có ổn định không.

**Giới hạn của chỉ số "số nhóm cảnh".**
- `scene_id` lấy từ tên tệp, mỗi clip là một cảnh. Nhưng chữ in trên ảnh (ngày giờ, GPS) cho thấy mọi ảnh đêm được chọn chỉ đến từ **hai lần quay**: camera A ngày 2025-10-02 từ 18:57 đến 19:25, camera B ngày 05-10-2025 từ 18:17 đến 18:23.
- Ví dụ: `dem_053` (`a5cb63a2_035`) và `dem_290` (`5dc7b3e6_183`) quay cách nhau 15 s ở cùng tọa độ.
- Vì vậy 18/20 và 19/20 `scene_id` đánh giá quá cao độ đa dạng thật. Không nên đọc 20 `scene_id` là 20 cảnh độc lập.
- Đã xem thêm 4 cặp cùng chuyến nhưng khác `scene_id` trong cùng một cách, ví dụ `dem_009`/`dem_080`: cùng ngã tư, cách nhau 35 s. Không cặp nào gần trùng theo quy tắc trên, nên số cặp gần trùng không đổi.
- Bước tiếp: gom ảnh theo chuyến (ngày giờ, GPS đọc từ chữ in trên ảnh) làm đơn vị đếm thứ hai.

**Giới hạn khác.**
- pHash thấp chủ yếu do bố cục camera, không do nội dung. Ví dụ hai cặp pHash thấp nhất (18) là hai cảnh khác nhau (`evidence/case_phash_close_not_duplicate.png`, `..._2.png`), vì ảnh camera A có chung nắp capo và bầu trời tối.
- Nhãn có lỗi lớp: `dem_010`, `dem_039` gán `Pedestrian` cho người đang ngồi trên xe máy. Lỗi này không đổi kết quả mẫu khó, vì lớp 5/7/8 đều tính.
- Chỉ xác nhận các ảnh `true`. Ảnh `false` có thể còn người nhỏ chưa được gán nhãn.
- Việc xem bằng mắt do Claude (AI) thực hiện theo yêu cầu của P4, có ghi chú trong `pair_review.csv` và `visual_check.csv`. P4 cần xem lại trước khi nộp.

### Demo và đóng góp

- **Phân công và đóng góp thành viên**:
  - **P1 — Trưởng nhóm, nghiên cứu (`hainam08012004`)**: Chốt quy tắc thực nghiệm, điền cấu hình [`submission.json`](submission.json), đọc [R03] (CVPR 2025) & tài liệu `scikit-learn KMeans`, viết mục *Vấn đề và nghiên cứu*, tổng hợp bảng chỉ số và kết luận kiểm định giả thuyết trong *Đối chứng và kết quả*, rà soát tái lập và dẫn demo.
  - **P2 — Dữ liệu và quyền (`NGUYENTHANHDATHH`)**: Kiểm tra bản quyền dữ liệu nguồn (`ATTRIBUTION_RoadBuddy.txt`, `LICENSE_BDD100K.txt`), viết [`make_manifest.py`](make_manifest.py) sinh [`data_manifest.csv`](data_manifest.csv) (200 ảnh khớp SHA-256) và [`verify/make_hard_labels.py`](verify/make_hard_labels.py) sinh [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) (48/200 mẫu khó).
  - **P3 — Triển khai (`Dang-Van-Ly`)**: Tạo [`pool.csv`](pool.csv) (127 `dem_*` + 73 `mua_*`), xuất [`requirements.txt`](requirements.txt), cài đặt [`select.py`](select.py) trích embedding ResNet18 (`emb.npy`, `emb_index.json`), sinh [`evidence/selected.csv`](evidence/selected.csv) (`seed=16`, $K=20$) và chạy thử thách bổ sung `seed 0–9` trong [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv).
  - **P4 — Kiểm chứng (`kimo`)**: Viết [`verify.py`](verify.py), hiệu chuẩn pHash ([`evidence/phash_calibration.csv`](evidence/phash_calibration.csv)), kiểm tra toàn bộ 380 cặp (190 cặp/phương pháp) vào [`evidence/pairs.csv`](evidence/pairs.csv), xác minh mẫu khó `verified` vào [`evidence/selected.csv`](evidence/selected.csv) ([`verify/visual_check.csv`](verify/visual_check.csv)), xuất lưới ảnh 4×5 (`evidence/grid_baseline.png`, `evidence/grid_proposed.png`), tổng hợp bảng chỉ số [`evidence/metrics.md`](evidence/metrics.md) và viết mục *Phân tích lỗi và bước tiếp theo* (`evidence/case_proposed_failure.png`).
- **Các bước kiểm tra / demo và giải thích ca sai**:
  1. Chạy `python make_manifest.py` để xác thực toàn bộ 200 ảnh kho khớp SHA-256 trong `nguon_anh.csv`.
  2. Chạy `python select.py --seed 16` để tái tạo chính xác [`evidence/selected.csv`](evidence/selected.csv) (`baseline`: 18 `scene_id`, `proposed`: 19 `scene_id`).
  3. Mở lưới ảnh 4×5 (`evidence/grid_baseline.png`, `evidence/grid_proposed.png`) và bảng thử thách bổ sung `seed 0–9` tại [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv) (`18,30 ± 1,27` vs `20,00 ± 0,00`).
  4. **Trình bày ca sai khi demo (`evidence/case_proposed_failure.png`)**: Dù `proposed` chọn mỗi cụm KMeans một đại diện, cặp `dem_039` và `dem_038` (cùng clip `8d38bbd8_416`, chụp cách nhau đúng 1 giây lúc `18:19:27` và `18:19:28` với cùng 2 xe máy áo đỏ, băng rôn và đèn đường) vẫn bị chọn cùng lúc vì rơi vào **hai cụm KMeans khác nhau**. Khoảng cách pHash giữa hai ảnh là `28` (lớn hơn ngưỡng `10`), nên chỉ nhờ quy tắc xem mắt mọi cặp cùng `scene_id` mới phát hiện ra cặp gần trùng này. Đồng thời, 17/20 cụm KMeans bị chi phối bởi độ phân giải/nguồn camera (lấy 11/20 ảnh mưa chỉ có `3/73` mẫu khó), lý giải vì sao tỷ lệ mẫu khó của `proposed` (`5/20 = 25%`) thấp hơn `baseline` (`7/20 = 35%`).
