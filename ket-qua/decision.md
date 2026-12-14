# Quyết định bàn giao · Day 27

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| sequence_01 | `cam03` (f8–19) & `track 3` (f10–19) | Hold | Xe đỗ nhảy từ 1.37 px lên 18.71 px, xe chạy 20.53 px (`1.10 deg`); `track 3` `size_cv=0.1111` (+25%) | Xác nhận 2 cờ trên CVAT; nếu đúng chuyển **Rework** (`SNS` cho `cam03` f8–19, `LBL` cho `track 3`) |
| sequence_01 | `cam01`, `cam05` | Release | Xe đỗ 2.41–2.44 px, xe chạy 2.01–2.15 px, góc tối đa ≤ 0.214 deg, 0 cờ | — |
| sequence_02 | Cả sequence (`cam01`, `cam03`, `cam05`) | Release | 0 cờ trên cả 6 luật; xe đỗ 1.60–2.07 px, xe chạy 2.31–3.06 px, góc ≤ 0.237 deg, 10/10 track `size_cv=0.0` | — |
| sequence_03 | `cam05` (f0–19) | Rework | `moving_only` f0–9 (`moving-static 9.7 px`; xe đỗ 1.93 px vs xe chạy 12.48 px, gap +10.55 px), `checked=yes, correct=yes` | Đồng bộ lại timestamp `cam05` (`SNS` / `PRC`) và kiểm lại độ lệch xe chạy < 5.5 px |
| sequence_03 | `track 2` (f6–9), `track 4` & `track 6` (f11–12) | Rework | `track 2` `max_yaw_jump_deg=180.0 deg`; `track 4` & `track 6` `implied_speed=84 m/s` (đổi ID), `checked=yes, correct=yes` | Sửa hướng cuboid `track 2` và tách lại ID `track 4`/`6` (`LBL`), chạy lại kiểm tra track |
| sequence_03 | `cam01`, `cam03` | Release | Xe đỗ 2.05–2.19 px, xe chạy 1.71–2.23 px, góc ≤ 0.153 deg | — |
| sequence_04 | `track 5` (f0–19), `track 90` (f4–11) | Rework | `track 5` `l=9.50 m` (xe thường ~4.5 m, box quá rộng); `track 90` `< 10 pts` (box ma trống rỗng), cả 2 `checked=yes, correct=yes` | Gán lại kích thước `track 5` (`LBL`) và xóa box ma `track 90` (`LBL`/`MDL`), chạy lại `fusion_checks_l2.py` |
| sequence_04 | `cam01`, `cam03`, `cam05` (sensor/sync) | Release | Xe đỗ 1.79–3.08 px, xe chạy 2.09–2.92 px, góc ≤ 0.254 deg | — |
| sequence_05 | track 3 và track 8 (f14–15) | Rework | `implied_speed` 95 m/s và 91 m/s. Ảnh cam01 f14–15 cho thấy xe giữ nguyên vị trí; hai cuboid đổi chỗ giữa `(18.91,-6.07)` và `(13.63,1.77)` → ID swap, `checked=yes, correct=yes`, nguyên nhân `LBL` | Sửa ID track 3/8 từ f15 và kiểm lại hình chiếu cả ba camera |
| sequence_05 | `cam01` (f12–19) | Hold | `calib_step` `0.75 deg` từ f12. Task #96 đã nạp 200 cuboid; đã xem f12 và f14–15, overlay đặt trên xe trong LiDAR và camera. Pane hiện tại chưa đủ lớn để đo sai lệch nhỏ do bước calibration 0.75° | Đo residual pixel cam01 tại f11–12 so với hình chiếu cuboid; nếu có offset nhất quán qua nhiều xe thì xác nhận calibration, còn pane nhỏ hiện tại chưa phân biệt được sai lệch nhỏ 0.75° |
| sequence_05 | `cam03`, `cam05` | Hold | Không có cờ riêng cho hai camera; chờ kiểm hình chiếu sau khi sửa ID swap track 3/8 | Kiểm lại track 3/8 trên hai camera sau khi sửa nhãn; chuyển Release khi không còn lệch |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
