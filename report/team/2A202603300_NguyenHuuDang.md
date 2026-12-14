# Báo cáo cá nhân — Nguyễn Hữu Đăng (2A202603300)

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hữu Đăng
- MSSV: 2A202603300
- Email: 208758193+huudang-de@users.noreply.github.com
- Bí danh & vai trò: **P3 (`huudang-de`)** — Trưởng nhật ký, điều phối; phụ trách kiểm tra và ghi `audit_log.csv`, hỗ trợ Slide 2 và báo cáo nhóm.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Kiểm tra cờ trên CVAT, `sequence_01` (Task 95):**
  - `size_drift`, track 3, frame 10–19: **đúng**. Chiều dài cuboid tăng từ 4.35 m ở frame 0 lên 5.44 m ở frame 10–19 (tăng xấp xỉ 25%, `size_cv=0.1111`). Ghi tại dòng `sequence_01, frame 10, track 3` trong audit log.
  - `calib_step`, `cam03`, frame 8–19: **chưa kết luận trực quan**. Ảnh nguồn ở frame 8 không cho thấy thân xe để so hình chiếu với cuboid. Số đo residual và ma trận calibration thay đổi hỗ trợ cờ, nhưng không thay thế xác nhận bằng ảnh. Giữ trạng thái chưa xác nhận và Hold.
- **Quản lý audit:** đối chiếu cột cờ với nhật ký, ghi người review, frame, track/camera và phát hiện; tổng số lượt hiện ghi là 12/30 (9 tập luyện, 3 hold-out), dưới giới hạn ngân sách.
- **Hold-out `sequence_05`:** xác nhận tag `lock-d27` trỏ tới commit `7052378`, chạy bộ kiểm đúng một lần và ghi 3 cờ. Đối chiếu ảnh cam01 frame 14–15: hai xe giữ nguyên vị trí, nhưng cuboid track 3/8 hoán đổi tọa độ; xác nhận hai cờ `implied_speed` đúng (ID swap, LBL). Cờ `calib_step` đã xem lại trên CVAT task #96 sau khi nhập đúng `sequence_05/labels.json` (200 cuboid; 10 object/frame; thuộc tính `track_id` giữ nguyên). Đã xem overlay f12, f14–15: cuboid xuất hiện trên LiDAR và ảnh camera, nhưng kích thước pane chưa đủ phân giải để kết luận tác động nhỏ của bước calibration 0.75° ở cam01; giữ trạng thái chưa kết luận.
- **Một lần cập nhật đánh giá từ bằng chứng:** ban đầu task CVAT chưa có overlay; sau khi dựng lại đúng định dạng Datumaro 3D và nhập thành công 200 cuboid, trực quan xác nhận ID swap track 3/8 trên f14–15. Đã xem cuboid projection cam01 f12 và các pane cam03/cam05 f14–15; calibration 0.75° chưa kết luận vì cần đo độ lệch ảnh chính xác.
- **Dấu hiệu để phân biệt calibration và đồng bộ:** nếu xe đỗ và xe chạy cùng lệch gần nhau thì nghi calibration; nếu xe đỗ khớp mà chỉ xe chạy lệch tăng theo tốc độ thì nghi đồng bộ. Với `sequence_01/cam03`, số liệu f8–19 là 18.71 px (xe đỗ) và 20.53 px (xe chạy), chênh +1.82 px; phân loại theo số liệu phù hợp calibration, nhưng ảnh nguồn chưa giúp xác nhận.

## 3. Bằng chứng

- `ket-qua/audit_log.csv`: hai lượt P3 cho `sequence_01` (track 3 size drift; cờ calibration chưa kết luận).
- `ket-qua/check_report.md`: tổng hợp 8 cờ luyện tập và giới hạn bằng chứng.
- `ket-qua/flags_holdout.csv`: hai cờ ID swap xác nhận đúng; cờ calib đã xem trên overlay nhưng chưa kết luận.
- `ket-qua/qc6.csv` và `ket-qua/decision.md`: ghi Rework cho ID swap và Hold cho calib chưa xác minh.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nào?**
   - Lệch đồng bộ thời gian giữa camera và LiDAR/nhãn; xe đỗ đứng yên còn xe chạy đã dịch chuyển. Mã nguyên nhân là `SNS` hoặc `PRC`.
2. **Vì sao khóa ngưỡng trước khi chạy sequence 05?**
   - Tag giữ nguyên ngưỡng đã chọn từ sequence 01–04, để không điều chỉnh bộ kiểm theo kết quả hold-out và tránh rò rỉ dữ liệu kiểm tra.
3. **Cờ `implied_speed` báo 80 m/s ở xe con: hai nguyên nhân và một lượt phân biệt?**
   - Có thể là ID swap giữa hai xe hoặc một cuboid sai vị trí/tâm. Mở frame tại bước nhảy trên CVAT và so với frame liền trước: nếu track chuyển sang xe khác là ID swap; nếu box đơn lẻ nhảy khỏi xe/điểm LiDAR thì là lỗi box.
