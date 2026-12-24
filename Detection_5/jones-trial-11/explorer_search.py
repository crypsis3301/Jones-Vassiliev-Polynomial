from itertools import combinations, product
def det(M):
 return 1 if not M else sum((-1)**i*x*det([row[:i]+row[i+1:] for row in M[1:]]) for i,x in enumerate(M[0]))
def planar6(E):
 def ed(i,j):
  return (min(i,j),max(i,j)) in E
 for S in combinations(range(6),3):
  if all(ed(i,j) for i in S for j in range(6) if j not in S): return False
 for i,j in combinations(range(6),2):
  S=set(range(6))-{i,j}
  if all(ed(p,q) for p,q in combinations(S,2)):
   if all(ed(i,q) for q in S) or all(ed(j,q) for q in S): return False
   if ed(i,j) and all(ed(i,q) or ed(j,q) for q in S):return False
 return True
def search():
 M=[[1,2,8,2],[2,5,18,4],[8,18,65,14],[2,4,14,3]]
 best=999999
 for sign in product([1,-1],repeat=4):
  H=[[(M[i][j]+int(i==j)*sign[i])//2 for j in range(4)] for i in range(4)]
  d=det(H)
  A=[[(-1)**(i+j)*det([r[:j]+r[j+1:] for r in H[:i]+H[i+1:]]) for j in range(4)] for i in range(4)]
  for eps in (-1,1):
   opts=[[x for x in range(-12,13) if (A[i][i]+eps*x*x)%d==0] for i in range(4)]
   for b in product(*opts):
    if b[0]<0:continue
    if any((A[i][j]+eps*b[i]*b[j])%d for i,j in combinations(range(4),2)):continue
    L=[[(A[i][j]+eps*b[i]*b[j])//d for j in range(4)]+[b[i]] for i in range(4)]+[list(b)+[d*eps]]
    E={(i,j) for i,j in combinations(range(5),2) if L[i][j]}|{(i,5) for i in range(4)}
    if len(E)>12: continue
    for t in product([1,-1],repeat=4):
     u=t+(1,)
     g=[sum(u[i]*u[j]*x for j,x in enumerate(r)) for i,r in enumerate(L)]
     F=E|({(4,5)} if g[4] else set())
     score=sum(abs(L[i][j]) for i,j in combinations(range(5),2))+sum(1+abs(g[i]-sign[i]) for i in range(4))+abs(g[4])
     if score>=best or len(F)>12 or not planar6(F): continue
     best=score
     print(score,sign,[[x*u[i]*u[j] for j,x in enumerate(r)] for i,r in enumerate(L)],g,flush=True)
if __name__=='__main__': search()
