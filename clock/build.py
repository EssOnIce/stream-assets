#!/usr/bin/env python3
"""สร้างไฟล์ที่ขึ้นกับ clock.html ให้อัตโนมัติ
   รัน: python3 build.py
   1) clock-essonice.html  = preset (การ์ดโปร่ง + Ekkamai 700) สำหรับใช้กับ Local file
   2) settings.html        = แผงตั้งค่า + ฝังโค้ดนาฬิกาไว้ในตัว ใช้ปุ่มดาวน์โหลดสร้างไฟล์เองได้
"""
import base64, pathlib

HERE = pathlib.Path(__file__).parent
DEFAULTS = "font:'ekamai',weight:'700'"   # preset ของ EssOnIce

src = (HERE / "clock.html").read_text(encoding="utf-8")

# 1) preset
marker = "<script>\n(function(){"
assert src.count(marker) == 1, "ไม่พบจุดแทรกใน clock.html"
inject = ("<!-- preset: สร้างจาก clock.html ด้วย build.py — ห้ามแก้ไฟล์นี้ตรง ๆ -->\n"
          "<script>window.CLOCK_DEFAULTS={" + DEFAULTS + "};</script>\n")
preset = src.replace(marker, inject + marker, 1).replace(
    "<title>Stream Clock</title>", "<title>Stream Clock — EssOnIce</title>")
(HERE / "clock-essonice.html").write_text(preset, encoding="utf-8")
print("wrote clock-essonice.html", len(preset))

# 2) settings.html (ฝัง clock.html เป็น base64)
tpl = (HERE / "settings.template.html").read_text(encoding="utf-8")
assert "__CLOCK_B64__" in tpl, "template ไม่มี placeholder"
b64 = base64.b64encode(src.encode("utf-8")).decode("ascii")
(HERE / "settings.html").write_text(tpl.replace("__CLOCK_B64__", b64), encoding="utf-8")
print("wrote settings.html", len(tpl) + len(b64))
