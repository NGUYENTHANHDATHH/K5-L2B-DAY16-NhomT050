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

[Nêu lý do chọn dữ liệu, cách chia tập, số mẫu hoặc số cảnh và những giới hạn. Ghi quyền của dữ liệu, nhãn và mô hình nếu dùng. Nếu tự thu dữ liệu, mô tả cách xin đồng ý, bảo vệ người tham gia và giới hạn quyền xem. Ghi rõ nguồn nếu dùng dữ liệu diễn cảnh hoặc mô phỏng.]

### Cài đặt và chạy lại

[Ghi phiên bản thư viện, lệnh hoặc thứ tự ô notebook, cấu hình và một bước có thể chạy lại khi demo.]

### Đối chứng và kết quả

- **Điều kiện so sánh**: Cả hai phương pháp cùng lấy $K = 20$ ảnh (`evaluation_unit = image`) từ cùng kho `pool.csv` (200 ảnh, 108 `scene_id`) với `seed = 16` (`python select.py --seed 16`).
  - **Đối chứng (`baseline`)**: Chọn ngẫu nhiên không hoàn lại bằng `np.random.default_rng(16)`.
  - **Đề xuất (`proposed`)**: Phân cụm `KMeans(n_clusters=20, random_state=16, n_init=10)` trên vector embedding ResNet18 chuẩn hóa $L_2$ (`emb.npy`), chọn ảnh gần tâm cụm nhất.
- **Đơn vị đếm và đường dẫn bằng chứng**:
  - Danh sách mẫu chọn: [`evidence/selected.csv`](evidence/selected.csv) (40 dòng: 20 `baseline`, 20 `proposed`).
  - Thử thách bổ sung đa seed (`seed = 0..9`): [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv).
  - Bảng cặp gần trùng: [`evidence/pairs.csv`](evidence/pairs.csv) *(đang chờ P4 hoàn thiện pHash và xác nhận bằng mắt)*.
  - Nhãn mẫu khó toàn kho (mức nền tham chiếu): [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) (48/200 = 24.0%, gồm 45/127 ảnh đêm và 3/73 ảnh mưa).

| Chỉ số (đơn vị: ảnh / cảnh / cặp) | Đối chứng (`baseline`) | Đề xuất (`proposed`) | Bằng chứng |
| --- | --- | --- | --- |
| Số `scene_id` khác nhau (`seed=16`, $K=20$) | **18 / 20** (trùng cảnh `14aeaf5c_136`, `04d9145e_500`) | **19 / 20** (trùng cảnh `8d38bbd8_416`) | [`evidence/selected.csv`](evidence/selected.csv) |
| Phân bố điều kiện (`night` / `rain`) | 14 / 6 | 9 / 11 | [`evidence/selected.csv`](evidence/selected.csv), [`pool.csv`](pool.csv) |
| Độ phủ `scene_id` qua 10 seed (`seed 0–9`) | **18.30 ± 1.27** (min 16, max 20) | **20.00 ± 0.00** (đạt 20/20 cả 10 seed) | [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv) |
| Số cặp gần trùng / số cặp đã kiểm | `[Chờ P4 cập nhật sau khi chạy verify.py và xem mắt]` | `[Chờ P4 cập nhật sau khi chạy verify.py và xem mắt]` | [`evidence/pairs.csv`](evidence/pairs.csv) |
| Tỷ lệ mẫu khó đã xác minh bằng mắt (`verified=true`) | `[Chờ P4 xác nhận mắt]` *(tham chiếu nhãn: 7/20 = 35.0%)* | `[Chờ P4 xác nhận mắt]` *(tham chiếu nhãn: 5/20 = 25.0%)* | [`evidence/selected.csv`](evidence/selected.csv), [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) |

> **Nhận xét sơ bộ (trước bước xác minh mắt của P4)**: Phương pháp `proposed` đạt độ phủ cảnh cao hơn ở `seed=16` (19/20 so với 18/20), cân bằng điều kiện đêm/mưa tốt hơn (9/11 so với 14/6), và ổn định tuyệt đối 20/20 `scene_id` trên toàn bộ 10 seed thử nghiệm `0..9` (so với trung bình 18.30 ± 1.27 của `baseline`). Phần kết luận cuối về cặp gần trùng và tỷ lệ mẫu khó sẽ được chốt ngay sau khi P4 hoàn tất [`evidence/pairs.csv`](evidence/pairs.csv) và cột `verified` trong [`evidence/selected.csv`](evidence/selected.csv).

### Phân tích lỗi và bước tiếp theo

[Mô tả ít nhất một ca sai hoặc một giới hạn của phương pháp. Nêu cách xử lý hoặc cách kiểm chứng tiếp.]

### Demo và đóng góp

- **Phân công và đóng góp thành viên**:
  - **P1 — Trưởng nhóm, nghiên cứu (`hainam08012004`)**: Chốt quy tắc thực nghiệm, điền cấu hình [`submission.json`](submission.json), đọc [R03] (CVPR 2025) & tài liệu `scikit-learn KMeans`, viết mục *Vấn đề và nghiên cứu*, tổng hợp kết quả từ minh chứng vào *Đối chứng và kết quả*, rà soát tái lập và dẫn demo.
  - **P2 — Dữ liệu và quyền (`NGUYENTHANHDATHH`)**: Kiểm tra bản quyền dữ liệu nguồn (`ATTRIBUTION_RoadBuddy.txt`, `LICENSE_BDD100K.txt`), viết [`make_manifest.py`](make_manifest.py) sinh [`data_manifest.csv`](data_manifest.csv) (200 ảnh khớp SHA-256) và [`verify/make_hard_labels.py`](verify/make_hard_labels.py) sinh [`verify/hard_from_labels.csv`](verify/hard_from_labels.csv) (48/200 mẫu khó).
  - **P3 — Triển khai (`Dang-Van-Ly`)**: Tạo [`pool.csv`](pool.csv) (127 `dem_*` + 73 `mua_*`), xuất [`requirements.txt`](requirements.txt), cài đặt [`select.py`](select.py) trích embedding ResNet18 (`emb.npy`, `emb_index.json`), sinh [`evidence/selected.csv`](evidence/selected.csv) (`seed=16`, $K=20$) và chạy thử thách bổ sung `seed 0–9` trong [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv).
  - **P4 — Kiểm chứng**: `[Đang hoàn thiện verify.py, kiểm chứng pHash + xem mắt cho evidence/pairs.csv, xác minh verified trong evidence/selected.csv và phân tích ca sai]`
- **Các bước kiểm tra / demo tái lập**:
  1. Chạy `python make_manifest.py` để xác thực toàn bộ 200 ảnh kho khớp SHA-256 trong `nguon_anh.csv`.
  2. Chạy `python select.py --seed 16` để tái tạo chính xác [`evidence/selected.csv`](evidence/selected.csv) (`baseline scenes=18`, `proposed scenes=19`, đã kiểm tra khớp 100%).
  3. Xem bảng thử thách bổ sung `seed 0–9` tại [`evidence/seed_scene_counts.csv`](evidence/seed_scene_counts.csv) (`baseline`: 18.30 ± 1.27; `proposed`: 20.00 ± 0.00).
  4. `[Chờ P4 bổ sung phần trình diễn lưới ảnh 4×5 và giải thích ca sai sau khi hoàn tất verify.py]`
