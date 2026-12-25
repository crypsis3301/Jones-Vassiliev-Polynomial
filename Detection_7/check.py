"""Replay the finite calculations and optionally compare seven rebuilt papers."""
import argparse
import difflib
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPERS = ("jones-arithmetic", "moment", "shadows", "transfer", "cuts", "pairing", "unrolling")
SCRIPTS = (
    ("checks.py",),
    ("verify.py",),
    ("check_star.py", "check_geometry.py"),
    ("check_jets.py", "check_arm.py", "enumerate.py", "check_windows.py"),
    ("analytic.py", "check_cuts.py", "count-review-contour.py",
     "count-review.py", "geometry_check.py", "quantum_check.py"),
    ("check_pairing.py", "algebra_check.py", "geometric_check.py", "adversary.py"),
    ("check_unroll.py", "local_check.py", "strategy_check.py"),
)


def directory(i):
    return ROOT / (f"jones-moment-{i:02d}" if i else "jones-distribution")


def compare(path, actual):
    expected = path.read_text(encoding="utf-8")
    if actual != expected:
        diff = difflib.unified_diff(expected.splitlines(True), actual.splitlines(True),
                                    fromfile=str(path.relative_to(ROOT)), tofile="replay")
        raise ValueError("Transcript differs\n" + "".join(diff)[:2500])


def run_script(folder, name):
    return subprocess.check_output([sys.executable, "-IB", name],
                                   cwd=folder, text=True, encoding="utf-8")


def replay(i):
    if i >= 21:
        folder = ROOT / f"jones-trial-{i}"
        name = "checks.py" if i == 24 else "replay.py"
        compare(folder / "replay.txt", run_script(folder, name))
    else:
        folder = directory(i)
        chunks = []
        for script in SCRIPTS[i]:
            if i >= 3:
                prompt = "$ " if i in (3, 4) else ""
                chunks.append(f"{prompt}python3 -IB {script}\n")
            output = run_script(folder, script)
            if script == "enumerate.py":
                compare(folder / "verification-count.txt", output)
            chunks.append(output)
        compare(folder / "verification.txt", "".join(chunks))
        if i == 2:
            compare(folder / "verification-seifert.txt", run_script(folder, "seifert_check.py"))
    print(f"{folder.name} reproduced.", flush=True)


def pdf_text(path):
    return subprocess.check_output(["pdftotext", "-layout", path, "-"])


def rebuild(i):
    folder, name = directory(i), PAPERS[i]
    with tempfile.TemporaryDirectory(prefix="jones-rebuild-") as tmp:
        cmd = ["pdflatex", "-no-shell-escape", "-halt-on-error",
               "-interaction=nonstopmode", f"-output-directory={tmp}", name + ".tex"]
        for _ in range(3):
            result = subprocess.run(cmd, cwd=folder, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT)
            if result.returncode:
                raise ValueError(result.stdout[-1800:].decode(errors="replace"))
        if pdf_text(Path(tmp) / (name + ".pdf")) != pdf_text(folder / (name + ".pdf")):
            raise ValueError(f"Rebuilt PDF text differs for {name}. Check TeX and Poppler versions.")
    print(f"{name}.pdf rebuilt with matching text.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--papers", action="store_true", help="also rebuild all papers in temporary directories")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(replay, i) for i in (*range(21, 27), *range(7))]
        if args.papers:
            jobs.extend(pool.submit(rebuild, i) for i in range(7))
        errors = [job.exception() for job in jobs if job.exception()]
    if errors:
        raise SystemExit("\n".join(str(error) for error in errors))


if __name__ == "__main__":
    main()
