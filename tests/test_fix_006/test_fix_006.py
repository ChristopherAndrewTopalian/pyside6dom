# test_fix_006.py
# Verifies Fix #6: keydown normalization, stacked listeners, universal div clicks, silent grid

import io
import sys
import contextlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from PySide6.QtCore import QEvent
from PySide6.QtGui import QKeyEvent
import pyside6dom as pdom
from pyside6dom import *

init_window("Test Fix #6 - Events, Keys & Silent Grid", 680, 520)

set_theme("""
body {
    background-color: rgb(30, 30, 30);
    color: white;
    font-family: Arial;
}
""")

wrap = ce("div")
wrap.style.padding = "16px"
wrap.style.gap = "12px"
ba(wrap)

status = ce("text")
status.style.fontSize = "13px"
status.style.color = "rgb(130, 240, 160)"
ba(status, wrap)

live_log = ce("div")
live_log.textContent = "Live Event Log: Click/hover the blue div, or press Arrow keys, Space, Escape, Backspace, WASD."
live_log.style.padding = "10px 12px"
live_log.style.backgroundColor = "rgb(42, 42, 50)"
live_log.style.border = "1px solid rgb(100, 120, 160)"
ba(live_log, wrap)

# ========================================== #
#  1. UNIVERSAL DIV CLICK + HOVER STACKING
# ========================================== #
click_counts = {"a": 0, "b": 0, "hover": 0}

click_box = ce("div")
click_box.textContent = "Click or Hover This Non-Button DIV (2 Stacked Click Listeners)"
click_box.style.padding = "14px"
click_box.style.backgroundColor = "rgb(35, 85, 130)"
click_box.style.border = "2px solid rgb(120, 190, 255)"
click_box.style.textAlign = "center"
ba(click_box, wrap)

def div_click_a():
    click_counts["a"] += 1

def div_click_b():
    click_counts["b"] += 1
    msg = f"Live Event Log: [div click] Listener A={click_counts['a']}, Listener B={click_counts['b']}"
    live_log.textContent = msg
    cl(msg)

click_box.addEventListener("click", div_click_a)
click_box.addEventListener("click", div_click_b)

click_box.addEventListener("mouseenter", lambda: click_counts.update({"hover": click_counts["hover"] + 1}))
click_box.addEventListener("mouseenter", lambda: setattr(click_box.style, "border", "2px solid rgb(130, 255, 170)"))
click_box.addEventListener("mouseleave", lambda: setattr(click_box.style, "border", "2px solid rgb(120, 190, 255)"))

# ========================================== #
#       2. SILENT CSS GRID AUTO-FLOW
# ========================================== #
grid_stdout = io.StringIO()
with contextlib.redirect_stdout(grid_stdout):
    grid_box = ce("div")
    grid_box.style.display = "grid"
    grid_box.style.gridTemplateColumns = "repeat(3, 1fr)"
    grid_box.style.gap = "8px"
    ba(grid_box, wrap)

    for i in range(1, 7):
        cell = ce("div")
        cell.textContent = f"Grid Cell {i}"
        cell.style.padding = "10px"
        cell.style.backgroundColor = "rgb(50, 50, 58)"
        cell.style.border = "1px solid rgb(100, 100, 115)"
        cell.style.textAlign = "center"
        ba(cell, grid_box)

grid_silent_ok = "[Grid Auto-Flow]" not in grid_stdout.getvalue()

# ========================================== #
#    3. KEY NORMALIZATION & WINDOW STACKING
# ========================================== #
expected_keys = {
    Qt.Key.Key_Up: "ArrowUp",
    Qt.Key.Key_Down: "ArrowDown",
    Qt.Key.Key_Left: "ArrowLeft",
    Qt.Key.Key_Right: "ArrowRight",
    Qt.Key.Key_Escape: "Escape",
    Qt.Key.Key_Backspace: "Backspace",
    Qt.Key.Key_Delete: "Delete",
    Qt.Key.Key_Tab: "Tab",
    Qt.Key.Key_Space: " ",
    Qt.Key.Key_Return: "Enter",
}

keys_ok = True
for qt_key, js_name in expected_keys.items():
    fake_evt = QKeyEvent(QEvent.Type.KeyPress, qt_key, Qt.KeyboardModifier.NoModifier)
    built = pdom._build_key_event(fake_evt)
    if built.key != js_name:
        keys_ok = False
        cl(f"[FAIL Key] Expected {repr(js_name)}, got {repr(built.key)}")

win_hits = {"a": None, "b": None, "prevented": False}

def win_key_a(e):
    win_hits["a"] = e.key
    if e.key == "Escape":
        e.preventDefault()
        win_hits["prevented"] = e._default_prevented

def win_key_b(e):
    win_hits["b"] = e.key
    msg = f"Live Event Log: [window keydown] key={repr(e.key)} | Listener A & B both fired!"
    live_log.textContent = msg
    cl(msg)

window.addEventListener("keydown", win_key_a)
window.addEventListener("keydown", win_key_b)

# Fire one synthetic Escape key event into the root window to verify stacking + preventDefault
esc_evt = QKeyEvent(QEvent.Type.KeyPress, Qt.Key.Key_Escape, Qt.KeyboardModifier.NoModifier)
pdom._root_window.keyPressEvent(esc_evt)

window_stack_ok = (win_hits["a"] == "Escape") and (win_hits["b"] == "Escape")
prevent_ok = win_hits["prevented"] is True
div_click_wired_ok = (len(getattr(click_box, "_click_listeners", [])) == 2) and getattr(click_box, "_mouse_router_active", False)

all_ok = all([keys_ok, window_stack_ok, prevent_ok, grid_silent_ok, div_click_wired_ok])
verdict = "PASS" if all_ok else "FAIL"

summary = (
    f"[{verdict}] keys_normalized={keys_ok} | window_stack={window_stack_ok} | "
    f"preventDefault={prevent_ok} | grid_silent={grid_silent_ok} | div_click_wired={div_click_wired_ok}"
)
status.textContent = summary
cl(summary)

pdom._root_window.setFocus()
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

