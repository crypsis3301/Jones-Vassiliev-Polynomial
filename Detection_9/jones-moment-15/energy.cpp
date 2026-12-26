// Read the KnotInfo PD_3-16.txt table on standard input.
// Compute E by matching adjacent endpoints of each smoothing, then
// dividing the bracket by one circle, up to a monomial.
// Build with g++ -O3 -std=c++17 -fopenmp energy.cpp -o /tmp/energy
#include <array>
#include <vector>
#include <cassert>
#include <algorithm>
#include <string>
#include <iostream>
#include <cstdint>
#include <cstring>
using namespace std;
struct State {
  unsigned char mates[34]{};
  int64_t c[54]{};
};
int pairup(unsigned char *p,int i,int j) {
  int a=p[i],b=p[j];
  p[i]=p[j]=0;
  if(a==j) return 1;
  if(!a) a=i;
  if(!b) b=j;
  p[a]=b; p[b]=a;
  return 0;
}
using Cross = array<int,4>;
int64_t energy(const string &s) {
  int n=0, a[64];
  size_t l=s.find(",[");
  assert(l!=string::npos);
  for(;l<s.size();l++){
    if(s[l]<'0'||s[l]>'9') continue;
    int j=s[l]-'0';
    if(s[l+1]>='0'&&s[l+1]<='9') j=10*j+s[++l]-'0';
    assert(n<64&&j>=0&&j<=32);
    a[n++]=j+1;
  }
  assert(n%4==0);
  n/=4;
  Cross v[16]; uint64_t mask[16]{};
  for(int i=0;i<n;i++) for(int j=0;j<4;j++){
    int t=v[i][j]=a[4*i+j];
    assert(!(mask[i]&(1ULL<<t)));
    mask[i]|=1ULL<<t;
  }
  uint64_t open=0;
  vector<State> states(1), next;
  states[0].c[17]=1;
  int bottom=17, top=17;
  for(int i=0;i<n;i++){
    int which=i, w=100;
    for(int j=i;j<n;j++){
      int k=__builtin_popcountll(mask[j]^open);
      if(k<w) {which=j; w=k;}
    }
    open ^= mask[which];
    swap(mask[i],mask[which]);
    swap(v[i],v[which]);
    next.clear();
    int lo=52,hi=0;
    for(const auto &s0: states) for(int j=0;j<2;j++){
      unsigned char p[34]; memcpy(p,s0.mates,34);
      auto &c=v[i];
      int k=pairup(p,c[j],c[1+j])+pairup(p,c[2+j],c[(3+j)%4]);
      int ind=0;
      while(ind<(int)next.size() && memcmp(next[ind].mates,p,34)) ++ind;
      if(ind==(int)next.size()){ next.emplace_back();memcpy(next[ind].mates,p,34);}
      int64_t *dest=next[ind].c;
      // x=A^2. Each crossing scaled by A has coefficients x and 1.
      lo=min(lo,bottom+j-k); hi=max(hi,top+j+k);
      assert(lo>=0&&hi<54);
      const int64_t *src=s0.c;
      if(k==0) for(int r=bottom;r<=top;r++) dest[r+j]+=src[r];
      if(k==1) for(int r=bottom;r<=top;r++) {
        dest[r+j-1]-=src[r];dest[r+j+1]-=src[r];
      }
      if(k==2) for(int r=bottom;r<=top;r++) {
        dest[r+j-2]+=src[r];dest[r+j]+=2*src[r];dest[r+j+2]+=src[r];
      }
    }
    states.swap(next);bottom=lo;top=hi;
    while(bottom<top&&all_of(states.begin(),states.end(),[&](const State &s){return !s.c[bottom];})) ++bottom;
    while(top>bottom&&all_of(states.begin(),states.end(),[&](const State &s){return !s.c[top];})) --top;
  }
  assert(!open&&states.size()==1);
  auto f=states[0].c;
  int64_t sum=0,e=0;
  // Divide by 1+x^2 (unit times a circle).
  for(int r=bottom;r<=top-2;r++){
    if((r-bottom)%2)assert(!f[r]);
    sum+=f[r];e+=f[r]*f[r];
    f[r+2]-=f[r];
  }
  assert(f[top-1]==0&&f[top]==0&&abs(sum)==1);
  return e;
}
int main(int argc,char** argv){
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int limit=argc>1?atoi(argv[1]):15;
  long long total=0,hits=0;
  for(;;){
    vector<string> in;string s;
    while(in.size()<8192&&getline(cin,s)) if(s.find(",[")!=string::npos) in.push_back(s);
    if(in.empty())break;
    vector<int64_t> res(in.size());
    #pragma omp parallel for schedule(dynamic,32)
    for(int i=0;i<(int)in.size();i++)res[i]=energy(in[i]);
    for(int i=0;i<(int)in.size();i++)if(res[i]<=limit){
      cout<<res[i]<<" "<<in[i]<<"\n";hits++;
    }
    total+=in.size();cout.flush();
    if(total%131072==0)cerr<<total<<" diagrams\n";
  }
  cerr<<hits<<" diagrams with E <= "<<limit<<" of "<<total<<" total\n";
}
