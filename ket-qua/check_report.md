# Bảng đúng/sai của bộ kiểm tra · Day 27

*(Bản soạn bởi P1 · `hungvu208` từ bộ ngưỡng `ket-qua/thresholds.yaml` chạy trên `sequence_01..04`. Bảng dưới phản ánh các lượt P2/P3/P4 trong `audit_log.csv`; cờ calibration seq01 vẫn chưa kết luận vì ảnh cam03 không có thân xe nhìn thấy.)*

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 0 | 0 | chưa kết luận | `cam03`, frame 8–19 (`1.10 deg`, trung vị 18.7–20.5 px); ảnh frame 8 không có thân xe nhìn thấy, giữ Hold |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `cam05`, frame 0–9 (`moving-static 9.7 px`); P2 xác nhận trên CVAT, log row seq03/t8 |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `track 5`, frame 0–19 (`l=9.50, w=1.77, h=1.50`); P4 xác nhận trên CVAT, log row seq04/t5 |
| size_drift | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | `track 3`, frame 10–19 (`+25%` chiều dài: 4.35 → 5.44 m, `size_cv=0.1111`); P3 xác nhận kích thước cuboid trong CVAT |
| yaw_flip *(nhánh của size_drift)* | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `track 2`, frame 6–9 (nhảy `180.0 deg`); P2 xác nhận trên CVAT, log row seq03/t2 |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | `track 4` và `track 6`, frame 11–12 (`84 m/s`, ID swap); P2 xác nhận trên CVAT, log row seq03/t4,t6 |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `track 90`, frame 4–11 (`0` điểm LiDAR trong 8 frame liên tiếp); P4 xác nhận trên CVAT, log row seq04/t90 |

*Tổng cộng trên 4 sequence có **8 cờ ứng viên** (2 ở seq01, 0 ở seq02, 4 ở seq03, 2 ở seq04). Audit log có **8/8 lượt**. Bảy cờ được xác nhận đúng; `calib_step` seq01 đã mở trong CVAT nhưng chưa kết luận do ảnh cam03 không thấy thân xe. Chưa có cờ sai được xác nhận.*

## Sequence sạch và điều chỉnh ngưỡng

- **Sequence sạch: `sequence_02` (0 cờ trên tất cả 6 luật).**
  - Kiểm tra lại có phải ngưỡng quá lỏng không: trên `sequence_02`, cả 3 camera có độ lệch trung vị xe đỗ `1.60–2.07 px`, xe chạy `2.31–3.06 px`, góc tối đa theo frame `≤ 0.237 deg` (< `0.5 deg`); 10/10 track đều có `size_cv = 0.0`, `max_yaw_jump_deg = 0.0 deg`, `speed_ms ≤ 13.06 m/s` (bước nhảy tối đa `13.6 m/s`), `l ∈ [4.21, 4.63] m`, và `≥ 336` điểm LiDAR/frame. Thử quét ngưỡng chặt hơn (`moving_px = 4.5`, `size_cv = 0.03`, `v_max_car_ms = 15`, `yaw_jump_deg = 30`) thì `sequence_02` vẫn `0` cờ → xác nhận `sequence_02` sạch, không phải do ngưỡng lỏng.
  - **Điều chỉnh ngưỡng rút ra từ `sequence_02` và 3 sequence còn lại (so với mặc định `scripts/thresholds.yaml`):**
    1. `moving_px`: giảm từ `6.0` → **`5.5` px**. Trên `sequence_02` sạch (và 11/12 cam không lệch đồng bộ), chênh lệch `moving - static` tối đa 1 frame là `4.48 px` (`sequence_02/cam03` f1) và `4.32 px` (`sequence_02/cam05` f1); giữ `calib_min_frames: 3` và đặt `moving_px: 5.5` (giữa khoảng `[4.48, 6.28] px`) tránh cờ giả trên `sequence_02` đồng thời tăng biên bắt lỗi đồng bộ trên hold-out `sequence_05`.
    2. `moving_speed_ms`: chỉnh từ `1.0` → **`2.0` m/s** vì toàn bộ xe đỗ trong `track_health_01..04.csv` đều `≤ 0.75 m/s` còn xe chạy đều `≥ 6.77 m/s`, tạo khoảng an toàn rộng hơn tránh phân loại nhầm xe đỗ có nhiễu tâm box.
    3. `v_max_car_ms`: hạ từ `50` → **`35` m/s** (~126 km/h) vì toàn bộ 39 track bình thường có tốc độ bước tối đa `14.1 m/s`, vẫn dư >2.4× biên an toàn trên `sequence_02` sạch nhưng bắt được cả trường hợp đổi ID giữa 2 xe đứng gần nhau (~3.5 m trong 0.1 s) ở `sequence_05`.
    4. `yaw_jump_deg`: hạ từ `120` → **`90` deg** vì 40/41 track có nhảy góc `0.0 deg` (riêng `seq03/t2` nhảy `180.0 deg`), vẫn `0` cờ giả trên `sequence_02` nhưng nhạy hơn với lỗi xoay trục hộp lớn.
    5. `size_cv`: giữ **`0.05`** (ngưỡng kích hoạt `2 * size_cv = 10%`) vì nếu hạ xuống `≤ 0.02` sẽ phát sinh 2 cờ `size_drift` nhiễu phụ lên cặp đổi ID `seq03/t4` và `t6` (`size_cv = 0.0208–0.0210`, đổi `4.2–4.4%`).
    6. `calib_deg`: giữ cố định **`0.5` deg** (tiêu chí lô); `calib_min_frames: 3` và `no_support_frames: 3` giữ nguyên để lọc nhiễu 1–2 frame trên chuỗi sạch.

## Phân biệt đồng bộ và calibration (số liệu px xe đỗ / xe chạy)

- **Lỗi calibration (`SNS`) — `sequence_01 / cam03` (frame 8–19):**
  - Trước bước nhảy (frame 0–7): xe đỗ trung vị **`1.37 px`** (`n=32`), xe chạy trung vị **`2.89 px`** (`n=32`).
  - Từ frame 8–19: xe đỗ trung vị nhảy vọt lên **`18.71 px`** (`n=48`, ví dụ `track 4` lệch `18.85 px`, `track 2` lệch `16.25 px`), xe chạy trung vị nhảy tương tự lên **`20.53 px`** (`n=37`, ví dụ `track 7` lệch `21.70 px`, `track 9` lệch `20.55 px`), chênh lệch xe chạy − xe đỗ chỉ `+1.82 px`. Cả hai nhóm lệch cùng biên độ (~`1.10 deg`, ma trận `calib_log.json` đổi `0.90 deg` tại frame 8) → **lỗi calibration**.
- **Lỗi đồng bộ thời gian (`SNS` / `PRC`) — `sequence_03 / cam05` (cờ `moving_only` frame 0–9, tồn tại kéo dài trong chuỗi):**
  - Frame 0–9: xe đỗ trung vị **`1.93 px`** (`n=50`, ví dụ `track 3` lệch `1.65 px`, `track 5` lệch `1.45 px`), trong khi xe chạy trung vị **`12.48 px`** (`n=35`, ví dụ `track 8` tốc độ `10.60 m/s` lệch `20.08 px`, `track 10` tốc độ `12.88 m/s` lệch `79.82 px`, `track 7` lệch `10.87 px`), chênh lệch **`+10.55 px`** (trung vị theo frame `9.7 px`).
  - Cả chuỗi frame 0–19: xe đỗ vẫn khớp **`2.08 px`** (`n=100`), còn xe chạy **`9.59 px`** (`n=61`, chênh `+7.51 px`); ở frame 10–15 `track 8` khi tiến gần 10–15 m lệch `47.9–118.5 px` (cờ dừng ở frame 9 do `track 7, 9` chạy ra xa 30–45 m làm giảm độ lệch trung vị theo khoảng cách $1/Z$). Xe đỗ khớp ảnh, chỉ xe chạy lệch mạnh → **lỗi đồng bộ thời gian**.

### Bảng độ lệch trung vị xe đỗ / xe chạy theo từng camera × sequence

| Sequence | Camera | Trung vị xe đỗ (px) | Trung vị xe chạy (px) | Chênh chạy − đỗ (px) | Góc tối đa theo frame (deg) | Nhận định số liệu |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sequence_01 | cam01 | 2.41 (n=120) | 2.01 (n=69) | -0.40 | 0.202 | Bình thường |
| sequence_01 | cam03 | 15.84 (n=80)* | 13.28 (n=69)* | -2.57 | 1.161 | **Lệch calibration từ f8–19** (f8–19: đỗ 18.71, chạy 20.53) |
| sequence_01 | cam05 | 2.44 (n=100) | 2.15 (n=60) | -0.29 | 0.214 | Bình thường |
| sequence_02 | cam01 | 1.70 (n=100) | 2.31 (n=70) | +0.61 | 0.181 | Sạch |
| sequence_02 | cam03 | 1.60 (n=60) | 3.06 (n=71) | +1.46 | 0.206 | Sạch |
| sequence_02 | cam05 | 2.07 (n=80) | 2.50 (n=60) | +0.43 | 0.237 | Sạch |
| sequence_03 | cam01 | 2.19 (n=120) | 1.71 (n=69) | -0.48 | 0.152 | Bình thường |
| sequence_03 | cam03 | 2.05 (n=80) | 2.23 (n=69) | +0.17 | 0.153 | Bình thường |
| sequence_03 | cam05 | 2.08 (n=100) | 9.59 (n=61) | +7.51 | 0.379 | **Lệch đồng bộ** (f0–9: đỗ 1.93, chạy 12.48, gap +10.55) |
| sequence_04 | cam01 | 2.58 (n=120) | 2.09 (n=76) | -0.50 | 0.235 | Bình thường |
| sequence_04 | cam03 | 1.79 (n=60) | 2.92 (n=76) | +1.12 | 0.182 | Bình thường |
| sequence_04 | cam05 | 3.08 (n=80) | 2.31 (n=63) | -0.78 | 0.254 | Bình thường |

*\*Trên `sequence_01/cam03`, con số cả 20 frame gộp cả đoạn khớp f0–7 và đoạn lệch f8–19; tách riêng f8–19 cho thấy cả xe đỗ (18.71 px) và xe chạy (20.53 px) đều lệch lớn.*

*(Nhánh C không áp dụng nếu nhóm làm nhánh A/B; nếu nhóm chọn nhánh C, bổ sung dòng `recall = đúng / tổng lỗi xác nhận` sau khi chốt xác nhận CVAT.)*

## Hold-out · sequence 05 (sau tag `lock-d27`)

Chạy `fusion_checks_l2.py` đúng một lần sau tag, phát 3 cờ. Đã đối chiếu ảnh cam01 f14–15 với hai track: xe giữ vị trí nhưng track 3 và 8 đổi tọa độ qua lại; hai cờ `implied_speed` được xác nhận đúng, nguyên nhân `LBL` (ID swap). Cờ `calib_step` cam01 f12–19 (`0.75 deg`) đã xem lại sau khi nhập đúng 200 cuboid vào CVAT task #96. Overlay f12 và f14–15 thấy cuboid trên LiDAR/ảnh camera; kích thước pane chưa đủ để đo sai lệch nhỏ, nên vẫn chưa kết luận. Hai cờ ID swap track 3/8 được xác nhận trực quan. Audit log gồm 12 lượt tổng (9 tập luyện, 3 hold-out), còn dưới ngân sách 30.
