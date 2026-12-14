"""Build the five-page Day 27 audit presentation from reviewed results."""
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua" / "present.pdf"
W, H = 960, 540
BG, NAVY, BLUE, TEXT, SLATE, LINE, WHITE = (0.973,0.984,0.996), (0.071,0.196,0.353), (0.18,0.471,0.651), (0.20,0.27,0.36), (0.31,0.40,0.52), (0.80,0.85,0.90), (1,1,1)
doc = fitz.open()

def txt(p,x,y,s,size=12,color=TEXT,bold=False,width=840,height=40):
    p.insert_textbox(fitz.Rect(x,y,x+width,y+height),s,fontname="ArialBold" if bold else "Arial",fontsize=size,color=color,lineheight=1.15)

def page(n,section,title,sub,source):
    p=doc.new_page(width=W,height=H)
    p.insert_font(fontname="Arial",fontfile=r"C:\Windows\Fonts\arial.ttf")
    p.insert_font(fontname="ArialBold",fontfile=r"C:\Windows\Fonts\arialbd.ttf")
    p.draw_rect(p.rect,color=BG,fill=BG)
    txt(p,54,28,section.upper(),10,BLUE,True,850,18)
    txt(p,54,52,title,25,NAVY,True,850,42)
    txt(p,54,100,sub,12,SLATE,False,850,30)
    p.draw_rect(fitz.Rect(54,139,906,142),color=BLUE,fill=BLUE)
    p.draw_line(fitz.Point(54,507),fitz.Point(906,507),color=LINE,width=.8)
    txt(p,54,514,source,8,SLATE,False,760,16); txt(p,850,512,f"{n:02d} / 05",9,BLUE,True,56,18)
    return p

def panel(p,x,y,w,h,title,lines,size=12):
    p.draw_rect(fitz.Rect(x,y,x+w,y+h),color=LINE,fill=WHITE,width=.8)
    txt(p,x+14,y+12,title,14,BLUE,True,w-28,22)
    yy=y+40
    for line in lines:
        txt(p,x+14,yy,"• "+line,size,TEXT,False,w-28,34); yy+=32

def table(p,x,y,widths,heads,rows,row_h=38,size=10):
    xx=x
    for h,w in zip(heads,widths):
        p.draw_rect(fitz.Rect(xx,y,xx+w,y+row_h),color=NAVY,fill=NAVY,width=.5); txt(p,xx+6,y+10,h,size,WHITE,True,w-12,row_h-6); xx+=w
    for ri,row in enumerate(rows):
        xx=x; yy=y+(ri+1)*row_h
        for val,w in zip(row,widths):
            p.draw_rect(fitz.Rect(xx,yy,xx+w,yy+row_h),color=LINE,fill=WHITE,width=.5); txt(p,xx+6,yy+8,val,size,TEXT,False,w-12,row_h-5); xx+=w

# Slide 1: locked thresholds
p=page(1,"Day 27 · T2","Ngưỡng đã khóa và căn cứ","Tag lock-d27 → 7052378 · phân bố từ sequence 01–04","Nguồn: thresholds.yaml · track_health_01..04.csv")
table(p,54,158,[250,155,447],["Ngưỡng","Giá trị","Căn cứ quan sát"],[
 ["calib_deg · calib_min_frames","0.5° · 3","Giữ tiêu chí lô; lọc nhiễu ngắn 1–2 frame"],
 ["moving_px · moving_speed_ms","5.5 px · 2.0 m/s","Seq02 sạch ≤4.48 px; seq03/cam05 gap 9.7 px"],
 ["size_cv · yaw_jump_deg","0.05 · 90°","Seq01/t3 +25%; seq03/t2 lật 180°"],
 ["v_max_car_ms · no_support_frames","35 m/s · 3","Seq03/t4,t6 ~84 m/s; seq04/t90 0 điểm ×8f"],
],row_h=50,size=9.5)
panel(p,54,382,852,92,"Khóa hold-out",["Ngưỡng cố định tại tag trước khi chạy sequence_05.","8 cờ luyện tập: 7 đúng, 0 sai xác nhận, 1 calibration còn mở."],11)

# Slide 2: verified and open flags
p=page(2,"Day 27 · T3","Cờ đúng và cờ chưa kết luận","Không có cờ sai nào đã xác nhận","Nguồn: flags_01..04.csv · flags_holdout.csv · audit_log.csv")
panel(p,54,162,416,176,"Đã xác nhận đúng",["seq03/cam05 · moving_only f0–9: đỗ 1.93 px, chạy 12.48 px; P2 xác nhận sync.","seq04/track90 · no_support f4–11: 0 điểm LiDAR ×8 frame; P4 xác nhận box ma.","seq05/track3 & track8 · implied_speed 95 / 91 m/s: ảnh f14–15 giữ xe tại chỗ, ID đổi chéo."],10.5)
panel(p,490,162,416,176,"Còn mở",["seq01/cam03 · calib_step f8–19: ảnh f8 không thấy thân xe để đối chiếu.","seq05/cam01 · calib_step 0.75° f12–19: task #96 có 200 cuboid; overlay đã xem, cần đo pixel-level.","Audit log: 12 lượt / 30; 2 cờ hold-out đúng, 1 chưa kết luận."],10.5)
table(p,54,372,[240,190,190,242],["Phạm vi","Cờ","Đúng","Sai / pending"],[["sequence 01–04","8","7","0 / 1"]],row_h=42,size=10)

# Slide 3: signatures
p=page(3,"Day 27 · Chẩn đoán","Calibration hay lệch đồng bộ?","So độ lệch xe đỗ và xe chạy trong cùng camera","Nguồn: check_report.md · audit_log.csv")
panel(p,54,165,416,188,"Chữ ký số liệu: calibration",["sequence_01/cam03 · frame 8–19","Xe đỗ 18.71 px (n=48); xe chạy 20.53 px (n=37).","Chênh chỉ +1.82 px: hai nhóm cùng lệch.","Ảnh nguồn chưa đủ để xác nhận trực quan; giữ Hold."],11)
panel(p,490,165,416,188,"Đã xác nhận: đồng bộ",["sequence_03/cam05 · frame 0–9","Xe đỗ 1.93 px (n=50); xe chạy 12.48 px (n=35).","Chênh +10.55 px: xe chạy lệch rõ hơn.","P2 xác nhận trên CVAT; nguyên nhân SNS/PRC."],11)
panel(p,54,380,852,78,"Quy tắc đọc",["Cả xe đỗ và xe chạy cùng lệch → nghi calibration; chỉ xe chạy lệch theo tốc độ → nghi đồng bộ."],11)

# Slide 4: holdout
p=page(4,"Day 27 · T4","Hold-out sequence 05","Một lần chạy sau lock-d27 · track ID swap đã được nhìn đối chiếu trên ảnh","Nguồn: flags_holdout.csv · audit_log.csv")
table(p,54,166,[190,190,175,180,127],["Cờ","Đối tượng","Giá trị","Review","Kết luận"],[
 ["calib_step","cam01 f12–19","0.75°","overlay f12 đã xem","chưa kết luận"],
 ["implied_speed","track 3 f14–15","95 m/s","ảnh cam01 f14–15","đúng · ID swap"],
 ["implied_speed","track 8 f14–15","91 m/s","ảnh cam01 f14–15","đúng · ID swap"],
],row_h=48,size=9.5)
panel(p,54,356,852,104,"Điều kiện để chốt camera",["Task CVAT #96 có 20 frame, 200 cuboid; overlay đã xem ở f12 và f14–15, cần đo residual pixel cam01 f11–19.","Sau đó xác nhận calibration, kiểm lại track 3/8 trên cam03/cam05 và cập nhật QC."],10.5)

# Slide 5: decisions
p=page(5,"Day 27 · T5","Quyết định bàn giao","QC6 theo sequence × camera; track issues nêu riêng trong decision.md","Nguồn: qc6.csv · decision.md · group_report.md")
table(p,54,164,[170,145,230,317],["Đơn vị","Quyết định","Bằng chứng","Điều kiện"],[
 ["seq03/cam05 + t2/t4/t6","Rework","sync gap 10.55 px; yaw 180°; ID swap","đồng bộ lại; sửa hướng và ID"],
 ["seq04/cam01 · t5/t90","Rework","l=9.50 m; box 0 điểm ×8f","sửa size; xóa box ma"],
 ["seq05/cam01 · t3/t8","Rework","ID swap xác nhận, 95/91 m/s","sửa ID từ f15; kiểm 3 camera"],
 ["seq01/cam03; seq05 cameras","Hold","calibration cam01 cần đo residual; projection hai camera chờ sửa ID","nạp overlay, kiểm rồi mới release"],
],row_h=48,size=9)
panel(p,54,414,852,76,"Tổng hợp QC6",["9 Release · 3 Hold · 3 Rework. Điều kiện mở lại được ghi trong qc6.csv."],11)

OUT.parent.mkdir(parents=True,exist_ok=True)
doc.set_metadata({"title":"Day 27 — Fusion audit","author":"K5-L2B-DTH"})
doc.save(OUT,garbage=4,deflate=True)
print(f"created {OUT} ({len(doc)} pages)")
