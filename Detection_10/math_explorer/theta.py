"""Independent finite STU expansion and integer membership checks for Jones jets."""
from functools import lru_cache

from .compatibility import cycles, verify


def theta(d):
    """Return the circle and cyclic orders, encoded by edge names."""
    if d < 3:
        raise ValueError("The marked theta diagram starts in degree 3")
    m = d-2
    # 0,...,m are on the long path. a,b form the short path.
    a,b,c = m+1, m+2, m+3
    y = m+4
    legs = tuple(range(m+5,2*m+5))
    vertices = ((0,a,c),(m,b,c),(a,b,y)) + tuple(
        (j,j+1,legs[j]) for j in range(m))
    return (legs[0],y)+legs[1:], vertices


@lru_cache(None)
def chord_weight(circle):
    """Resolve every double point using the leading Jones skein relation."""
    edges = sorted(set(circle))
    pairs = [tuple(i for i,a in enumerate(circle) if a==e) for e in edges]
    n = len(circle)
    out = 0
    for mask in range(1 << len(edges)):
        succ = list(range(1,n))+[0]
        for j,(a,b) in enumerate(pairs):
            if mask & (1<<j):
                succ[a], succ[b] = succ[b], succ[a]
        loops = len(cycles(succ))
        out += 2**(len(edges)-mask.bit_count()) * (-2)**(loops-1)
    return out


def stu(circle, vertices):
    if not vertices:
        names = {}
        return chord_weight(tuple(names.setdefault(e,len(names)) for e in circle))
    for i,e in enumerate(circle):
        for j,v in enumerate(vertices):
            if e in v:
                k = v.index(e)
                a,b = v[(k+1)%3],v[(k+2)%3]
                rest = vertices[:j]+vertices[j+1:]
                return (stu(circle[:i]+(a,b)+circle[i+1:],rest)
                        - stu(circle[:i]+(b,a)+circle[i+1:],rest))
    raise ValueError("Detached graph component")


def compare(reference, target):
    """Decide the exact ideal condition for an actual reference knot's jet.

    This checks a difference. The caller supplies the jet of the base knot.
    """
    if not isinstance(reference, list) or not isinstance(target, list) or not reference or len(reference)!=len(target):
        raise ValueError("Use nonempty coefficient lists of equal length")
    if any(type(x) is not int for x in (*reference,*target)):
        raise ValueError("Expected integral Taylor coefficients")
    residual = [a-b for a,b in zip(target,reference)]
    for k in range(min(3,len(residual))):
        if residual[k]:
            return {"status":"impossible","degree":k,"required":reference[k]}
    factor = [12,30,34,21,7,1]
    multiplier = []
    for k in range(3,len(residual)):
        quotient, remainder = divmod(residual[k],12)
        if remainder:
            return {"status":"impossible","degree":k,"residue":remainder,
                    "modulus":12}
        multiplier.append(quotient)
        for i,value in enumerate(factor[:len(residual)-k]):
            residual[k+i] -= value*quotient
    return {"status":"attainable","factor_multiplier":multiplier}


def interpolate(a, signed_delta, b, target_delta, order):
    """Maximum possible jet agreement between actual knot-module inputs."""
    if not all(type(x) is int for x in (a, signed_delta, b, target_delta, order)):
        raise ValueError("Expected five integers")
    if order < 0:
        raise ValueError("Order must be nonnegative")
    for degree_two, value in ((a,signed_delta), (b,target_delta)):
        if (value-1+4*degree_two) % 16:
            raise ValueError("The signed Alexander value must equal 1-4a2 modulo 16")
    diff = abs(signed_delta-target_delta)
    if a != b:
        first = 2
    elif not diff:
        first = None
    else:
        first = (diff & -diff).bit_length()-2
    return {"order": order, "attainable": first is None or order < first,
            "first_impossible_order": first,
            "scope": "Match the target knot through this order in the given Alexander module. The realizing knot may vary with order."}


def run():
    out = {str(d):stu(*theta(d)) for d in range(3,10)}
    verify(set(out.values())=={-12}, "theta graph weights")
    return out
