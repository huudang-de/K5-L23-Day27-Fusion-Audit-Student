# Day 27 · Checklist phân công kiểm định Camera–LiDAR

**Phút 80** khóa ngưỡng và đẩy tag `lock-d27` trước khi chạy sequence 05. **Phút 135** đẩy đủ bài nhóm và 4 báo cáo cá nhân. **Phút 180** hoàn thành trình bày và kiểm tra việc nộp LMS.

## Phân công đề xuất

| Bí danh | GitHub | Vai trò | Máy CVAT | Phần trình bày |
| --- | --- | --- | --- | --- |
| P1 | **hungvu208** · Vũ Hữu Hưng · `2A202603306` | Trưởng guideline, chốt ngưỡng và viết báo cáo kiểm tra | 02 | Slide 1 · Ngưỡng |
| P2 | **hungnv0903** · Nguyễn Văn Hùng · `2A202603295` | Chạy lệnh, quản lý cờ, kiểm checkpoint và đẩy bài | 03, sau khóa thêm 05 nếu cần | Slide 4 · Hold-out |
| P3 | **huudang-de** · Nguyễn Hữu Đăng · `2A202603300` | Trưởng nhật ký kiêm điều phối, tổng hợp báo cáo và slide | 01 | Slide 2 · Cờ đúng và sai |
| P4 | **Tuan-Bach** · Bạch Đăng Ngọc Tuấn · `2A202603314` | Trưởng QC, xác định nguyên nhân và quyết định bàn giao | 04 | Slide 3 và 5 · Chẩn đoán và quyết định |

Email P1 · `hungdabc1234@gmail.com` · P2 · `83279489+hungnv0903@users.noreply.github.com` · P3 · `208758193+huudang-de@users.noreply.github.com` · P4 · `bachtuan2612@gmail.com`.

Mỗi sequence chỉ nạp lên **một máy CVAT**. Ai muốn xem ảnh thì đến máy phụ trách. P2 có thể chạy script trên cả gói dữ liệu. Các tệp kết quả dưới đây nằm trong `ket-qua/` trừ khi ghi đường dẫn khác.

## Trước buổi và T1 · 0–15 phút

- [ ] **P3** kiểm tra fork public, quyền của 3 cộng tác viên và URL HTTPS chung. Tên trên `origin` khi lập kế hoạch là `K5-L23-Day27-Fusion-Audit-Student`. Đổi theo mẫu `K5-<Level>-DAY27-<TenNhom>-FusionAudit` khi chốt lớp và tên nhóm, rồi cập nhật `origin` trên cả 4 máy.
- [ ] **P1, P2, P4** gửi họ tên, MSSV và email cho P3. **P3** điền đủ 4 dòng trong [TEAM.md](TEAM.md), tên nhóm, lớp, repo và nhánh A/B/C đã thống nhất.
- [ ] **Mỗi người** cài phụ thuộc, chạy `python check_setup.py`, chuẩn bị CVAT local ≥ 2.84.0 bằng tài khoản riêng. Khi có gói thực hành, giải nén vào `data/` và chạy `python check_setup.py --data data --cvat-url http://localhost:8080`.
- [ ] **Mỗi người** dùng [lệnh T1](ngay-27/lab-27.md) cho sequence được giao trong 01–04. Ghi zip ra `../d27-cvat/`, tạo task 3D và nạp cuboid từ `labels.json`.
- [ ] **Cả nhóm** xem frame 0 của sequence 01 trên máy P3. **P3** ghi ID xe đỗ, xe chạy và điểm bất đồng giữa LiDAR, ảnh, cuboid vào `TEAM.md`. Lượt làm quen này được miễn tính quỹ.

## Việc riêng theo vai trò

### P1 · hungvu208 — Ngưỡng và báo cáo kiểm tra

- [ ] **15–40′** Nhận 4 bảng sức khỏe từ P2. So sánh phân bố trên cả 4 sequence, chép [mẫu ngưỡng](templates/thresholds.yaml) thành `ket-qua/thresholds.yaml`. Giữ `calib_deg: 0.5`.
- [ ] Ghi `# lý do:` kèm số liệu ngay trên từng dòng `calib_min_frames`, `moving_px`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames`. Giải thích thêm `moving_speed_ms` theo mẫu. Gửi bản đã chốt cho P2.
- [ ] **40–80′** Lập `check_report.md` theo [mẫu](templates/check_report.md). Đối chiếu cờ P2 và nhật ký P3, ghi tổng số cờ, số đã xem, đúng, sai và precision dạng **đúng/đã xem** cho từng luật. Nêu cả sequence không có cờ và việc chỉnh ngưỡng nếu có.
- [ ] Nhận số px từ P4, bổ sung kết luận calibration hay đồng bộ. Nếu đổi ngưỡng trước khi khóa, báo P2 chạy lại phần bị ảnh hưởng và đối chiếu lại các cờ đã xem. Chuyển báo cáo cho P2 trước phút 80.
- [ ] **80–135′** Gửi P3 bảng ngưỡng có số liệu và kiểm tra số trên slide 1–2 với bản đã khóa.

### P2 · hungnv0903 — Chạy lệnh và quản lý bản nộp

- [ ] **15–40′** Dùng `python -m labkit --health sequence_0N` lần lượt cho 01–04 theo [sổ lệnh](ngay-27/lab-27.md). Gửi ngay 4 tệp `track_health_01.csv` đến `track_health_04.csv` cho P1.
- [ ] **40–80′** Chạy `scripts/fusion_checks_l2.py` với `ket-qua/thresholds.yaml` trên 01–04, xuất 4 tệp `flags_01.csv` đến `flags_04.csv`. Gửi danh sách cờ cho cả nhóm chọn mẫu.
- [ ] Sau mỗi lần P3 xác nhận kết quả, điền `checked=yes` và `correct=yes` hoặc `correct=no` vào cờ tương ứng. Giữ nguyên trạng thái chưa xác nhận cho cờ chưa xem. Báo P1 khi số liệu sẵn sàng.
- [ ] **Phút 80** Gộp đủ T1–T3 và thực hiện bước khóa ở bảng mốc bên dưới. Báo cả nhóm khi tag đã có trên fork.
- [ ] **80–95′** Sau khi coach phát gói hold-out, giải nén vào `data/`. **Chỉ P2 chạy đúng một lần** lệnh sau với bản ngưỡng đã khóa.

  ```sh
  python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
  ```

- [ ] Gửi `flags_holdout.csv` cho P3 và P4. Nếu cần xác nhận ảnh, thống nhất quỹ còn lại với P3 trước khi mở. Chuẩn bị số liệu slide 4.
- [ ] **95–135′** Gom bản cuối, chạy kiểm tra và đẩy bài theo bảng mốc. Xác nhận các tệp đã có trên nhánh chính của fork.

### P3 · huudang-de — Nhật ký, điều phối và tổng hợp

- [ ] **15–40′** Tạo `audit_log.csv` từ [mẫu](templates/audit_log.csv), chuẩn bị khung 5 slide và nhắc giờ các mốc 40, 80, 95, 135.
- [ ] **40–80′** Cùng P4 chọn **ít nhất 3 cờ mỗi luật**, hoặc tất cả nếu ít hơn. Phân để mỗi người trực tiếp xem ít nhất một cờ và có bằng chứng cho báo cáo cá nhân. Dự kiến dùng 24 lượt cho 01–04, giữ 6 cho 05, điều chỉnh theo số cờ thực tế.
- [ ] **Chỉ P3 ghi nhật ký.** Mỗi bộ `seq + frame + cam` mới tính một lượt. Ghi đủ `seq,frame,track_id,cam,reviewer,reason,finding`, dùng bí danh người xem. Xem lại cùng ảnh không tính thêm. Báo P2 cập nhật cờ và gửi P1 số lượt trước khi khóa.
- [ ] **80–95′** Tiếp tục ghi các lượt xác nhận 05 nếu có. Kiểm tổng **≤ 30 lượt cả nhóm, ≤ 10 mỗi sequence, ≤ 3 mỗi track trong sequence**.
- [ ] **95–135′** Hoàn thiện [báo cáo nhóm](report/team/group_report.md) với ngưỡng đã khóa, precision, lượt dùng trên 30, kết quả 05, quyết định, điều kiện và đóng góp từng người.
- [ ] Xuất `present.pdf` đủ 5 slide theo bảng phân công. Slide 2 cần một cờ đúng và một cờ sai có số liệu nếu quan sát được. Mỗi kết luận dẫn về một dòng bằng chứng. Chỉ dùng bảng, biểu đồ, sơ đồ. Gửi PDF và báo cáo cho P2 trước phút 135.

### P4 · Tuan-Bach — Chẩn đoán, QC 6 và quyết định

- [ ] **15–40′** Chuẩn bị [phiếu QC 6](templates/qc6.csv) và [bảng quyết định](templates/decision.md). Lập danh sách 5 sequence × 3 camera `cam01`, `cam03`, `cam05`.
- [ ] **40–80′** Chọn cờ với P3. So độ lệch trung vị theo px của xe đỗ và xe chạy trên cùng camera, ghi track và khoảng frame. Cả hai lệch tương tự gợi ý calibration, chỉ xe chạy lệch tăng theo tốc độ gợi ý đồng bộ. Chuyển bằng chứng cho P1 trước khi khóa.
- [ ] **80–95′** Đọc cờ 05 từ P2, đề xuất lượt xem cần thiết cho P3. Đối chiếu họ lỗi, camera hoặc track và frame bắt đầu–kết thúc.
- [ ] **95–135′** Hoàn tất `qc6.csv` đủ **15 dòng dữ liệu**, mỗi cặp sequence × camera một dòng. Ghi `sync_signature` là `co`, `khong` hoặc `chua_kiem`. Đối chiếu số cờ đúng và sai với các tệp cờ.
- [ ] Ghi `decision.md` theo đơn vị nhỏ nhất có bằng chứng, ví dụ một track hoặc một camera từ frame cụ thể. Chọn **Release** khi đạt, **Hold** khi thiếu bằng chứng, **Rework** khi đã xác nhận lỗi. Mỗi Hold/Rework phải có `condition` để kiểm lại.
- [ ] Với Hold/Rework đã kiểm, ghi mã gốc phù hợp. Calibration dùng `SNS`, đồng bộ dùng `SNS` hoặc `PRC`, ghost dùng `LBL` hoặc `MDL`, lỗi cuboid/ID khác dùng `LBL`. Phần chưa kiểm chọn **Hold**, ghi `sync_signature=chua_kiem`, để trống nguyên nhân hoặc ghi `chua_kiem` và nêu cách kiểm thêm.
- [ ] Gửi P3 số liệu và kết luận slide 3, 5. Chuyển hai tệp QC cho P2 trước phút 135.

## Các mốc P2 kiểm trên bản đã gộp

Chạy từ gốc repo. Mỗi checkpoint phải trả về mã `0`. P2 kiểm tra `git status --short` và `git diff --cached --name-only` trước mỗi commit.

- [ ] **15′** `python -m labkit --checkpoint team` sau khi P3 hoàn thành `TEAM.md` và ghi nhận T1.
- [ ] **40′** `python -m labkit --checkpoint thresholds` với 4 bảng sức khỏe và YAML của P1.
- [ ] **80′** `python -m labkit --checkpoint flags`. Kiểm đủ `TEAM.md`, 4 bảng sức khỏe, YAML, 4 tệp cờ, nhật ký, báo cáo kiểm tra và mã luật nếu có. Commit đủ các tệp này trên nhánh chính, rồi lần lượt chạy các lệnh sau. Xác nhận tag trên fork trỏ đúng commit vừa khóa.

  ```sh
  git tag lock-d27
  git push origin HEAD
  git push origin lock-d27
  ```

- [ ] **95′** `python -m labkit --checkpoint holdout` sau lần chạy 05 duy nhất. Giữ nguyên tag và ngưỡng.
- [ ] **135′** Kiểm đủ QC, quyết định, PDF, báo cáo nhóm và 4 báo cáo cá nhân. Đưa các tệp cần nộp vào staging, chạy `python -m labkit --checkpoint submit`, commit và `git push origin HEAD`. P3 mở URL fork trong cửa sổ ẩn danh để kiểm tra.

## Từng người tự hoàn thành

**Trước phút 135**, chép [mẫu cá nhân](report/team/MSSV_HoTen.md) thành `report/team/<MSSV>_<HoTen>.md` với họ tên không dấu, viết liền. Thay toàn bộ nội dung mẫu, ghi ngưỡng và căn cứ, cờ trực tiếp xem, lần đổi ý, cách phân biệt hai lỗi, dòng bằng chứng và trả lời đủ **3 câu Exit ticket**. Chuyển tệp cho P2 để gộp.

**Phút 135–180**, trình bày 6 phút và chất vấn 3 phút. Mỗi người tự nộp cùng URL fork public bằng tài khoản LMS riêng. Ưu tiên hoàn tất ngay trong buổi. Hạn mặc định GMT+7 cho ca sáng là trước **23h59 cùng ngày**, ca chiều/tối là trước **11h59 ngày hôm sau**. Áp dụng hạn Key Coach công bố nếu có thay đổi.

**Báo cáo và Exit ticket đã có trên fork**

- [ ] hungvu208 · Vũ Hữu Hưng · `2A202603306_VuHuuHung.md`
- [ ] hungnv0903 · Nguyễn Văn Hùng · `2A202603295_NguyenVanHung.md`
- [ ] huudang-de · `report/team/2A202603300_NguyenHuuDang.md`
- [ ] Tuan-Bach · Bạch Đăng Ngọc Tuấn · `2A202603314_BachDangNgocTuan.md`

**Đã tự nộp URL fork trên LMS**

- [ ] hungvu208
- [ ] hungnv0903
- [ ] huudang-de
- [ ] Tuan-Bach

## Nếu nhóm chọn phần nâng cao

- [ ] **Nhánh B** · P2 thêm 2 luật theo `rule_template()` trước khi khóa. P4 tính trung vị xe đỗ/xe chạy theo camera, P1 đưa bảng vào `check_report.md`.
- [ ] **Nhánh C** · P2 chạy CUSUM tìm frame bắt đầu, P4 hồi quy độ lệch theo tốc độ, P1 báo recall với tử số và mẫu số đã xác nhận.
- [ ] **Xưởng CVAT, tối đa +10** · P3 tổng hợp ít nhất 3 thẻ theo [hướng dẫn](ngay-27/nang-cao-cvat.md) vào `ket-qua/cvat_features.md`. P2 làm một tính năng trong `ket-qua/tinh-nang/` chạy lại được trên 01–04 bằng ≤ 5 dòng lệnh. P1 và P4 đo trước/sau có mẫu số, nêu giới hạn và chuẩn bị demo ≤ 2 phút.

## Quy tắc áp dụng suốt buổi

- Giữ nháp trong `local/`. Không commit dữ liệu, nhãn gốc, zip, ảnh, ảnh chụp CVAT, mật khẩu, khóa API hay `.env`. Nếu gói có thư mục `coach/`, dừng và báo coach.
- Chỉ dùng AI khi coach cho phép, với mã nguồn hoặc số liệu. Không đưa ảnh vào AI. Ghi cách nhóm kiểm lại gợi ý.
- `labkit` kiểm cấu trúc. Cả nhóm tự đối chiếu số liệu và kết luận theo [rubric](RUBRIC.md).

[README](README.md) · [Mốc kiểm tra](CHECKPOINTS.md) · [Nộp bài](SUBMISSION.md) · [Quy định](RULES.md) · [Phiếu cá nhân](ngay-27/phieu-ca-nhan.md)
