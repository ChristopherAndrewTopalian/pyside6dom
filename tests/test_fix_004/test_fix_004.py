# test_fix_004.py
# Verifies Fix #4: unified _compile_css() for set_theme() and set_style()

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import pyside6dom as pdom
from pyside6dom import *

# ========================================== #
#     AUTOMATED CSS COMPILER UNIT CHECKS
# ========================================== #
c_div = pdom._compile_css("div { background-color: rgb(40, 40, 40); }")
div_is_qframe = ("QFrame" in c_div) and ("QWidget" not in c_div)

c_cls = pdom._compile_css(".button, div.div { color: white; }")
class_safe = (
    '*[class~="button"]' in c_cls
    and 'QFrame[class~="div"]' in c_cls
    and "QPushButton" not in c_cls
)

c_tags = pdom._compile_css("/* ignore div and button here */ h2, h3, h4, h5, h6, a, label { color: cyan; }")
comments_and_tags_ok = (
    "ignore" not in c_tags
    and "QFrame" not in c_tags
    and "QPushButton" not in c_tags
    and c_tags.splitlines()[0].count("QLabel") == 7
)

c_states = pdom._compile_css("button:active { font-color: rgba(255, 255, 255, 0.5); }")
states_and_decimals_ok = (
    "QPushButton:pressed" in c_states
    and "color: rgba(255, 255, 255, 0.5)" in c_states
    and "class~=" not in c_states
)

c_align = pdom._compile_css("div { text-align: center; color: white; }")
align_lines = [line for line in c_align.splitlines() if line.strip()]
align_safe = (
    len(align_lines) >= 2
    and "qproperty-alignment" not in align_lines[0]
    and "qproperty-alignment: 'AlignCenter'" in align_lines[1]
)

all_ok = all([div_is_qframe, class_safe, comments_and_tags_ok, states_and_decimals_ok, align_safe])
verdict = "PASS" if all_ok else "FAIL"

summary = (
    f"[{verdict}] div_is_QFrame={div_is_qframe} | class_names_safe={class_safe} | "
    f"comments_and_new_tags={comments_and_tags_ok} | active_and_decimals={states_and_decimals_ok} | "
    f"no_QFrame_align_warn={align_safe}"
)
cl(summary)

# ========================================== #
#           LIVE VISUAL VERIFICATION
# ========================================== #
init_window("Test Fix #4 - Unified CSS Compiler", 680, 520)

set_theme("""
/* Global theme comment: should be stripped cleanly */
body {
    background-color: rgb(30, 30, 30);
    color: white;
    font-family: Arial;
}
h2 {
    color: rgb(110, 210, 255);
}
h4 {
    color: rgb(180, 180, 220);
}
label {
    color: rgb(255, 215, 110);
    font-size: 14px;
}
a {
    color: rgb(110, 235, 165);
    text-decoration: underline;
    font-size: 14px;
}
button {
    background-color: rgb(55, 55, 55);
    color: white;
    border: 1px solid rgb(120, 120, 120);
    padding: 8px 16px;
    font-size: 14px;
}
button:hover {
    background-color: rgb(75, 75, 75);
}
button:active {
    background-color: rgb(0, 140, 180);
}
.button {
    background-color: rgb(45, 75, 110);
    border: 2px solid rgb(120, 180, 255);
    padding: 10px;
}
""")

wrap = ce("div")
wrap.style.padding = "14px"
wrap.style.gap = "10px"
ba(wrap)

status = ce("text")
status.textContent = summary
status.style.fontSize = "13px"
ba(status, wrap)

heading2 = ce("h2")
heading2.textContent = "h2 Tag Mapped (Should Be Light Blue)"
ba(heading2, wrap)

heading4 = ce("h4")
heading4.textContent = "h4 Tag Mapped (Should Be Soft Lavender)"
ba(heading4, wrap)

lbl = ce("label")
lbl.textContent = "label Tag Mapped (Should Be Warm Gold)"
ba(lbl, wrap)

link = ce("a")
link.textContent = "a Tag Mapped (Green Link - Click Opens Example.com)"
link.href = "https://example.com"
ba(link, wrap)

# Div using className='button' to prove .button stays a class and never turns into .QPushButton
cls_div = ce("div")
cls_div.className = "button"
cls_div.textContent = "div with className='button' (Blue Box via .button CSS rule)"
ba(cls_div, wrap)

# Centered div to verify zero Qt alignment warnings on QFrame
centered_div = ce("div")
centered_div.textContent = "Centered Div Text (Zero QFrame alignment warnings in console)"
centered_div.style.textAlign = "center"
centered_div.style.padding = "10px"
centered_div.style.backgroundColor = "rgb(48, 48, 48)"
centered_div.style.border = "1px solid rgb(110, 110, 110)"
ba(centered_div, wrap)

press_btn = ce("button")
press_btn.textContent = "Press & Hold Me (:active -> :pressed turns teal)"
ba(press_btn, wrap)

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

