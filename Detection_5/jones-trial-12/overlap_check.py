"""Trial 12. Check the auxiliary unknot and sample the span recurrence."""
from ast import literal_eval
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

base = Path(__file__).resolve().parents[1] / 'jones-trial-11'
lib = run_path(str(base / 'control.py'))
lib['certify_unknot']()
v, s = lib['VISITS'], lib['SIGNS']
target, signs, log = literal_eval((base / 'control_candidate32.txt').read_text())
for step in log:
    if isinstance(step, list):
        v = next(w for f, w in lib['moves'](v, s) if f == step)
    else:
        v, s = lib['replay'](v, s, [step])
assert (v, s) == (target, signs)
assert len(s) == 32 and not list(lib['moves'](v, s))
faces = lib['faces'](v, s)
assert min(map(len, faces)) >= 2
assert any(len(f) >= 4 and len(g) >= 4 and e[::-1] in g
           for f in faces for e in f for g in faces)
print("Auxiliary unknot has no immediate I, II or III move and has a suitable edge.")


def combine(*args):
    z = {}
    for poly, power, coeff in args:
        for i, a in poly.items():
            z[i+power] = z.get(i+power, 0) + coeff*a
    return {i: a for i, a in z.items() if a}


def right_twist(a, b):
    return combine((a, 1, 1)), combine((a, -1, 1), (b, -3, -1))


def inverse_top_twist(a, b):
    return combine((b, 1, 1), (a, 3, -1)), combine((b, -1, 1))


a, b = {0: 1}, {}
for r in range(1, 41):
    for action in [right_twist]*2 + [inverse_top_twist]*2:
        a, b = action(a, b)
    assert (min(a), max(a), min(b), max(b)) == (4-8*r, 8*r, 2-8*r, 8*r-10)
    closure = combine((a, 0, 1), (b, 2, -1), (b, -2, -1))
    assert (min(closure), max(closure)) == (-8*r, 8*r)
print("Q-closure span agrees for all block pairs from 1 through 40.")
