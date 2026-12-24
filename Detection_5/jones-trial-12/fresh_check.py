"""Check first-passage decoding with no strip delimiters, including mixed orientations."""
from itertools import product
from math import comb

def options(s):
    for k in range(4):
        legal = []
        for w in product((-1, 1), repeat=2*k+1):
            if sum(w) == s and all(sum(w[:j]) != s for j in range(1,len(w))):
                legal.append(w)
        assert len(legal) == comb(2*k,k)//(k+1)
        yield from legal

walks = {s:list(options(s)) for s in (1,-1)}
checked = 0
for source in ((0,1,2,0,1,2),(0,1,2,1,0,2)):
    for signs in product((-1,1), repeat=3):
        for orientation in product((-1,1), repeat=3):
            seen = set()
            for choices in product(*(walks[s] for s in signs)):
                stream = ()
                visited = set()
                for i in source:
                    direction = orientation[i] if i in visited else 1
                    stream += choices[i][::direction]
                    visited.add(i)
                assert stream not in seen
                seen.add(stream)
                decoded = {}
                position = 0
                for i in source:
                    if i in decoded:
                        position += len(decoded[i])
                    else:
                        start = position
                        total = 0
                        while total != signs[i]:
                            total += stream[position]
                            position += 1
                        decoded[i] = stream[start:position]
                assert position == len(stream)
                assert choices == tuple(decoded[i] for i in range(3))
                checked += 1
print(f"{checked} successful round trips")
