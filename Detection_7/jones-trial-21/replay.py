"""Replay the six finite checks in Trial 21. No external Python packages."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for name in ("growth_check.py", "positive_check.py", "explore_check.py", "check.py", "strategy_check.py", "grouping_check.py"):
    print(name, flush=True)
    subprocess.run([sys.executable, "-IB", root/name], cwd=root, check=True)
