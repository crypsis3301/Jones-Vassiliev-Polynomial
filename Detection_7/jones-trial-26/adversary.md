# A bounded obstruction using both caps

Under [the baseline](BASELINE.md) consider the alternating six-plat of [Trial 25](../jones-trial-25/03/synthesis.md) with top 12,34,56 and bottom 23,45,61. Insert $g D^{10}g^{-1}$, where $D=(\sigma_1\sigma_2)^3$ and $g$ is a product of at most five powers $\sigma_i^{2a}$ with arbitrary signed integers $a$. **In this family T implies rank zero**, independently of further membership tests. This is a finite computational obstruction. It does not cover arbitrary conjugators.

Here is the reduction. The middle block, normalized as [in Trial 25](../jones-trial-25/03/adversary.md), acts as identity at $-1$, giving determinant one. At a primitive twentieth root it acts by $-1$ on the one-dimensional quotient by the four pairings containing a turnback inside the first triple, and by $+1$ on those four pairings. Indeed the normalized single twist has quotient eigenvalue $t^{-3}$ and fixes the turnbacks. The sole remaining pairing is the rainbow 16,25,34. The operator minus identity thus has rank one. The closure pairing with conjugation at unit modulus makes each braid unitary since $e_i$ is self-adjoint and the eigenvalue ratio is $-t$. The pairing is nondegenerate, for example at $t=\exp(2\pi i/20)$ the five-pairing Gram matrix of loops has determinant $\delta^5(\delta^2-1)^4(\delta^2-2)$ (unnormalized). Hence the two eigenspaces are orthogonal, and the normalized closure equals one exactly when at least one of the top and bottom cap vectors propagated by $g$ has zero rainbow coefficient. The reference closure without the block is the unknot. The bottom uses the same $g$ by adjunction.

A necessary test reduces these two coefficients modulo the prime 100361. Choose $u$ of order 40, set $t=u^2$, $\delta=u+u^{-1}$ by choosing $A^{-2}=-u$. Up to a common scalar, each block acts by $I+(t^{2a}-1)e_i/\delta$. Reduction preserves exact zeros. On the colors from Trial 25, the square adds $(1-s)(x-y)$ to each entry, with $s$ the left multiplier. The middle block conjugates by the tenth power of the product on the first triple, hence reflects in its fixed point $x-y+z$. The six projective inputs test all nonconstant colors modulo translations. Determinant one and deck pairing make this test sufficient to detect positive rank as in the linked argument.

Reduce $a$ modulo ten for both tests. Combine consecutive equal indices and sort commuting inversions until none remains. Trailing indices other than 3 commute with $D$ and may be deleted. The empty word gives the unknot. The following JavaScript prints 2236095 words, 1017288 passing the necessary modular condition, zero also having positive rank. Arithmetic remains within exact integers in double precision. Pairings use zero-based partner lists.

```js
const pairs=["103254","321054","105432","543210","521430"],p=100361;
const M=Array.from({length:5},(_,i)=>pairs.map(w=>{
 let a=w.split(""),x=a[i],y=a[i+1];
 if(+x==i+1)return -1;
 a[i]=i+1;a[i+1]=i;a[x]=y;a[y]=x;
 return pairs.indexOf(a.join(""))
}));
function pw(a,n,p){let x=1;for(;n;n>>=1,a=a*a%p)if(n&1)x=x*a%p;return x}
function field(p,k){let t;for(let a=2;a<p;a++){t=pw(a,(p-1)/40,p);if(pw(t,20,p)!=1&&pw(t,8,p)!=1)break}
let d=(t+pw(t,p-2,p))%p;t=k||t*t%p;
let C=[];for(let i=0;i<5;i++)for(let j=1;j<=9;j++){let r=pw(t,2*j,p),e=(r-1+p)*pw(d,p-2,p)%p;let B=new Array(25).fill(0);for(let l=0;l<5;l++){let m=M[i][l];B[l*5+l]=m<0?r:1;if(m>=0)B[m*5+l]=e} C.push(B)}
return C}

const C=field(p), W=[];
function col(W){let v=[1,1,0,0,0,0],w=[0,0,1,1,0,0];function cross(i,a){let s=i%2?3:2; for(let z of [v,w]){let x=z[i],y=z[i+1],e=(1-s)*(x-y)*a;z[i]=(x+e+9995)%5;z[i+1]=(y+e+9995)%5}}
for(let i of W)cross(i/9|0,i%9+1);
for(let z of [v,w]){let c=z[0]-z[1]+z[2]; for(let j=0;j<3;j++)z[j]=(2*c-z[j]+50)%5}
for(let i of [...W].reverse())cross(i/9|0,-(i%9+1));
for(let l=0;l<6;l++){let z=v.map((k,i)=>l==5?w[i]:(k+l*w[i])%5);if(z[1]==z[2]&&z[3]==z[4]&&z[0]==z[5])return true}return false}

function act(B,v){let w=[];for(let j=0;j<25;j+=5)
 w.push((B[j]*v[0]+B[j+1]*v[1]+B[j+2]*v[2]+B[j+3]*v[3]+B[j+4]*v[4])%p);
 return w}
let tests=0,zeros=0,positive=0;
function dfs(n,v,w,last){
 for(let i=0;i<5;i++){
 if(i==last||i<last-1||n==1&&i!=2)continue;
 for(let a=1;a<=9;a++){
 let j=9*i+a-1,B=C[j];W.push(j);
 let x=act(B,v),y=act(B,w);
 if(i==2){tests++;if(!x[3]||!y[3]){zeros++;if(col(W))positive++}}
 if(n>1)dfs(n-1,x,y,i);
 W.pop()
 }}}
dfs(5,[1,0,0,0,0],[0,0,0,0,1],-1);
console.log(tests,zeros,positive)
```
