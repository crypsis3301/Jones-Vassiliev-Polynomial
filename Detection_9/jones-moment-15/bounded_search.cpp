#include <bits/stdc++.h>
using namespace std;
using U = uint64_t;
constexpr U p=2305843009213689601, q=471345213009844031;
U mult(U x,U y){ return (__uint128_t(x)*y)%p; }
U power(U x,U n){U r=1;for(;n;n>>=1,x=mult(x,x)) if(n&1) r=mult(r,x);return r;}
const U d=(1+q+power(q,p-2))%p;
struct Expr {U r;int tp; string s;};
vector<Expr> allx[30];
unordered_set<U> seen;
unordered_map<U,pair<unsigned,unsigned>> canon;
void add(U r,int tp,int n,string s) {
 if(!seen.insert(r).second) return;
 if(tp!=2){
   U t=power(r,128);
   auto it=canon.find(power(t,p-2));
   if(it!=canon.end()) {auto [i,j]=it->second; cout<<s<<"  "<<allx[i][j].s<<" => "<<n+i<<endl;}
   if(t==1) cout<<"unit "<<s<<endl;
   canon.emplace(t,make_pair(n,allx[n].size()));
 }
 allx[n].push_back({r,tp,move(s)});
}
int main(int argc,char**argv) {
 int maxdeg=argc>1?atoi(argv[1]):12;
 auto turn=[](U r){return mult((r+d)%p,power((r+p-1)%p,p-2));};
 auto rot=[](int tp){return tp==0?2:(tp==2?0:1);};
 auto prod=[](int x,int y){return x==2||y==2?2:x^y;};
 for(int n=1;n<=maxdeg;n++){
  for(int a:{-1,1}) {
   auto x=power(p-q,a>0?n:p-1-n);
   if(n>1)add(turn(x),rot(n%2),n,"R"+to_string(a*n));
   add(x,n%2,n,to_string(a*n));
  }
  for (int i=1;i<=n-i;i++)
   for(auto&a:allx[i])for(auto&b:allx[n-i]){
    if(a.tp==2&&b.tp==2) continue;
    auto r=mult(a.r,b.r);int tp=prod(a.tp,b.tp);
    if(r==1||r==0||seen.count(r))continue;
    string s="("+a.s+","+b.s+")";
    add(r,tp,n,s);
    add(turn(r),rot(tp),n,"R"+s);
   }
  cerr<<n<<" "<<allx[n].size()<<" total "<<seen.size()<<endl;
 }
}
