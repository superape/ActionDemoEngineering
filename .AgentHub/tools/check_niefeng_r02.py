"""Retain the R02 command line in its original review notes."""
from pathlib import Path
import runpy
import sys

if __name__ == "__main__":
    entry = Path(__file__).resolve().with_name("check_niefeng_highpoly.py")
    sys.argv.append("R02")
    try:
        runpy.run_path(str(entry), run_name="__main__")
    finally:
        sys.argv.pop()
