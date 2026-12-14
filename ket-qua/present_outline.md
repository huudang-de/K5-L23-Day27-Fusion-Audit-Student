# Nội dung 5 slide · Kiểm định hợp nhất Camera–LiDAR

## Slide 1 — Ngưỡng khóa và căn cứ

- Ngưỡng đã khóa ở tag `lock-d27`, commit `7052378`.
- Bộ ngưỡng dùng 6 luật có sẵn; xe đỗ 0–0.75 m/s, xe chạy 6.77–13.36 m/s.
- Các dấu hiệu rõ: `sequence_01/t3` trôi kích thước 25%; `sequence_03/t2` yaw flip 180°; cặp `sequence_03/t4,t6` nhảy khoảng 84 m/s; `sequence_04/t90` không có điểm LiDAR trong 8 frame.
- Nguồn: `thresholds.yaml`, `track_health_01..04.csv`.

## Slide 2 — Cờ đã xác nhận và cờ còn mở

- `sequence_03/cam05`, `moving_only`, f0–9: đúng; xe đỗ 1.93 px, xe chạy 12.48 px (gap +10.55 px), P2 xác nhận trên CVAT.
- `sequence_04/track 90`, `no_support`, f4–11: đúng; 0 điểm LiDAR trong 8 frame, P4 xác nhận trên CVAT.
- Tổng cờ luyện tập: 8; 7 đúng, 0 sai được xác nhận, 1 calibration `sequence_01/cam03` chưa kết luận. Hold-out có thêm 2 cờ ID swap đã xác nhận đúng và 1 calibration chưa kết luận.
- Không có cờ sai đã xác nhận; không bịa ví dụ sai để lấp slide.
- Nguồn: `flags_01..04.csv`, `audit_log.csv`, `check_report.md`.

## Slide 3 — Calibration hay đồng bộ?

- `sequence_01/cam03`, f8–19: xe đỗ 18.71 px, xe chạy 20.53 px, chênh +1.82 px; chữ ký số liệu phù hợp calibration. Ảnh frame 8 không cho kết luận trực quan, nên camera còn Hold.
- `sequence_03/cam05`, f0–9: xe đỗ 1.93 px, xe chạy 12.48 px, chênh +10.55 px; chỉ nhóm xe chạy lệch, P2 xác nhận là lỗi đồng bộ.
- Nguồn: `check_report.md`, `audit_log.csv`.

## Slide 4 — Hold-out sequence 05

- Chạy đúng một lần sau tag `lock-d27`; tổng cộng 3 cờ.
- `implied_speed`: track 3 f14–15, 95 m/s, đúng (ID swap); track 8 f14–15, 91 m/s, đúng (ID swap).
- `calib_step`: cam01 f12–19, 0.75 deg; đã nạp 200 cuboid vào task #96; overlay f12 đã xem, cần đo pixel-level vì bước 0.75° nhỏ.
- Audit log ghi 12 lượt tổng (9 tập luyện, 3 hold-out), trong giới hạn 30. Task #96 đã có 200 cuboid; pane hiện tại chưa đủ để đo chính xác độ lệch cam01 0.75°.
- Nguồn: `flags_holdout.csv`, `qc6.csv`.

## Slide 5 — Quyết định bàn giao

- QC6: 9 Release, 3 Hold, 3 Rework.
- Rework: `sequence_03` (sync cam05 và lỗi track 2/4/6); `sequence_04` (track 5 kích thước bất thường, track 90 box ma); `sequence_05` track 3/8 (ID swap).
- Hold: `sequence_01/cam03` và `sequence_05/cam01` calibration cần so cuboid; sequence05 cam03/cam05 cần kiểm lại sau sửa track.
- Nguồn: `qc6.csv`, `decision.md`, `group_report.md`.
