# Báo cáo cá nhân — Nguyễn Văn Hùng (2A202603295)

## 1. Thông tin thành viên

- Họ tên: Nguyễn Văn Hùng
- MSSV: 2A202603295
- Email: 83279489+hungnv0903@users.noreply.github.com
- Bí danh & vai trò trong nhóm: **P2 (`hungnv0903`)** — Người chạy lệnh (`labkit`, `scripts/fusion_checks_l2.py`, giữ tên tệp), quản lý cờ (`flags_01..04.csv`), kiểm checkpoint, khóa tag `lock-d27`, chạy hold-out `sequence_05`, phụ trách máy CVAT `sequence_03` (Task 30), và trình bày Slide 4 · Hold-out.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  - Chạy `python -m labkit --health sequence_01..04` xuất 4 bảng sức khỏe `ket-qua/track_health_01..04.csv` (41 tracks) để P1 phân tích phân bố và chốt `ket-qua/thresholds.yaml`:
    - `moving_speed_ms: 2.0`: trên 41 tracks, 25 xe đỗ có `speed_ms` `0.00–0.75 m/s`, 16 xe chạy có `speed_ms` `6.77–13.36 m/s`, khoảng trống `[0.75, 6.77] m/s` rất rộng nên `2.0 m/s` phân tách sạch 2 nhóm.
    - `size_cv: 0.05`: 38/41 tracks có `size_cv = 0.0`, 2 track đổi ID ở `sequence_03` (`track 4`, `track 6`) có `size_cv = 0.0208–0.0210`, riêng `sequence_01` `track 3` trôi kích thước thật đạt `0.1111`.
    - `yaw_jump_deg: 90`: 40/41 tracks có `max_yaw_jump_deg = 0.0°`, riêng `sequence_03` `track 2` nhảy `180.0°`.
    - `v_max_car_ms: 35`: các track bình thường có `speed_ms ≤ 13.36 m/s`, trong khi cặp tráo ID `sequence_03` (`track 4` và `track 6`) nhảy `84 m/s` (~8.4 m / 0.1 s).
- **Cờ đã xem trực tiếp trên CVAT (`Task 30` · `D27-DTH-seq03`):**
  - Đã kiểm tra trực quan cả 4/4 cờ trong `ket-qua/flags_03.csv` trên CVAT 3D (`sequence_03`, frame 5–12):
    1. `moving_only` (`cam05`, frame `0–9`, `moving-static 9.7 px`) → **Đúng (`correct=yes`)**: tại frame 5–6 trên `cam05`, nhóm xe đỗ bên trái khớp sát thân xe, trong khi xe đang chạy bên phải bị lệch hẳn khỏi thân xe; sang frame 11–12 đã khớp trở lại.
    2. `yaw_flip` (`track_id=2`, frame `6–9`) → **Đúng (`correct=yes`)**: so với frame 5 (mũi tên hướng đầu xe cùng chiều dãy xe đỗ), tại frame 6 vạch hướng đầu xe của `track_id=2` quay ngược `180°`.
    3. `implied_speed` (`track_id=4` và `track_id=6`, frame `11–12`, `84 m/s`) → **Đúng (`correct=yes`)**: cả hai đều là xe đỗ đứng yên, nhưng giữa frame 11 và frame 12 nhãn `track_id=6` nhảy từ xe hàng giữa sang xe cụm lề phải (~8.4 m / 0.1 s) và `track_id=4` tráo ngược lại (**ID swap**).
- **Một lần đổi ý khi thấy số liệu mới:**
  - Khi mới đọc bảng `ket-qua/track_health_03.csv`, thấy `track_id=4` (`speed_ms = 0.55 m/s`, `size_cv = 0.0208`) và `track_id=6` (`speed_ms = 0.45 m/s`, `size_cv = 0.021`) có tốc độ trung vị rất thấp nên ban đầu nghĩ đây chỉ là hai xe đỗ bình thường có sai số kích thước nhỏ. Nhưng khi chạy `fusion_checks_l2.py` (ra cờ `implied_speed = 84 m/s` ở frame 11–12) và mở trực tiếp Task 30 trên CVAT kiểm tra frame 11 → 12, phát hiện đây là lỗi **tráo ID giữa hai xe đỗ** nên đã cập nhật đánh giá sang lỗi `LBL` (`ID swap`) cần tách/đổi lại ID từ frame 12.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  - So sánh độ lệch hình chiếu trên cùng một camera ở cùng thời điểm giữa **xe đỗ** và **xe chạy**: nếu xe đỗ vẫn khớp sát thân xe mà chỉ xe chạy bị trượt theo hướng chuyển động (như `sequence_03/cam05` tại frame 5–6, `moving-static 9.7 px`) thì là **lỗi đồng bộ thời gian**; ngược lại nếu cả xe đỗ và xe chạy cùng lệch một khoảng tương đương sau một bước nhảy frame thì là **lỗi calibration**.

## 3. Bằng chứng

- Đã thiết lập môi trường `.venv` (Python 3.11 + `cvat-sdk 2.85.0`), nâng cấp CVAT local từ `2.83.0` lên `v2.85.0`, giải nén dữ liệu và qua `check_setup.py --data data --cvat-url http://localhost:8080`.
- Đã chạy sinh bảng sức khỏe `ket-qua/track_health_01.csv` đến `ket-qua/track_health_04.csv` và xuất bộ cờ `ket-qua/flags_01.csv` đến `ket-qua/flags_04.csv`.
- Đã đóng gói `../d27-cvat/seq03.zip` và nạp Task 30 (`D27-DTH-seq03`, 10 tracks) lên CVAT local; xác nhận và điền `checked=yes, correct=yes` cho 4/4 dòng cờ trong `ket-qua/flags_03.csv`.
- Phần hold-out `ket-qua/flags_holdout.csv`, kiểm checkpoint `flags` / `holdout` / `submit` và số dòng `P2` trong `ket-qua/audit_log.csv` sẽ đối chiếu bổ sung ngay sau khi P3 hoàn tất `audit_log.csv` và nhóm mở khóa sang T4–T5.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nằm ở **đồng bộ thời gian (time-sync)** giữa camera và LiDAR/nhãn 3D: xe đỗ đứng yên nên dù lệch thời gian vẫn khớp ảnh, còn xe chạy đã di chuyển thêm quãng đường $v \cdot \Delta t$ làm hộp chiếu lệch khỏi thân xe. Mã nguyên nhân gốc là **`SNS`** (đồng bộ cảm biến) hoặc **`PRC`** (quy trình xử lý/ghép timestamp dữ liệu).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Khóa ngưỡng bằng tag `lock-d27` trước khi chạy hold-out `sequence_05` giúp ngăn việc nhìn kết quả kiểm tra rồi tinh chỉnh lại ngưỡng (tránh overfitting / rò rỉ dữ liệu kiểm tra), đảm bảo `flags_holdout.csv` đánh giá khách quan khả năng bắt lỗi thật của bộ ngưỡng trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là: (1) **Tráo ID (`ID swap`)** giữa hai xe khác nhau ở 2 frame liên tiếp, hoặc (2) **Lỗi đặt box sai / nhảy vị trí đột ngột (`bad box`)** của một track đơn lẻ sang vị trí bất thường. Chỉ cần mở **1 lượt ảnh/3D tại frame sau bước nhảy** (kèm đối chiếu nhanh frame trước đó): nếu thấy `track_id` đang ôm vừa khít một chiếc xe khác (và thường hoán đổi với một `track_id` gần đó) thì là **ID swap**; còn nếu cuboid nằm lệch hẳn ra vùng trống không có xe/điểm LiDAR thì là **bad box**.
