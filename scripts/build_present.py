"""Build the editable-from-source five-page Day 27 presentation scaffold."""
from pathlib import Path

import fitz


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua" / "present.pdf"
W, H = 960, 540
BG = (0.973, 0.984, 0.996)
NAVY = (0.071, 0.196, 0.353)
BLUE = (0.18, 0.471, 0.651)
SLATE = (0.31, 0.40, 0.52)
TEXT = (0.20, 0.27, 0.36)
LINE = (0.80, 0.85, 0.90)
WHITE = (1, 1, 1)
AMBER = (0.60, 0.36, 0.04)

doc = fitz.open()


def text(page, x, y, value, size=14, color=TEXT, bold=False, width=800, height=30):
    font = "ArialBold" if bold else "Arial"
    rect = fitz.Rect(x, y, x + width, y + height)
    page.insert_textbox(rect, value, fontname=font, fontsize=size, color=color,
                        lineheight=1.2, overlay=True)


def base(section, title, subtitle, number, source):
    page = doc.new_page(width=W, height=H)
    page.insert_font(fontname="Arial", fontfile=r"C:\Windows\Fonts\arial.ttf")
    page.insert_font(fontname="ArialBold", fontfile=r"C:\Windows\Fonts\arialbd.ttf")
    page.draw_rect(page.rect, color=BG, fill=BG, overlay=False)
    text(page, 54, 30, section.upper(), 10, BLUE, True, 850, 18)
    text(page, 54, 53, title, 26, NAVY, True, 850, 44)
    text(page, 54, 101, subtitle, 12, SLATE, False, 850, 34)
    page.draw_rect(fitz.Rect(54, 142, 906, 145), color=BLUE, fill=BLUE)
    page.draw_line(fitz.Point(54, 507), fitz.Point(906, 507), color=LINE, width=0.8)
    text(page, 54, 515, source, 8.5, SLATE, False, 760, 16)
    text(page, 850, 513, f"{number:02d} / 05", 9, BLUE, True, 56, 18)
    return page


def panel(page, x, y, w, h, heading, rows):
    r = fitz.Rect(x, y, x + w, y + h)
    page.draw_rect(r, color=LINE, fill=WHITE, width=0.9)
    text(page, x + 16, y + 13, heading, 14, BLUE, True, w - 32, 23)
    cy = y + 44
    for row in rows:
        text(page, x + 16, cy, row, 11, TEXT, False, w - 32, 31)
        cy += 35


def table(page, x, y, widths, headers, rows, row_h=39, size=10):
    total = sum(widths)
    cx = x
    for head, width in zip(headers, widths):
        r = fitz.Rect(cx, y, cx + width, y + row_h)
        page.draw_rect(r, color=NAVY, fill=NAVY, width=0.6)
        text(page, cx + 8, y + 11, head, size, WHITE, True, width - 14, row_h - 8)
        cx += width
    for idx, row in enumerate(rows):
        cx = x
        yy = y + (idx + 1) * row_h
        for val, width in zip(row, widths):
            r = fitz.Rect(cx, yy, cx + width, yy + row_h)
            page.draw_rect(r, color=LINE, fill=WHITE, width=0.6)
            text(page, cx + 8, yy + 10, val, size, TEXT, False, width - 14, row_h - 7)
            cx += width


# 1 — thresholds and evidence
p = base("Day 27 · Fusion audit · T2", "Ngưỡng nhóm chọn và căn cứ",
         "Ngưỡng trong ket-qua/thresholds.yaml · số liệu sequence 01–04 · chưa có tag lock-d27", 1,
         "Nguồn: thresholds.yaml · track_health_01..04.csv")
table(p, 54, 165, [260, 170, 418], ["Luật / ngưỡng", "Giá trị hiện dùng", "Căn cứ từ dữ liệu"], [
    ["calib_deg", "0.5° (cố định)", "Tiêu chí lô theo đề bài"],
    ["calib_min_frames · moving_px", "3 · 5.5 px", "Seq03/cam05 sync gap 9.7 px; seq02 sạch tối đa 4.48 px"],
    ["moving_speed_ms", "2.0 m/s", "Đỗ ≤0.75; chạy ≥6.77 m/s trong track_health"],
    ["size_cv · yaw_jump_deg", "0.05 · 90°", "Seq01/t3 +25%; seq03/t2 yaw jump 180°"],
    ["v_max_car_ms · no_support_frames", "35 m/s · 3", "Seq03/t4,t6 ~84 m/s; seq04/t90 0 điểm × 8 frame"],
], row_h=43, size=10)
panel(p, 54, 405, 852, 65, "Trạng thái phiên bản", ["8 cờ ứng viên; audit log ghi 6/8 đã xem, cả sáu đúng; còn 2 cờ seq01. Chưa có tag lock-d27/hold-out seq05."])

# 2 — one true and one false flag
p = base("Day 27 · Fusion audit · T3", "Một cờ đúng, một cờ sai",
         "Dẫn từng nhận định về dòng cờ và lượt kiểm tương ứng trong audit log", 2,
         "Nguồn: flags_01..04.csv · audit_log.csv · check_report.md")
panel(p, 54, 163, 416, 155, "Cờ xác nhận đúng", ["Sequence / luật: [ ]", "Camera hoặc track · frame: [ ]", "Giá trị · audit row: [ ]"])
panel(p, 490, 163, 416, 155, "Cờ xác nhận sai", ["Sequence / luật: [ ]", "Camera hoặc track · frame: [ ]", "Giá trị · vì sao báo nhầm: [ ]"])
table(p, 54, 343, [280, 180, 180, 208], ["Luật", "Đã xem", "Đúng", "Precision"], [
    ["[rule 1]", "[ ]", "[ ]", "[đúng / đã xem]"],
    ["[rule 2]", "[ ]", "[ ]", "[đúng / đã xem]"],
], row_h=39, size=10)

# 3 — calibration versus synchronization
p = base("Day 27 · Fusion audit · Chẩn đoán", "Calibration hay lệch đồng bộ?",
         "So xe đỗ và xe chạy trên cùng camera, cùng frame; ghi độ lệch theo pixel", 3,
         "Nguồn: check_report.md · audit_log.csv · dòng cờ liên quan")
panel(p, 54, 164, 416, 190, "Chữ ký calibration · seq01/cam03 f8–19", ["Xe đỗ: median 18.71 px (n=48)", "Xe chạy: median 20.53 px (n=37)", "Chênh +1.82 px; hai nhóm cùng lệch tương tự"])
panel(p, 490, 164, 416, 190, "Chữ ký đồng bộ · seq03/cam05 f0–9", ["Xe đỗ: median 1.93 px (n=50)", "Xe chạy: median 12.48 px (n=35)", "Chênh +10.55 px; track 8: 10.60 m/s, 20.08 px"])
panel(p, 54, 378, 852, 94, "Trạng thái kiểm chứng", ["Phân loại theo số liệu: seq01/cam03 calibration · seq03/cam05 sync. Đối chiếu ảnh CVAT và audit log còn chờ."])

# 4 — holdout
p = base("Day 27 · Fusion audit · T4", "Hold-out sequence 05",
         "Dùng ngưỡng đã khóa; xác nhận lần chạy duy nhất và tách cờ khỏi cờ đã kiểm", 4,
         "Nguồn: flags_holdout.csv · audit_log.csv")
panel(p, 54, 163, 416, 150, "Tóm tắt", ["Tổng cờ: [ ]", "Đã kiểm / đúng / sai: [ ] / [ ] / [ ]", "Chưa kiểm: [ ]"])
panel(p, 490, 163, 416, 150, "Giới hạn bằng chứng", ["Luật không có cờ: [ ]", "Tag ngưỡng: [lock-d27]", "Điều cần kiểm thêm: [ ]"])
table(p, 54, 337, [300, 140, 140, 140, 164], ["Luật", "Số cờ", "Đã xem", "Đúng", "Sai"], [
    ["calib_step / moving_only", "[ ]", "[ ]", "[ ]", "[ ]"],
    ["size / speed / support", "[ ]", "[ ]", "[ ]", "[ ]"],
], row_h=39, size=9.5)

# 5 — decisions
p = base("Day 27 · Fusion audit · T5", "Quyết định bàn giao và điều kiện mở lại",
         "Chọn đơn vị nhỏ nhất có bằng chứng; phần chưa kiểm giữ ở trạng thái Hold", 5,
         "Nguồn: qc6.csv · decision.md · group_report.md")
table(p, 54, 166, [206, 145, 245, 288], ["Đơn vị / frame", "Quyết định", "Số liệu · nguyên nhân", "Điều kiện"], [
    ["[seq · cam/track · frame]", "Release / Hold / Rework", "[số liệu · LBL/MDL/SNS/PRC]", "[điều kiện kiểm lại]"],
    ["[seq · cam/track · frame]", "Release / Hold / Rework", "[số liệu · LBL/MDL/SNS/PRC]", "[điều kiện kiểm lại]"],
    ["[seq · cam/track · frame]", "Release / Hold / Rework", "[số liệu · LBL/MDL/SNS/PRC]", "[điều kiện kiểm lại]"],
], row_h=59, size=9)
panel(p, 54, 414, 852, 62, "Khi chưa kiểm xong", ["Verdict = Hold · sync_signature = chua_kiem · nêu rõ dữ liệu và điều kiện cần xác minh"])

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.set_metadata({"title": "Day 27 — Khung 5 slide Fusion Audit", "author": "K5-L2B-DTH"})
doc.save(OUT, garbage=4, deflate=True)
print(f"created {OUT} ({len(doc)} pages)")
