# test_fix_005.py
# Verifies Fix #5: onchange on select, checkbox, input, slider + 0-arg & clean reassignment

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from pyside6dom import *

init_window("Test Fix #5 - Expanded onchange", 660, 500)

set_theme("""
body {
    background-color: rgb(30, 30, 30);
    color: white;
    font-family: Arial;
}
label {
    color: rgb(180, 210, 255);
    font-size: 14px;
    font-weight: bold;
}
select, input {
    background-color: rgb(45, 45, 45);
    color: white;
    border: 1px solid rgb(110, 110, 110);
    padding: 6px 10px;
    font-size: 14px;
}
option {
    background-color: rgb(45, 45, 45);
    color: white;
}
checkbox {
    color: white;
    font-size: 14px;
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
live_log.textContent = "Live Event Log: Interact with any control below to test onchange manually."
live_log.style.padding = "10px 12px"
live_log.style.backgroundColor = "rgb(42, 42, 50)"
live_log.style.border = "1px solid rgb(100, 120, 160)"
ba(live_log, wrap)

# 1. Select / Dropdown
lbl_select = ce("label")
lbl_select.textContent = "1. Select (fires when option changes):"
ba(lbl_select, wrap)

dropdown = ce("select")
dropdown.options = ["Pandas", "SciPy", "SQLite3", "OpenCV"]
ba(dropdown, wrap)

# 2. Checkbox
lbl_chk = ce("label")
lbl_chk.textContent = "2. Checkbox (fires True/False when toggled):"
ba(lbl_chk, wrap)

chk = ce("checkbox")
chk.textContent = "Enable Scientific Mode"
ba(chk, wrap)

# 3. Input
lbl_in = ce("label")
lbl_in.textContent = "3. Input (fires when you press Enter or click away):"
ba(lbl_in, wrap)

txt_in = ce("input")
txt_in.placeholder = "Type something and press Enter..."
ba(txt_in, wrap)

# 4. Slider
lbl_sld = ce("label")
lbl_sld.textContent = "4. Slider (fires once when you release the mouse):"
ba(lbl_sld, wrap)

sld = ce("slider")
ba(sld, wrap)

# ========================================== #
#     AUTOMATED ONCHANGE VERIFICATION
# ========================================== #
results = {
    "select_val": None,
    "chk_val": None,
    "input_val": None,
    "slider_val": None,
    "zero_arg": False,
    "old_fires": 0,
    "new_fires": 0,
}

# Check A: select
dropdown.onchange = lambda v: results.update({"select_val": v})
dropdown.raw.setCurrentText("SciPy")

# Check B: 0-argument callback support on checkbox
def zero_arg_handler():
    results["zero_arg"] = True

chk.onchange = zero_arg_handler
chk.raw.setChecked(True)

# Check C: reassigning .onchange replaces handler cleanly (no duplicate stacking)
def old_handler(v):
    results["old_fires"] += 1

def new_handler(v):
    results["new_fires"] += 1
    results["chk_val"] = v

chk.onchange = old_handler
chk.onchange = new_handler
chk.raw.setChecked(False)

# Check D: input (editingFinished)
txt_in.onchange = lambda v: results.update({"input_val": v})
txt_in.value = "PySide6DOM"
txt_in.raw.editingFinished.emit()

# Check E: slider (sliderReleased)
sld.onchange = lambda v: results.update({"slider_val": v})
sld.value = 7.5
sld.raw.sliderReleased.emit()

select_ok = results["select_val"] == "SciPy"
checkbox_ok = results["chk_val"] is False
input_ok = results["input_val"] == "PySide6DOM"
slider_ok = results["slider_val"] == 7.5
zero_arg_ok = results["zero_arg"] is True
no_stacking_ok = (results["old_fires"] == 0) and (results["new_fires"] == 1)

all_ok = all([select_ok, checkbox_ok, input_ok, slider_ok, zero_arg_ok, no_stacking_ok])
verdict = "PASS" if all_ok else "FAIL"

summary = (
    f"[{verdict}] select={select_ok} | checkbox={checkbox_ok} | input={input_ok} | "
    f"slider={slider_ok} | zero_arg={zero_arg_ok} | no_duplicate_stack={no_stacking_ok}"
)
status.textContent = summary
cl(summary)

# ========================================== #
#        INTERACTIVE LIVE HANDLERS
# ========================================== #
def log_event(source, val):
    msg = f"Live Event Log: [{source}] onchange -> {repr(val)}"
    live_log.textContent = msg
    cl(msg)

dropdown.onchange = lambda v: log_event("select", v)
chk.onchange = lambda v: log_event("checkbox", v)
txt_in.onchange = lambda v: log_event("input", v)
sld.onchange = lambda v: log_event("slider", v)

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

