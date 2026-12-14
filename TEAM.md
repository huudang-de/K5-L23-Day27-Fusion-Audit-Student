# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): DTH
- Lớp / Level: L2B
- Nhánh thực hiện: A / B / C
- Repo nhóm: `K5-L2B-DAY27-DTH-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Vũ Hữu Hưng | 2A202603306 | hungdabc1234@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Nguyễn Văn Hùng | 2A202603295 | 83279489+hungnv0903@users.noreply.github.com | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyễn Hữu Đăng | 2A202603300 | 208758193+huudang-de@users.noreply.github.com | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối) |
|   4 | Bạch Đăng Ngọc Tuấn | 2A202603314 | bachtuan2612@gmail.com | P4 | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |

*(Nếu nhóm 5 người, thêm dòng `5` với bí danh `P5`, vai trò `Điều phối (giữ giờ, 5 slide)`.)*

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: **1–6** (tốc độ trung vị theo chuỗi 0,36–0,58 m/s; coi là đứng yên, phần dịch chuyển nhỏ là nhiễu nhãn).
- Xe chạy track: **7–10** (tốc độ trung vị 6,77–13,36 m/s).
- Nhân chứng đang bất đồng: LiDAR có **364–383 điểm/cuboid** ở frame 0; residual giữa hình chiếu cuboid và detection 2D nguồn nằm trong **0,3–3,4 px** qua cam01/cam03/cam05, chưa cho thấy lệch số liệu rõ. Tuy vậy ảnh camera hiển thị nền xanh/xám, không nhận ra thân xe để đối chiếu bằng mắt; ghi nhận **nhân chứng ảnh chưa xác nhận**, không kết luận cuboid đúng/sai chỉ từ ảnh này. Detection 2D trong gói là dữ liệu mô phỏng theo README. Đây là lượt làm quen T1, không tính vào audit log.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
