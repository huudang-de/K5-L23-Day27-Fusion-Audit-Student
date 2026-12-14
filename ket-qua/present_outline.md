# Khung 5 slide · Kiểm định hợp nhất Camera–LiDAR

> Khung trình bày theo yêu cầu Day 27. Điền số liệu thật từ `ket-qua/` trước khi nộp; không suy diễn kết quả từ ảnh CVAT chưa xác minh. Không chèn ảnh chụp dữ liệu.

## Slide 1 — Ngưỡng đã khóa và căn cứ

- Phạm vi: sequence 01–04; phiên bản ngưỡng/tag: `[commit hoặc tag lock-d27]`.
- Bảng: luật | ngưỡng đã chọn | phân bố quan sát được | lý do.
- Giữ `calib_deg = 0.5°` theo rubric. Điền các ngưỡng còn lại từ `ket-qua/thresholds.yaml` và số liệu trong `track_health_01..04.csv`.
- Nguồn: `ket-qua/thresholds.yaml`, `ket-qua/track_health_01..04.csv`.

## Slide 2 — Một cờ đúng, một cờ sai

- Cờ đúng: `[seq, rule, cam/track, frame range, giá trị]` → bằng chứng `[dòng audit_log/check_report]`.
- Cờ sai: `[seq, rule, cam/track, frame range, giá trị]` → vì sao sai `[dòng audit_log/check_report]`.
- Bảng precision: từng luật, số cờ đã xem, số đúng, precision theo dạng `đúng/đã xem`.
- Nguồn: `ket-qua/flags_01..04.csv`, `ket-qua/audit_log.csv`, `ket-qua/check_report.md`.

## Slide 3 — Tách calibration khỏi đồng bộ thời gian

- So sánh cùng camera và frame: xe đỗ `[track, median residual px]`; xe chạy `[track, median residual px, tốc độ]`.
- Dấu calibration: xe đỗ và xe chạy lệch gần tương tự.
- Dấu đồng bộ: xe đỗ khớp hơn; độ lệch xe chạy tăng theo tốc độ.
- Kết luận có điều kiện: `[calibration / đồng bộ / chưa đủ bằng chứng]`, khoảng frame `[ ]`.
- Nguồn: `ket-qua/check_report.md`, `ket-qua/audit_log.csv` và các dòng cờ liên quan.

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
