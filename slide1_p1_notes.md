# Ghi chú Slide 1 · Ngưỡng và Lý do (P1 · hungvu208)

*(Gửi P3 để đưa vào `ket-qua/present.pdf` — chỉ dùng bảng/số liệu, không dán ảnh dữ liệu.)*

## Bảng ngưỡng nhóm đã chọn (`ket-qua/thresholds.yaml`)

| Tham số | Giá trị | Phân bố thực tế trên `sequence_01..04` (41 track, 12 cam) | Lý do chọn |
| --- | ---: | --- | --- |
| `calib_deg` | `0.5` | Cam sạch `≤ 0.25°`; `seq01/cam03` f8–19 nhảy `1.03–1.16°` | Tiêu chí lô cố định |
| `calib_min_frames` | `3` | Nhiễu chuỗi sạch kéo dài 1–2 frame; lỗi thật 10–12 frame | Lọc nhiễu đơn lẻ (0.3 s) |
| `moving_px` | `5.5` | 11/12 cam không lệch đồng bộ max `4.48 px`; `seq03/cam05` f0–9 đạt `6.28–13.79 px` (med `9.7 px`) | Giữa `[4.48, 6.28]`, 0 cờ giả ở `seq02` |
| `moving_speed_ms` | `2.0` | Xe đỗ `0.00–0.75 m/s` (25 track); xe chạy `6.77–13.36 m/s` (16 track) | Nằm giữa khoảng trống `[0.75, 6.77]` |
| `size_cv` | `0.05` | 38 track `0.0`; ID swap `seq03/t4,t6` `0.021` (4.4%); trôi thật `seq01/t3` `0.111` (25%) | Tách trôi thật (`>10%`) khỏi ID swap |
| `yaw_jump_deg` | `90` | 40/41 track `0.0°`; `seq03/t2` lật `180.0°` | Không xe nào quay >90°/0.1 s |
| `v_max_car_ms` | `35` | 39 track thường max bước `14.1 m/s`; ID swap `seq03/t4,t6` nhảy `84.4–84.5 m/s` | Dư 2.4× xe thật, bắt cả ID swap gần |
| `no_support_frames` | `3` | 40 track thật `≥ 336` điểm LiDAR; box ma `seq04/t90` `0` điểm suốt 8 frame | Tránh che khuất 1–2 frame, bắt chắc box ma |

## Điểm nhấn trình bày (≤ 1 phút cho Slide 1)
1. **Ngưỡng dựa trên số liệu:** Các giá trị được chọn từ phân bố 41 track trong `track_health_01..04.csv`; `sequence_02` có 0 cờ với bộ ngưỡng hiện tại.
2. **Lý do chọn:** `moving_px = 5.5`, `v_max_car_ms = 35`, `yaw_jump_deg = 90` tách các giá trị bất thường trong bốn sequence; `size_cv = 0.05` và `calib_min_frames = 3` hạn chế cờ do ID swap (`seq03/t4,t6`) và nhiễu ngắn (`seq02/cam03` f1 `4.48 px`). Hold-out `sequence_05` chưa có trong repo nên chưa xác nhận trên hold-out.
3. **Kết quả script trên tập luyện:** 8 dòng cờ ứng viên (2 ở `seq01`, 0 ở `seq02`, 4 ở `seq03`, 2 ở `seq04`). Audit log ghi 9/30 lượt (8 lượt cờ: 7 cờ đúng, 1 cờ calibration `seq01` chưa kết luận vì ảnh `cam03` không thấy thân xe; thêm 1 lượt P1 kiểm chứng chuỗi sạch `seq02/t9` xác nhận `Release`). Hiện chưa có cờ sai được xác nhận.

## Trạng thái chốt
- `ket-qua/thresholds.yaml` đã được khóa tại tag Git **`lock-d27`** (commit `7052378`).
- Đối chiếu `checked/correct` với audit log (`9/30` lượt): 4 cờ `seq03` do P2 xác nhận; `seq04/t5` và `seq04/t90` do P4 xác nhận; P3 xem `seq01/t3` và mở cờ `calib_step` nhưng giữ đúng trạng thái chưa kết luận; P1 kiểm chứng sạch `seq02/t9` (`audit_log.csv` dòng 10).
