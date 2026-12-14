#!/usr/bin/env python3
"""สร้าง clock-essonice.html จาก clock.html (ค่าเริ่มต้น: การ์ดโปร่ง + Ekkamai 700)
ใช้: python3 build-preset.py   แล้วแก้ DEFAULTS ด้านล่างถ้าอยากได้ค่าอื่น"""
import pathlib

DEFAULTS = "font:'ekamai',weight:'700'"
OUT = "clock-essonice.html"

here = pathlib.Path(__file__).parent
src = (here / "clock.html").read_text()
marker = "<script>\n(function(){"
assert src.count(marker) == 1, "ไม่พบจุดแทรกใน clock.html"
inject = ("<!-- preset: สร้างจาก clock.html ด้วย build-preset.py — ห้ามแก้ไฟล์นี้ตรง ๆ -->\n"
          "<script>window.CLOCK_DEFAULTS={" + DEFAULTS + "};</script>\n")
out = src.replace(marker, inject + marker, 1).replace("<title>Stream Clock</title>", "<title>Stream Clock — EssOnIce</title>")
(here / OUT).write_text(out)
print("wrote", OUT, len(out), "bytes")
