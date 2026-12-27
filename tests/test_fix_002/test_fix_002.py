# test_fix_002.py
# Verifies Fix #2: elem.remove() cleans up registries and never crashes on window resize

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import pyside6dom as pdom
from pyside6dom import *

init_window("Test Fix #2 - Safe Remove & Resize", 640, 440)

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

status = ce("text")
status.textContent = "Step 1: Click both remove buttons. Step 2: Drag/resize the window corner."
status.style.padding = "12px"
status.style.fontSize = "14px"
ba(status)

controls = ce("div")
controls.style.flexDirection = "row"
controls.style.gap = "10px"
controls.style.padding = "0px 12px 12px 12px"
ba(controls)

btn_remove_badge = ce("button")
btn_remove_badge.textContent = "1. Remove Pinned Badge (Twice)"
ba(btn_remove_badge, controls)

btn_remove_parent = ce("button")
btn_remove_parent.textContent = "2. Remove Parent w/ Responsive Child"
ba(btn_remove_parent, controls)

# Test Subject A: Responsive absolute element with an ID
temp_badge = ce("div")
temp_badge.id = "temp_badge"
temp_badge.textContent = "TEMP BADGE (right/bottom)"
temp_badge.style.position = "absolute"
temp_badge.style.right = "20px"
temp_badge.style.bottom = "20px"
temp_badge.style.padding = "10px 14px"
temp_badge.style.backgroundColor = "rgb(150, 50, 50)"
temp_badge.style.border = "1px solid white"
ba(temp_badge)

# Test Subject B: Parent div holding a percentage-sized child
parent_box = ce("div")
parent_box.id = "parent_box"
parent_box.style.padding = "12px"
parent_box.style.backgroundColor = "rgb(45, 45, 65)"
parent_box.style.border = "1px solid rgb(120, 140, 200)"
ba(parent_box)

child_bar = ce("div")
child_bar.id = "child_bar"
child_bar.textContent = "Responsive Child (80% width) inside Parent Box"
child_bar.style.width = "80%"
child_bar.style.padding = "10px"
child_bar.style.backgroundColor = "rgb(0, 120, 150)"
ba(child_bar, parent_box)

def test_remove_badge():
    # Call remove() twice to verify double-remove safety
    temp_badge.remove()
    temp_badge.remove()

    # Force a layout update right away
    pdom._trigger_layout_update()

    id_cleared = ge("temp_badge") is None
    resp_cleared = temp_badge not in pdom._responsive_registry
    passed = id_cleared and resp_cleared

    verdict = "PASS" if passed else "FAIL"
    msg = f"[{verdict} Badge] ge('temp_badge') is None: {id_cleared} | removed from responsive registry: {resp_cleared}"
    status.textContent = msg
    cl(msg)

def test_remove_parent():
    # Remove the parent only; Qt deletes child_bar's C++ widget underneath
    parent_box.remove()

    # Wait 50ms for Qt's deleteLater() to finish, then trigger a layout update
    def verify_after_delete():
        try:
            pdom._trigger_layout_update()
            child_pruned = child_bar not in pdom._responsive_registry
            parent_cleared = ge("parent_box") is None
            passed = child_pruned and parent_cleared
            verdict = "PASS" if passed else "FAIL"
            msg = f"[{verdict} Parent] parent cleared: {parent_cleared} | deleted child pruned: {child_pruned} | Now resize window!"
        except Exception as exc:
            msg = f"[FAIL Parent] Exception on layout update: {exc}"
        status.textContent = msg
        cl(msg)

    QTimer.singleShot(50, verify_after_delete)

btn_remove_badge.onclick = test_remove_badge
btn_remove_parent.onclick = test_remove_parent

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

