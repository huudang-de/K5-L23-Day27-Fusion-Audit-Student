# Khung 5 slide · Kiểm định hợp nhất Camera–LiDAR

> Khung trình bày theo yêu cầu Day 27. Điền số liệu thật từ `ket-qua/` trước khi nộp; không suy diễn kết quả từ ảnh CVAT chưa xác minh. Không chèn ảnh chụp dữ liệu.

## Slide 1 — Ngưỡng đã khóa và căn cứ

- Phạm vi: sequence 01–04; ngưỡng trong `ket-qua/thresholds.yaml`; chưa có tag `lock-d27` trong repo hiện tại.
- Bảng: luật | ngưỡng đã chọn | phân bố quan sát được | lý do.
- `calib_deg = 0.5°` (rubric); `calib_min_frames = 3`; `moving_px = 5.5`; `moving_speed_ms = 2.0`; `size_cv = 0.05`; `yaw_jump_deg = 90°`; `v_max_car_ms = 35`; `no_support_frames = 3`.
- Bộ kiểm tra phát 8 dòng cờ ứng viên trên seq01–04 (2/0/4/2); audit log ghi đủ 8 lượt: 7 đúng, 1 calib_step seq01 chưa kết luận vì ảnh cam03 không thấy thân xe.
- Căn cứ: xe đỗ 0–0.75 m/s, xe chạy 6.77–13.36 m/s; seq01/t3 trôi kích thước 25%; seq03/t2 lật yaw 180°; cặp t4/t6 nhảy 84 m/s; seq04/t90 không có điểm trong 8 frame.
- Nguồn: `ket-qua/thresholds.yaml`, `ket-qua/track_health_01..04.csv`.

## Slide 2 — Một cờ đúng, một cờ sai

- Cờ đúng: `[seq, rule, cam/track, frame range, giá trị]` → bằng chứng `[dòng audit_log/check_report]`.
- Cờ sai: `[seq, rule, cam/track, frame range, giá trị]` → vì sao sai `[dòng audit_log/check_report]`.
- Bảng precision: từng luật, số cờ đã xem, số đúng, precision theo dạng `đúng/đã xem`.
- Nguồn: `ket-qua/flags_01..04.csv`, `ket-qua/audit_log.csv`, `ket-qua/check_report.md`.

## Slide 3 — Tách calibration khỏi đồng bộ thời gian

- **Seq01/cam03, frame 8–19:** đỗ 18.71 px (n=48), chạy 20.53 px (n=37), chênh +1.82 px; cả hai nhóm cùng lệch → chữ ký số liệu của calibration.
- **Seq03/cam05, frame 0–9:** đỗ 1.93 px (n=50), chạy 12.48 px (n=35), chênh +10.55 px; ví dụ track 8 chạy 10.60 m/s, residual 20.08 px → chữ ký số liệu của lệch đồng bộ.
- Dấu calibration: xe đỗ và xe chạy lệch gần tương tự.
- Dấu đồng bộ: xe đỗ khớp hơn; độ lệch xe chạy tăng theo tốc độ.
- Kết luận hiện tại dựa trên phép đo số; xác nhận ảnh CVAT còn chờ ghi audit log.
- Nguồn: `ket-qua/check_report.md`, `ket-qua/flags_01..04.csv`.

## Slide 4 — Hold-out sequence 05

- Ngưỡng dùng: đúng bản đã khóa tại `lock-d27`; xác nhận đã chạy đúng một lần.
- Tổng cờ: `[ ]`; đã kiểm bằng ảnh: `[ ]`; đúng `[ ]`; sai `[ ]`; chưa kiểm `[ ]`.
- Bảng kết quả theo luật: `rule | flags | checked | correct | false`.
- Nêu rõ luật/sequence không có cờ và giới hạn bằng chứng.
- Nguồn: `ket-qua/flags_holdout.csv`, `ket-qua/audit_log.csv`.

## Slide 5 — Quyết định bàn giao và điều kiện mở lại

- Tóm tắt Release `[ ]` · Hold `[ ]` · Rework `[ ]` theo đơn vị nhỏ nhất có bằng chứng.
- Mỗi dòng: `sequence/camera/track/frame | quyết định | số liệu | nguyên nhân LBL/MDL/SNS/PRC | điều kiện`.
- Phần chưa kiểm phải để Hold, ghi `sync_signature=chua_kiem` và điều kiện cần xác minh.
- Nguồn: `ket-qua/qc6.csv`, `ket-qua/decision.md`, `report/team/group_report.md`.
