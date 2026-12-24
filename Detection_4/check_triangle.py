"""After one legal triangle, the first derivative rules out every cut.
Run in the same directory as check_no_hits.py and check_roots.py.
"""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
folder = Path(__file__).resolve().parent
cert = run_path(str(folder / "check_no_hits.py"))
roots = run_path(str(folder / "check_roots.py"))
v, s = cert["v"], cert["s"]
def inspect(word, genus, pair_count, zeros, small):
    rows = cert["interlace"]([abs(i)-1 for i in word])
    assert rows[2] != rows[58]
    assert cert["binary_rank"](rows) == 2*genus
    assert not any(len(f)<3 for f,_ in cert["moves"](word,s))
    forms = roots["faces_and_forms"](word, s, cert["faces"](word,s))
    defects = []
    for (i,j), d in forms.items():
        seg = set(word[i+1:j+1])
        M = sum(s[abs(x)-1] for x in seg if -x not in seg)
        assert d.denominator == 1
        defects.append(int(d)-M)
    assert all(z%8 == 0 for z in defects)
    assert (len(defects),defects.count(0),sum(abs(z)==8 for z in defects)) == (pair_count,zeros,small)
    assert (min(defects),max(defects)) == (-2808,8)
    print("Genus",genus,"pairs",pair_count,"zero defects",zeros,"absolute defect eight",small)
inspect(v,24,463,1,44)
w = next(u for f,u in cert["moves"](v,s) if f == [54,26,25])
assert all(v.index(x)==w.index(x) for x in (3,-3,59,-59))
inspect(w,25,459,0,40)
