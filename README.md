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

[Nêu phạm vi, giả thuyết, ít nhất một tài liệu kỹ thuật đáng tin cậy đã đọc và lý do chọn phương pháp.]

### Dữ liệu và quyền sử dụng

[Nêu lý do chọn dữ liệu, cách chia tập, số mẫu hoặc số cảnh và những giới hạn. Ghi quyền của dữ liệu, nhãn và mô hình nếu dùng. Nếu tự thu dữ liệu, mô tả cách xin đồng ý, bảo vệ người tham gia và giới hạn quyền xem. Ghi rõ nguồn nếu dùng dữ liệu diễn cảnh hoặc mô phỏng.]

### Cài đặt và chạy lại

[Ghi phiên bản thư viện, lệnh hoặc thứ tự ô notebook, cấu hình và một bước có thể chạy lại khi demo.]

### Đối chứng và kết quả

[Nêu đối chứng, điều kiện so sánh, bảng kết quả, đơn vị đếm và đường dẫn tới bằng chứng. Ghi tử số và mẫu số với các tỷ lệ.]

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

[Ghi mỗi thành viên làm gì, bước đã demo và lời giải thích một ca sai. Nếu có thử thách bổ sung, dẫn tới phần minh chứng.]
