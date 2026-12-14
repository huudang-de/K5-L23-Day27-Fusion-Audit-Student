# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: DTH
- Lớp / Level: L2B
- Nhánh thực hiện: A (dùng sáu luật có sẵn, điều chỉnh ngưỡng)
- Thành viên và phân công: xem [TEAM.md](../../TEAM.md).
- Repo: `K5-L2B-DAY27-DTH-FusionAudit`.

## 2. Ngưỡng và kiểm định sequence 01–04

Ngưỡng được khóa tại tag `lock-d27` (commit `7052378`). Sáu luật kiểm tra phát 8 cờ ứng viên trên bốn sequence: 2 ở `sequence_01`, 0 ở `sequence_02`, 4 ở `sequence_03`, 2 ở `sequence_04`. Audit log có 9 lượt trên tập luyện (8 lượt kiểm cờ và 1 spot-check sạch ở `sequence_02`): 7 cờ đúng, 0 sai xác nhận và 1 cờ calib `sequence_01/cam03` chưa kết luận. Chi tiết và giới hạn bằng chứng nằm trong [check_report.md](../../ket-qua/check_report.md) và [audit_log.csv](../../ket-qua/audit_log.csv).

`sequence_02` là chuỗi sạch theo các luật và ngưỡng đã chọn. Trên `sequence_01/cam03` frame 8–19, xe đỗ và chạy cùng tăng residual (18.71 px và 20.53 px), phù hợp chữ ký số liệu của calibration. Trên `sequence_03/cam05` frame 0–9, xe đỗ giữ 1.93 px trong khi xe chạy đạt 12.48 px, phù hợp chữ ký lệch đồng bộ. Đây là phân loại từ số liệu; không khẳng định quan sát ảnh khi nguồn ảnh không cho thấy thân xe rõ.

## 3. Hold-out sequence 05

Sau tag `lock-d27`, bộ `fusion_checks_l2.py` chạy một lần trên thư mục nguồn `sequence_05` và xuất 3 cờ: `calib_step` ở `cam01` frame 12–19 (0.75 deg), `implied_speed` cho track 3 frame 14–15 (95 m/s), và `implied_speed` cho track 8 frame 14–15 (91 m/s). Đối chiếu ảnh cam01 f14–15 với tọa độ cuboid cho thấy hai xe giữ nguyên chỗ nhưng track 3 và 8 đổi tọa độ qua lại; hai cờ `implied_speed` xác nhận đúng (LBL). Đã nhập đúng `sequence_05/labels.json` vào CVAT task #96: 200 cuboid, 10 object/frame; frame 12 và 14–15 hiện overlay trên LiDAR và các camera. Hai ID swap track 3/8 được xác nhận trực quan. Cờ calibration 0.75° đã được xem cùng overlay nhưng pane chưa đủ lớn để đo offset nhỏ, nên vẫn chưa kết luận.

Audit log hiện ghi 12 lượt (9 training, 3 hold-out), trong giới hạn 30. Track 3/8 đã xác nhận trực quan trên ảnh và overlay CVAT; `calib_step` vẫn chưa kết luận do cần đo residual pixel của cam01 qua f11–19.

## 4. Quyết định bàn giao

Tổng hợp trong [qc6.csv](../../ket-qua/qc6.csv) và [decision.md](../../ket-qua/decision.md): 9 đơn vị Release, 3 Rework và 3 Hold. Rework gồm `sequence_03` (cam05 đồng bộ, track 2/4/6), `sequence_04` (track 5/90), và `sequence_05` (ID swap track 3/8). Calibration `sequence_01/cam03` và `sequence_05/cam01` vẫn chưa chốt; `sequence_05/cam03` và `cam05` chờ kiểm lại sau khi sửa track.

## 5. Đóng góp và trình bày

- P1 chốt ngưỡng và Slide 1; P2 chạy kiểm tra, kiểm cờ `sequence_03` và hold-out; P3 quản lý audit log, kiểm tra cờ `sequence_01` và điều phối; P4 lập QC và kiểm tra `sequence_04`.
- Bộ slide có 5 trang, không chứa ảnh dữ liệu. Slide 4 nêu 2 cờ hold-out đúng và 1 cờ calibration chưa kết luận.
- Báo cáo cá nhân của từng thành viên nằm trong `report/team/`.
