// Adapted from Note 15, energy.cpp. Use without -DNDEBUG.
// The default input is KnotInfo PD text. "jones" reads Dartmouth Jones rows.
#ifdef NDEBUG
#error Enable assertions to verify this calculation
#endif
#include <numeric>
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
// cut = -1 checks the closed diagram. Otherwise check its crossing exterior.
constexpr int64_t P=1000000007;
int64_t screen(const string &s,int cut) {
  int n=0, arcs[64];
  size_t l=s.find(",[");
  assert(l!=string::npos);
  for(;l<s.size();l++){
    if(s[l]<'0'||s[l]>'9') continue;
    int j=s[l]-'0';
    if(s[l+1]>='0'&&s[l+1]<='9') j=10*j+s[++l]-'0';
    assert(n<64&&j>=0&&j<=32);
    arcs[n++]=j+1;
  }
  assert(n%4==0);
  n/=4;
  Cross v[16]; uint64_t mask[16]{};
  for(int i=0;i<n;i++) for(int j=0;j<4;j++){
    int t=v[i][j]=arcs[4*i+j];
    assert(!(mask[i]&(1ULL<<t)));
    mask[i]|=1ULL<<t;
  }
  if(cut>=n)return -2;
  if(cut>=0){
    --n;
    swap(mask[n],mask[cut]);
    swap(v[n],v[cut]);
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
  if(cut<0){
    assert(!open && states.size()==1);
    auto f=states[0].c;
    // Divide by one loop, up to a signed monomial. Record the three moments.
    int64_t sum=0,d=0,d1=0,d2=0;
    for(int r=bottom;r<=top-2;r++){
      if((r-bottom)%2)assert(!f[r]);
      int i=(r-bottom)/2;
      int64_t a=(i%2?-1:1)*f[r];
      d+=a; d1+=i*a; d2+=i*i*a; sum+=f[r];
      f[r+2]-=f[r];
    }
    assert(f[top-1]==0&&f[top]==0&&abs(sum)==1&&abs(d)%2==1);
    if(abs(d)!=1)return 1; // sentinel, a curvature cannot equal 1
    assert(abs(d1)<(1LL<<28));
    int64_t C=d1*d1-d*d2;
    assert(C%24==0);
    return C;
  }
  // Coefficients of the two matchings at the cut, stripped of monomials.
  assert(open&&states.size()==2);
  int64_t f[2][28]={};
  int64_t d[2]={};
  int r[2]={};
  for(int a:{0,1}){
    auto src=states[a].c;
    int lo=bottom;while(lo<=top&&!src[lo])++lo;
    assert(lo<=top);
    for(int i=lo;i<=top;i+=2){
      int idx=(i-lo)/2;
      if(src[i])r[a]=idx;
      d[a]+=(idx%2?-1:1)*src[i];
      assert(abs(src[i])<P && (i==top||!src[i+1]));
      f[a][idx]=src[i];
    }
  }
  if(gcd(d[0],d[1])!=1)return -1;
  if(r[0]==0||r[1]==0)return 0;
  // Pseudo-division modulo P. Degrees are unchanged before the first step.
  int a=0,b=1;
  while(r[b]>=0){
    while(r[a]>=r[b]){
      int64_t u=f[a][r[a]],v=f[b][r[b]];
      int k=r[a]-r[b];
      for(int j=0;j<r[a];j++)
        f[a][j]=(f[a][j]*v-(j>=k?f[b][j-k]*u:0))%P;
      --r[a];while(r[a]>=0 && f[a][r[a]]==0)--r[a];
    }
    swap(a,b);
    if(r[b]==0)return 0;
  }
  return r[a];
}

void jones(){
   ios::sync_with_stdio(false);cin.tie(nullptr);
   string s;long long n=0,det=0,hits=0;
   while(getline(cin,s)){
      if(s.empty()) continue;
      ++n; int q=s.find(',');
      assert(q>=3&&q<=19&&s.size()<=512);
      const char *p=s.c_str()+q+1;
      int64_t a=0,b=0,d=0,e=0,f=0;
      while(*p){
         int sign=1;
         if(*p=='-'){++p;sign=-1;}
         else if(*p=='+')++p;
         assert(isdigit(*p)||*p=='x');
         int64_t c=0;
         while(isdigit(*p)){assert(c<=1000);c=10*c+*p++-'0';}
         if(!c)c=1;
         c*=sign;
         int j=0;
         if(*p=='x'){
             ++p; assert(*p=='^');++p;
             int sx=*p=='-'?-1:1;
             if(sx==-1)++p;
             assert(isdigit(*p));
             while(isdigit(*p)){assert(j<10);j=10*j+*p++-'0';}
             assert(j%2==0);
             j=j/2*sx;
         }
         a+=c;b+=j*c;
         if(j%2)c=-c;
         d+=c;e+=j*c;f+=j*j*c;
      }
      assert(a==1&&b==0&&d%2);
      if(abs(d)==1){
          ++det; auto C=e*e-d*f;
          assert(C%24==0);
          if(C==0) {++hits;cout<<n<<" "<<s<<endl;}
      }
   }
   cerr<<n<<" rows, "<<det<<" determinant one, "<<hits<<" with zero curvature"<<endl;
}
int main(int argc,char** argv){
  if(argc>1&&string(argv[1])=="jones"){jones();return 0;}
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  for(int i=2;int64_t(i)*i<=P;i++)assert(P%i);
  int total=0,det=0,hits=0,cuts=0,primitive=0;
  bool full=argc>1&&string(argv[1])=="cuts";
  for(;;){
    vector<string> in;string s;
    while(in.size()<4096&&getline(cin,s)) if(s.find(",[")!=string::npos) in.push_back(s);
    if(in.empty())break;
    vector<int64_t> C(in.size());
    #pragma omp parallel for schedule(dynamic,16) reduction(+:cuts,primitive)
    for(int i=0;i<(int)in.size();i++){
      C[i]=screen(in[i],-1);
      if(full)for(int j=0;j<16;j++){
        auto g=screen(in[i],j);
        if(g==-2)break;
        cuts++;
        if(g==-1)continue;
        primitive++;
        assert(g==0);
      }
    }
    for(int i=0;i<(int)in.size();i++)if(C[i]!=1){
      cout<<C[i]<<" "<<in[i]<<"\n";det++;hits+=C[i]==0;
    }
    total+=in.size();
  }
  cerr<<total<<" rows, "<<det<<" determinant one, "<<hits<<" with zero curvature"<<endl;
  if(full)cerr<<cuts<<" cuts, "<<primitive<<" primitive, all primitive pairs coprime modulo "<<P<<endl;
}
