"""Replay all six trials. Optionally recompile the papers and compare their text."""
import argparse
import difflib
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
PAPERS = ("jones-visibility", "jones-intervals", "jones-covers",
          "jones-descent", "jones-icosahedral")


def replay(number):
    folder = ROOT / f"jones-trial-{number}"
    script = "check_gap.py" if number == 15 else "check.py"
    print(f"Running Trial {number}", flush=True)
    result = subprocess.run([sys.executable, "-IB", folder / script],
                            cwd=ROOT, text=True, stdout=subprocess.PIPE)
    if result.returncode:
        sys.stdout.write(result.stdout)
        result.check_returncode()
    saved = (folder / "replay.txt").read_text(encoding="utf-8")
    if result.stdout != saved:
        diff = difflib.unified_diff(saved.splitlines(), result.stdout.splitlines(),
                                    fromfile="replay.txt", tofile="current output")
        raise SystemExit("\n".join(diff))
    print("  Saved transcript reproduced.", flush=True)


def pdf_text(path):
    return subprocess.check_output(["pdftotext", "-layout", path, "-"])


def build(name):
    with tempfile.TemporaryDirectory(prefix="jones-build-") as tmp:
        cmd = ["pdflatex", "-no-shell-escape", "-halt-on-error",
               "-interaction=nonstopmode", f"-output-directory={tmp}", name + ".tex"]
        for _ in range(3):
            result = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT)
            if result.returncode:
                sys.stdout.buffer.write(result.stdout)
                result.check_returncode()
        built = pdf_text(Path(tmp) / (name + ".pdf"))
        if built != pdf_text(ROOT / (name + ".pdf")):
            raise SystemExit(f"Extracted text differs for {name}. Check the TeX and Poppler versions.")
        print(f"{name} rebuilt with matching text.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="also rebuild and compare the papers")
    options = parser.parse_args()
    for trial in range(15, 21):
        replay(trial)
    if options.build:
        for paper in PAPERS:
            build(paper)
    print("All requested checks passed.")
