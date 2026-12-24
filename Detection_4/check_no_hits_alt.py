"""Alternative certificate using checkerboard derivatives and unmarked closures."""
import ast
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
folder = Path(__file__).resolve().parent
data = run_path(str(folder / 'check_no_hits.py'))
roots = run_path(str(folder / 'check_roots.py'))
v, s = data['v'], data['s']
n, m = len(s), len(v)


def face_map(v, s, opened=False):
    # A dart is a signed one-based edge number in traversal direction.
    # Before visit r (zero-based), edge r ends, edge r+1 starts on the circle.
    # For an interval use edges 1 through len(v)+1 instead.
    last = len(v)+int(opened)
    turn = {1:1, -last:-last} if opened else {}
    for i in set(map(abs, v)):
        a, b = v.index(i)+int(opened), v.index(-i)+int(opened)
        around = [a+1, b+1, -(a or last), -(b or last)]
        for k, z in enumerate(around):
            turn[z] = around[(k+s[i-1])%4]
    assert len(turn) == 2*last
    lookup, rows = {}, []
    for start in turn:
        if start in lookup:
            continue
        row = []
        h = start
        while h not in lookup:
            row.append(h)
            lookup[h] = len(rows)
            h = turn[-h]
        assert h == start
        rows.append(row)
    assert len(rows) == len(v)//2 + 2-int(opened)
    return lookup, rows


lookup, rows = face_map(v, s)
faces = [[(h-1,h%m) if h>0 else ((-h)%m,-h-1) for h in row] for row in rows]
d = roots['faces_and_forms'](v, s, faces)
delta = {}
for (i,j), value in d.items():
    M = sum(t for k,t in enumerate(s,1) if (i<v.index(k)<=j)!=(i<v.index(-k)<=j))
    delta[i,j] = int(value)-M
    assert value == int(value) and (value-M)%8 == 0
assert len(d) == 463 and [p for p,x in delta.items() if not x] == [(11,129)]
assert d[11,129] == 0
print('Defects',len(d), min(delta.values()),max(delta.values()),sum(abs(x)==8 for x in delta.values()))


def edge_set(k):
    a, b = v.index(k), v.index(-k)
    return {a,(a-1)%m,b,(b-1)%m}


def sequence(start):
    left = {k:edge_set(k) for k in range(1,n+1)}
    order, width, frontier = [], 0, set()
    while left:
        i = min(left, key=lambda k:len(left[k]^frontier)) if order else start
        order.append(i)
        frontier ^= left.pop(i)
        width = max(width,len(frontier))
    return width, order


width, order = min(sequence(i) for i in range(1,n+1))
# At each visit, dart 2i is the incoming end, dart 2i+1 the outgoing.
original = [(i+1)%(2*m) if i%2 else (i-1)%(2*m) for i in range(2*m)]
rerouted = original[:]
assert lookup[12] == lookup[130]
for a,b in ((23,260),(24,259)):
    rerouted[a], rerouted[b] = b,a


def join(pairing,k,other):
    p = list(pairing)
    a,b = 2*v.index(k), 2*v.index(-k)
    loops = 0
    for i,j in ((a,b+1-other),(a+1,b+other)):
        x,z = p[i],p[j]
        if x==j:
            loops += 1
        else:
            p[x],p[z] = z,x
        p[i] = p[j] = -1
    return tuple(p),loops


base = 1 << (2*n+6)
def exact(start, forced=()):
    states = {tuple(start):1}
    for k in order:
        nxt = {}
        for p,val in states.items():
            for w in ((0,) if k in forced else (0,1)):
                q,loops = join(p,k,w)
                weight = base**2 if k in forced else -base**(2+s[k-1]*(1+w))
                coef = weight*base**(2-loops)*(-1-base**2)**loops
                nxt[q] = nxt.get(q,0)+coef*val
        states = nxt
    return states[(-1,)*(2*m)]


p, count = original, 0
for k in order:
    p,r = join(p,k,0)
    count += r
assert count == 24 and (1+n-count)//2 == 24
scale = base**(4*n)
assert exact(original) == -(scale//base)*(1+base**2)
# Alternative closure is 1 + (t+1+t^-1)R with one delta per closed loop.
value, rem = divmod((exact(rerouted)-scale)*base**2,1+base**2+base**4)
assert rem == 0
R = {}
power = -4*n
while value:
    digit = (value+base//2)%base-base//2
    if digit:
        assert power%2 == 0
        R[power//2] = digit
    value = (value-digit)//base
    power += 1
assert len(R)>1 and sum(R.values())==1 and sum(k*x for k,x in R.items())==0
print('Residual',len(R),min(R),max(R),R)

def interlacers(k):
    a,b = sorted([v.index(k),v.index(-k)])
    seg = v[a+1:b]
    return {abs(x) for x in seg if -x not in seg}

assert interlacers(3) != interlacers(59)
P, Q, U = (exact(original, K) for K in ((3,), (59,), (3,59)))
assert P == Q and base*U == -(base**2+1)*P
print('Transfer verified',s[2],s[58],interlacers(3)^interlacers(59))


def bridge(v,s,i,m,path):
    u = v[i:]+v[:i]
    sign = 1 if u[0]>0 else -1
    assert all(z*sign>0 for z in u[:m])
    keep = sorted(set(map(abs,v))-set(map(abs,u[:m])))
    j = [x for x in u if abs(x) in keep]
    lookup,_ = face_map(j,s,True)
    current = lookup[len(j)+1]
    seen = {current}
    inserts = {}
    S = [s[k-1] for k in keep]
    new = []
    for e,d in path:
        assert lookup[d*(e+1)] == current
        current = lookup[-d*(e+1)]
        assert current not in seen
        seen.add(current)
        S.append(-sign*d)
        new.append(sign*len(S))
        inserts[e] = [-new[-1]]
    assert current == lookup[1]
    result = []
    for h,x in enumerate(j):
        result.extend(inserts.get(h,[]))
        result.append((1 if x>0 else -1)*(1+keep.index(abs(x))))
    result.extend(inserts.get(len(j),[]))
    result.extend(new)
    face_map(result,S)
    return result,S


doc = ast.parse((folder / 'check_no_hits.py').read_text())
routes = [ast.literal_eval(node.value.args[2]) for node in doc.body
          if isinstance(node,ast.Assign) and isinstance(node.value,ast.Call)
          and isinstance(node.value.func,ast.Name) and node.value.func.id=='replay']
assert list(map(len,routes)) == [5,16]
start = ast.literal_eval(next(node.value for node in doc.body
                           if isinstance(node,ast.Assign) and ast.unparse(node.targets[0])=='w'))
a,b = data['capped_braid'](start)
a = next(u for f,u in data['moves'](a,b) if f==[5,6,4])
u = a[a.index(18):]+a[:a.index(18)]
j = [x for x in u if abs(x) not in {18,3,6}]
assert u[:3] == [18,3,6] and j[j.index(-15)+1] == -16
bridge(a,b,a.index(18),3,[(j.index(-15)+1,1)])
a,b = data['shrink'](*data['capped_braid'](data['w']))
for faces_to_move,seq in zip(([[7,8,9],[36,34,35],[5,6,4],[3,33,1]],
                               next(ast.literal_eval(t.iter) for t in doc.body
                                    if isinstance(t,ast.For) and ast.unparse(t.target)=='fl')),routes):
    for f in faces_to_move:
        a = next(u for g,u in data['moves'](a,b) if g==f)
        if len(b)<58:
            a,b = data['shrink'](a,b)
    for i,m0,path in seq:
        a,b = bridge(a,b,i,m0,path)
assert (a,b)==(v,s)
print('All 22 bridge paths verified')
