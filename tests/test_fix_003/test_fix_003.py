# test_fix_003.py
# Verifies Fix #3: _root_window named 'central_widget' and transparent main scroll layers

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import pyside6dom as pdom
from pyside6dom import *

init_window("Test Fix #3 - Body & Central Widget", 640, 460)

def apply_body_theme(bg_rgb):
    set_theme(f"""
    body {{
        background-color: {bg_rgb};
        color: white;
        font-family: Arial;
    }}
    button {{
        background-color: rgb(55, 55, 55);
        color: white;
        border: 1px solid rgb(120, 120, 120);
        padding: 8px 14px;
        font-size: 14px;
    }}
    button:hover {{
        background-color: rgb(80, 80, 80);
    }}
    """)

apply_body_theme("rgb(30, 30, 30)")

# Automated structural check
root_name_ok = pdom._root_window.objectName() == "central_widget"
styled_bg_ok = pdom._root_window.testAttribute(Qt.WidgetAttribute.WA_StyledBackground)
scroll_name_ok = pdom._main_container.raw.objectName() == "main_scroll_area"
content_name_ok = pdom._main_container.raw.widget().objectName() == "main_scroll_content"
viewport_intact = pdom._main_container.raw.viewport().objectName() == "qt_scrollarea_viewport"

all_ok = all([root_name_ok, styled_bg_ok, scroll_name_ok, content_name_ok, viewport_intact])
verdict = "PASS" if all_ok else "FAIL"

summary = (
    f"[{verdict}] central_widget={root_name_ok} | WA_StyledBackground={styled_bg_ok} | "
    f"main_scroll_area={scroll_name_ok} | main_scroll_content={content_name_ok} | "
    f"qt_scrollarea_viewport_intact={viewport_intact}"
)
cl(summary)

status = ce("text")
status.textContent = summary
status.style.padding = "12px"
status.style.fontSize = "13px"
ba(status)

# Live theme switcher to visually prove body background shines through the whole window
btn_row = ce("div")
btn_row.style.flexDirection = "row"
btn_row.style.gap = "10px"
btn_row.style.padding = "0px 12px 12px 12px"
ba(btn_row)

btn_dark = ce("button")
btn_dark.textContent = "Body: Dark Gray (30,30,30)"
btn_dark.onclick = lambda: apply_body_theme("rgb(30, 30, 30)")
ba(btn_dark, btn_row)

btn_navy = ce("button")
btn_navy.textContent = "Body: Deep Slate (22,36,54)"
btn_navy.onclick = lambda: apply_body_theme("rgb(22, 36, 54)")
ba(btn_navy, btn_row)

btn_forest = ce("button")
btn_forest.textContent = "Body: Deep Forest (22,46,34)"
btn_forest.onclick = lambda: apply_body_theme("rgb(22, 46, 34)")
ba(btn_forest, btn_row)

# Nested scroll_div to confirm user scroll areas keep their own styling
nested_wrap = ce("div")
nested_wrap.style.padding = "12px"
ba(nested_wrap)

nested_scroll = ce("scroll_div")
nested_scroll.style.width = "420px"
nested_scroll.style.height = "160px"
nested_scroll.style.backgroundColor = "rgb(48, 48, 56)"
nested_scroll.style.border = "2px solid rgb(130, 150, 200)"
ba(nested_scroll, nested_wrap)

for i in range(1, 9):
    item = ce("text")
    item.textContent = f"Nested scroll_div row {i} (should keep its own gray box & border)"
    item.style.padding = "6px 10px"
    ba(item, nested_scroll)

run_app()

####

# Dedicated to God the Father
# (c) Copyright 2026 Christopher Andrew Topalian
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# GitHub: https://github.com/ChristopherAndrewTopalian/pyside6dom
#
# PyPI: https://pypi.org/project/pyside6dom/
#
# GitHub: https://github.com/ChristopherAndrewTopalian
#
# GitHub: https://github.com/ChristopherTopalian
#
# Google Sites: https://sites.google.com/view/CollegeOfScripting

