#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
#include <functional>
using namespace std;
int main(int argc,char**argv){
 int n=argc>1?stoi(argv[1]):6; if(n<5||n>6) return 2;
 vector<pair<int,int>> es; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)es.push_back({i,j});
 int m=es.size(),N=1<<m,K=1<<(2*(n-1));
 vector<int> bd(N),rank(N);vector<array<int,6>> comp(N);
 vector<int> delta(m); for(int e=0;e<m;e++){auto[u,v]=es[e];delta[e]=(u==n-1?0:1<<(2*u))^(v==n-1?0:1<<(2*v));}
 for(int M=0;M<N;M++){
  array<int,6> p{};for(int i=0;i<n;i++)p[i]=i;
  function<int(int)>f=[&](int x){while(p[x]!=x)x=p[x];return x;};
  for(int e=0;e<m;e++)if(M>>e&1){auto[u,v]=es[e];bd[M]^=(1<<u)^(1<<v);int a=f(u),b=f(v);p[a]=b;}
  int k=0;for(int i=0;i<n;i++){comp[M][i]=f(i);k+=f(i)==i;}rank[M]=__builtin_popcount((unsigned)M)-n+k;assert(rank[M]>=0);
 }
 vector<array<int,5>> pat;array<int,5>a{};function<void(int,int)>rg=[&](int i,int mx){if(i==5){pat.push_back(a);return;}for(int j=0;j<=mx+1;j++){a[i]=j;rg(i+1,max(mx,j));}};a[0]=0;rg(1,0);assert(pat.size()==52);
 vector<int32_t> dp((size_t)N*K);dp[0]=1;
 for(int M=1;M<N;M++){int e=__builtin_ctz((unsigned)M),M0=M&(M-1),v1=delta[e],v2=v1<<1,v3=v1^v2;auto dst=&dp[(size_t)M*K];auto src=&dp[(size_t)M0*K];for(int q=0;q<K;q++)dst[q]=src[q^v1]+src[q^v2]+src[q^v3];}
 auto charge=[&](initializer_list<pair<int,int>> occ){int q=0;for(auto[v,c]:occ)if(v!=n-1)q^=c<<(2*v);return q;};
 auto signedflow=[&](int M,array<int,5>a){auto[x,y,b,c,d]=a;int qs[8]={charge({{y,2},{b,2},{c,3},{d,3}}),charge({{y,2},{c,2},{b,3},{d,3}}),charge({{y,2},{d,2},{b,3},{c,3}}),charge({{y,3},{b,3},{c,3},{d,3}}),charge({{x,1},{y,1},{x,2},{b,2},{c,3},{d,3}}),charge({{x,1},{y,1},{x,2},{c,2},{b,3},{d,3}}),charge({{x,1},{y,1},{x,2},{d,2},{b,3},{c,3}}),charge({{x,1},{y,1},{x,3},{b,3},{c,3},{d,3}})};int s[8]={1,1,1,-1,-1,-1,-1,1};int64_t z=0;for(int j=0;j<8;j++)z+=s[j]*(int64_t)dp[(size_t)M*K+qs[j]];return z;};
 int pre=0;for(int e=0;e<m;e++)if(es[e]==pair{0,4}||es[e]==pair{1,2}||es[e]==pair{1,3})pre|=1<<e;
 assert(signedflow(pre,{0,1,2,3,4})==-2);
 ofstream out(argc>2?argv[2]:"certificate.csv");out<<"pattern,graph_mask,rank,A,C,delta\n";long cnt=0,neg=0,zero=0;int64_t minv=INT64_MAX;map<int64_t,int>hist;
 for(auto a:pat){auto[x,y,b,c,d]=a;int need=(1<<y)^(1<<b)^(1<<c)^(1<<d),xy=(1<<x)^(1<<y);for(int M=0;M<N;M++)if(bd[M]==need){int64_t A=0,C=0;for(int F=M;;F=(F-1)&M){int R=M^F;auto cp=comp[R];if(bd[F]==0&&cp[y]==cp[b]&&cp[y]==cp[c]&&cp[y]==cp[d])A+=1LL<<rank[R];if(bd[F]==xy&&cp[x]==cp[b]&&cp[x]==cp[c]&&cp[x]==cp[d])C+=1LL<<rank[R];if(F==0)break;}int64_t z=2*(A-C);assert(z==signedflow(M,a));minv=min(minv,z);cnt++;hist[z]++;zero+=z==0;if(z<0){neg++;cerr<<"NEG "<<M<<" ";for(int k:a)cerr<<k;cerr<<" A="<<A<<" C="<<C<<" rank="<<rank[M]<<"\n";}
 for(int k:a)out<<k;out<<","<<M<<","<<rank[M]<<","<<A<<","<<C<<","<<z<<"\n";}}
 cout<<"n="<<n<<" cases="<<cnt<<" negative="<<neg<<" zero="<<zero<<" min="<<minv<<"\n";for(auto[z,c]:hist)cout<<z<<":"<<c<<" ";cout<<"\n";return neg?1:0;
}
