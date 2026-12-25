"""Trace both slots of the bipyramid without knot libraries."""
from itertools import product

def trace(n, spoke):
    faces={(p,i):{i,(i+1)%n,p} for p in 'AB' for i in range(n)}
    edges={frozenset((i,j)): j+str(i)
           for i in range(n) for j in ('A','B')} # spokes
    edges.update({frozenset((i,(i+1)%n)): 'R'+str(i) for i in range(n)})
    root=frozenset((0,'A' if spoke else 1))
    incident={edge: {f for f,tri in faces.items() if edge<=tri} for edge in edges}
    assert all(len(fs)==2 for fs in incident.values())
    starts=set(product(root,incident[root]))
    words=[]
    while starts:
        v0,f0=min(starts,key=lambda p:(str(p[0]),p[1]))
        e,v,f=root,v0,f0
        word=[]
        while True:
            # follow the corner of the face, then cross the next edge
            (s,)=faces[f].difference(e)
            e=frozenset((v,s))
            if e==root:
                break
            v=s
            (f,)=incident[e].difference([f])
            word.append(edges[e])
            assert len(word)<=6*n
        assert ((v==v0) is spoke) and ((f!=f0) is spoke)
        starts.remove((v0,f0))
        starts.remove((v,f))
        words.append(word)
    assert len(words)==2
    assert sorted(sum(words,[]))==sorted([name for e,name in edges.items() if e!=root]*2)
    return words

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    for n,spoke in product(range(5,102,2),(False,True)):
        words=trace(n,spoke)
        if n==5:
            print("spoke" if spoke else "rim",*(' '.join(w) for w in words),sep='\n')
    print("All traces checked for odd bipyramids from 5 to 101.")

    edges=[(i,(i+1)%7) for i in range(7)]+[(i,j) for i in range(7) for j in (7,8)]
    boundary=(0,1,7)
    interior=(2,3,4,5,6,8)
    for x,y,a in product(range(2),repeat=3):
        solutions=[]
        for values in product(range(2),repeat=6):
            label=(x,y,*values[:-1],a,values[-1])
            current=[0]*9
            for i,j in edges:
                if i in boundary and j in boundary:
                    continue
                current[i]^=label[i]^label[j]
                current[j]^=label[i]^label[j]
            if all(current[i]==0 for i in interior):
                solutions.append((values,tuple(current[i] for i in boundary)))
        assert solutions==[((a,x,a^x^y,y,a,a^x^y),(x^y,x^y,0))]
    print("All eight binary patch responses checked.")

    assert (401*24)**400*(401*1024)*3 < (400*25)**400
    assert 24**3*(25**36+24**36) > 25**39
    print("Sparse-site and uniform-radius inequalities checked.")
