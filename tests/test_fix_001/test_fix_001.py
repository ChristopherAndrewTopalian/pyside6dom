# test_fix_001.py
# Verifies Fix #1: missing return in DOMStyle.__setattr__ for left/top/right/bottom

import sys
import os

# Local Testing
# This grabs the folder the script is in, then goes up one or two levels to the root.
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir)) 
sys.path.insert(0, project_root)
# --------------------------

import time
from pyside6dom import *

init_window("Test Fix #1 - Position & Speed", 620, 420)

set_theme("""
body {
    background-color: rgb(30, 30, 30);
    color: white;
    font-family: Arial;
}
button {
    background-color: rgb(55, 55, 55);
    color: white;
    border: 1px solid rgb(120, 120, 120);
    padding: 8px 14px;
    font-size: 14px;
}
button:hover {
    background-color: rgb(80, 80, 80);
}
""")

# Status readout at the top
status = ce("text")
status.textContent = "Click 'Run Fix #1 Check' to test _styles and move speed."
status.style.padding = "12px"
status.style.fontSize = "15px"
ba(status)

# Button bar
controls = ce("div")
controls.style.flexDirection = "row"
controls.style.gap = "10px"
controls.style.padding = "0px 12px"
ba(controls)

run_btn = ce("button")
run_btn.textContent = "Run Fix #1 Check (1,000 Moves)"
ba(run_btn, controls)

nudge_btn = ce("button")
nudge_btn.textContent = "Nudge Box +25px"
ba(nudge_btn, controls)

# Moving box using left/top
box_x = 20
box = ce("div")
box.textContent = "MOVER"
box.style.position = "absolute"
box.style.width = "90px"
box.style.height = "60px"
box.style.left = f"{box_x}px"
box.style.top = "140px"
box.style.backgroundColor = "rgb(0, 140, 180)"
box.style.border = "2px solid white"
box.style.textAlign = "center"
ba(box)

# Pinned badge using right/bottom
badge = ce("div")
badge.textContent = "PINNED (right/bottom)"
badge.style.position = "absolute"
badge.style.right = "20px"
badge.style.bottom = "20px"
badge.style.padding = "8px 12px"
badge.style.backgroundColor = "rgb(45, 95, 45)"
badge.style.border = "1px solid rgb(140, 230, 140)"
ba(badge)

def run_check():
    start = time.perf_counter()
    for i in range(1000):
        box.style.left = f"{20 + (i % 350)}px"
        box.style.top = f"{140 + (i % 80)}px"
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    # Check if any positioning keys leaked into the CSS compiler dict
    leaked_box = [k for k in ('left', 'top', 'right', 'bottom') if k in box.style._styles]
    leaked_badge = [k for k in ('left', 'top', 'right', 'bottom') if k in badge.style._styles]

    passed = (len(leaked_box) == 0) and (len(leaked_badge) == 0)
    verdict = "PASS" if passed else "FAIL"

    msg = f"[{verdict}] 1,000 moves in {elapsed_ms:.1f} ms | Leaked CSS keys: box={leaked_box}, badge={leaked_badge}"
    status.textContent = msg
    cl(msg)
    cl("box.style._styles   ->", box.style._styles)
    cl("badge.style._styles ->", badge.style._styles)

def nudge_box():
    global box_x
    box_x += 25
    if box_x > 460:
        box_x = 20
    box.style.left = f"{box_x}px"

run_btn.onclick = run_check
nudge_btn.onclick = nudge_box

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

