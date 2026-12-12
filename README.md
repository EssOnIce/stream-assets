# EssOnIce — Stream Assets

ของตกแต่งจอสตรีม (HTML overlay สำหรับ OBS) ใช้ฟรี ปรับได้

## Clock — นาฬิกามุมจอ
- **ใช้เลย (ตั้งค่าแล้ว)**: `clock/clock-essonice.html` — การ์ดโปร่ง + Ekkamai New 700
- วิดเจ็ตเต็มรูปแบบ (ปรับได้ทุกอย่างผ่าน URL): `clock/clock.html`
- แผงกดเลือกค่า: `clock/settings.html`
- คู่มือติดตั้ง/ย้ายเครื่อง/ตารางค่า: [`clock/README.md`](clock/README.md)

### วิธีใช้เร็ว ๆ ใน OBS
1. Sources → `+` → **Browser**
2. **URL**: `https://essonice.github.io/stream-assets/clock/clock-essonice.html`
   (ตัวเต็มใส่ param ได้: `.../clock.html?font=ekamai&weight=700`)
3. Width **320** / Height **110** → ลากไปมุมจอ
4. ตั้ง **Shutdown source when not visible = OFF**

## ลิงก์ใช้งานตรง
- นาฬิกา (ตั้งค่าแล้ว): https://essonice.github.io/stream-assets/clock/clock-essonice.html
- นาฬิกา (ตัวเต็ม): https://essonice.github.io/stream-assets/clock/clock.html
- แผงตั้งค่า: https://essonice.github.io/stream-assets/clock/settings.html

## เวอร์ชัน / ดาวน์โหลด
- ดาวน์โหลดทั้งชุด (zip): ดูที่ [Releases](../../releases)
- โคลน: `git clone https://github.com/EssOnIce/stream-assets.git`

## ฟอนต์
Ekkamai New — Worachet (f0nt.com) ไลเซนส์ใช้ฟรีรวมเชิงพาณิชย์ · ฝัง base64 ไว้ในไฟล์แล้ว
