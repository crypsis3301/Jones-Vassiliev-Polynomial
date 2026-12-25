"""Run the two braid checks and the cover examples in separate interpreters."""
import subprocess
import sys
from pathlib import Path

for name in ["b_check.py", "b_review.py", "cover_check.py"]:
    print(name, flush=True)
    subprocess.run([sys.executable, "-IB", name], cwd=Path(__file__).parent, check=True)
