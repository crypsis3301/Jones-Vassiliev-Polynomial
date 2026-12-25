"""Run the exact certificates in separate interpreters."""
from pathlib import Path
import sys
import subprocess

base = Path(__file__).resolve().parent
for name in ["../jones-trial-22/b_check.py", "../jones-trial-22/b_review.py",
             "maps_check.py", "maps_review.py", "tower_check.py"]:
    print(name, flush=True)
    subprocess.run([sys.executable, "-IB", name], cwd=base, check=True)
