#!/usr/bin/env python3
"""Rebuild every profile card with fresh numbers. Run from the profile repo root:
    python3 tools/build_all.py
Fetches real numbers first, then runs every generator in order."""
import os, subprocess, sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = ["fetch_numbers.py", "build.py", "build2.py", "build3.py", "build4.py", "build5.py", "build6.py", "build7.py", "build8.py", "build9.py", "build10.py", "activity.py"]

for name in SCRIPTS:
    print(f"== {name}")
    subprocess.run([sys.executable, os.path.join(TOOLS, name)], check=True)
print("all cards rebuilt")
