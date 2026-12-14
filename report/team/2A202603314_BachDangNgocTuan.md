# Báo cáo cá nhân — BachDangNgocTuan-2A202603314

## 1. Thông tin thành viên

- Họ tên: Bạch Đăng Ngọc Tuấn
- MSSV: 2A202603314
- Email: bachtuan2612@gmail.com
- Bí danh & vai trò trong nhóm: **P4 — Trưởng QC** (chẩn đoán nguyên nhân gốc, lập `ket-qua/qc6.csv`, `ket-qua/decision.md`, phụ trách máy CVAT `sequence_04`, trình bày Slide 3 và 5).

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  - Tham gia rà soát bộ ngưỡng của nhóm trong `ket-qua/thresholds.yaml` dựa trên `track_health_01..04.csv`:
    - `calib_deg: 0.5` (giữ nguyên tiêu chí lô; các camera sạch đều ≤ 0.25 deg, còn `sequence_01/cam03` nhảy 1.03–1.16 deg từ frame 8–19).
    - `moving_px: 5.5` (giữa khoảng `[4.48, 6.28]` px vì trên 11/12 camera không lệch đồng bộ, chênh lệch `moving - static` tối đa 1 frame chỉ 4.48 px, trong khi `sequence_03/cam05` lệch 6.28–13.79 px, trung vị 9.7 px).
    - `moving_speed_ms: 2.0` (xe đỗ ≤ 0.75 m/s, xe chạy ≥ 6.77 m/s).
    - `v_max_car_ms: 35`, `yaw_jump_deg: 90`, `size_cv: 0.05`, `no_support_frames: 3` (tránh nhiễu đơn lẻ và tách sạch cặp đổi ID `seq03/t4, t6` có `size_cv = 0.0208–0.0210`).
- **Cờ đã xem trên CVAT (`sequence_04`, máy phụ trách):**
  - `sequence_04` / frame `0` / `track_id=5` (`cam01`, `cam03`, `cam05` trong khung 3D CVAT) — luật `size_plausible`: **đúng (`checked=yes, correct=yes`)**. Trên ảnh và point cloud chỉ là xe con bình thường (~4.5–6 m), nhưng cuboid 3D bị kéo dài tới `l=9.50 m` (quá rộng so với thân xe) → lỗi gán nhãn `LBL`.
  - `sequence_04` / frame `4` / `track_id=90` (`cam01`, `cam03`, `cam05` trong khung 3D CVAT) — luật `no_support`: **đúng (`checked=yes, correct=yes`)**. Tại vị trí `(x=22.0, y=-9.0, z=-1.05)` trong frame 4–11 là hộp rỗng hoàn toàn, không có xe trên ảnh camera và `< 10` điểm LiDAR (`0` điểm) → box ma (`LBL` / `MDL`).
- **Một lần đổi ý khi thấy số liệu mới:**
  - Ban đầu khi thấy `track_id=90` không có xe nào trên ảnh, dễ hiểu nhầm là "cờ báo nhầm"; nhưng đối chiếu lại định nghĩa luật `no_support` (bắt box ma `< 10` điểm LiDAR), việc hộp trống rỗng chính là bằng chứng xác nhận cờ **đúng (`correct=yes`)** và cần **Rework** để xóa box ma.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  - So sánh độ lệch trung vị theo px giữa **xe đỗ** và **xe chạy** trên cùng camera:
    - **Calibration (`SNS`)**: xe đỗ và xe chạy lệch gần như nhau (ví dụ `sequence_01/cam03` f8–19: xe đỗ `18.71 px`, xe chạy `20.53 px`, chênh chỉ `+1.82 px`).
    - **Đồng bộ (`SNS`/`PRC`)**: xe đỗ vẫn khớp ảnh, chỉ xe chạy lệch mạnh theo tốc độ (ví dụ `sequence_03/cam05` f0–9: xe đỗ `1.93 px`, xe chạy `12.48 px`, chênh `+10.55 px`).

## 3. Bằng chứng

- [ket-qua/flags_04.csv](ket-qua/flags_04.csv): cập nhật `checked=yes, correct=yes` cho `track_id=5` (`size_plausible`) và `track_id=90` (`no_support`).
- [ket-qua/qc6.csv](ket-qua/qc6.csv): lập đủ 15 dòng (`sequence_01..05` × `cam01, cam03, cam05`), phân loại `Release` / `Hold` / `Rework` kèm `sync_signature`, `main_root_cause` và `condition`.
- [ket-qua/decision.md](ket-qua/decision.md): ghi quyết định bàn giao theo đơn vị nhỏ nhất có bằng chứng (camera theo khoảng frame hoặc từng track cụ thể) và điều kiện kiểm lại.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi **đồng bộ thời gian** giữa camera và LiDAR/nhãn (`moving_only`), vì xe đỗ không di chuyển nên độ lệch thời gian không gây trượt hộp, còn xe đang chạy đã đi thêm quãng đường $v \cdot \Delta t$ nên hình chiếu hộp bị lệch khỏi thân xe. Mã nguyên nhân: **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ tính khách quan của tập kiểm tra (hold-out), tránh việc nhìn thấy kết quả lỗi trên `sequence_05` rồi mới chỉnh ngưỡng cho "đẹp" (data leakage / overfitting vào tập kiểm tra). Tag `lock-d27` cố định bộ ngưỡng đã chọn từ `sequence_01..04` trước khi đo hiệu năng thật trên `sequence_05`.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là: (1) **Đổi ID (ID swap)** giữa hai xe ở hai vị trí cách nhau xa trong 1 bước 0.1 s (như `seq03/t4` và `t6` nhảy 84 m/s ở f11–12), hoặc (2) **Tâm box nhảy vị trí / sai hộp đột biến** ở một frame (nhưng vẫn là cùng một xe hoặc nhiễu gán nhãn). Chỉ cần mở **1 lượt ảnh** tại frame xảy ra bước nhảy (`frame_from`–`frame_to`): nếu thấy ID chuyển sang một xe khác ở làn/vị trí khác là **ID swap** (`LBL`), còn nếu vẫn chỉ một xe nhưng hộp bị kéo/dịch tâm bất thường là lỗi vị trí/kích thước hộp (`LBL`).
