"""Trial 25, third synthesis. Six-plat colors and integral bracket checks."""
import itertools
def act(word,x):
 x=x[:];s=[2,3]*3
 for i in word:
  a=abs(i)-1
  if i>0:x[a+1]=(s[a]*x[a+1]+(1-s[a])*x[a])%5
  else:x[a]=(s[a+1]**3*x[a]+(1-s[a+1]**3)*x[a+1])%5
  x[a],x[a+1]=x[a+1],x[a];s[a],s[a+1]=s[a+1],s[a]
 return x
def inv(w):return [-i for i in w[::-1]]
def ker(w):
 return [(u,v) for u,v in itertools.product(range(5),repeat=2) if (lambda x: x[1]==x[2] and x[3]==x[4] and x[5]==x[0])(act(w,[u,u,v,v,0,0]))]
def close(w, A,M):
 T=(1,0,3,2,5,4)
 B=(5,2,1,4,3,0)
 D=(-A*A-pow(A,-2,M))%M
 x={T:1}
 s=[1,-1]*3
 wr=0
 for k in w:
  i=abs(k)-1;j=i+1
  wr+=(1 if k>0 else -1)*s[i]*s[j]
  s[i],s[j]=s[j],s[i]
  a,b=A,pow(A,-1,M)
  if k<0:a,b=b,a
  y={}
  for p,c in x.items():
   y[p]=(y.get(p,0)+c*a)%M
   r,t=p[i],p[j]
   if r==j:y[p]=(y[p]+c*b*D)%M
   else:
    q=list(p);q[i],q[j]=j,i;q[r],q[t]=t,r;q=tuple(q)
    y[q]=(y.get(q,0)+c*b)%M
  x=y
 return sum(f*pow(D,{0:0,1:1,3:2}[sum(p[i]==B[i] for i in (1,3,5))],M)for p,f in x.items())*pow(-A**3,-wr,M)%M

X=[-2]+[1]*10+[2]
Y=[-3,-2,-1,-1,2,3]
G=X+Y+inv(X)+inv(Y)
W=G+[3,4]*6+inv(G)
assert len(W)==84
assert len(ker(W))==5
base=2**1024
assert close(W,base+1,base**5)==1
assert close(W,2,101)==17
print("Color kernel",ker(W),"Jones Taylor through order 4 OK, V(1/16) = 17 mod 101")
