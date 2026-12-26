// g++ -O3 -march=native -std=c++17 -fopenmp twin30.cpp -o twin30
// OMP_NUM_THREADS=3 ./twin30 0 3
// Block b counts twins 30*m-1,30*m+1 for m=M+b*N through M+(b+1)*N-1.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <stdexcept>
#include <omp.h>
using u32=uint32_t;
using u64=uint64_t;
#ifdef TWIN30_TEST
constexpr u64 A=100000000000ULL;
constexpr u64 N=1ULL<<20;
constexpr u64 Q=400000;
constexpr u64 CAP=100;
#else
constexpr u64 A=10000060000000000000ULL;
constexpr u64 N=1ULL<<29;
constexpr u64 Q=3163000000ULL;
constexpr u64 CAP=200000;
#endif
constexpr u64 M=A/30+1;
static_assert(30*M-1>A && 30*(M+CAP*N)+1<Q*Q);
static_assert(Q*Q/ Q == Q);
using namespace std;
static vector<u32> primes(){
  // Sieve all primes in [7,Q]. Each interval is marked by all primes <= 60000.
  const u32 R=60000, D=1U<<20;
  static_assert(u64(R)*R>Q);
  vector<u32> small,p;
  p.reserve(Q>1000000?155000000:40000);
  vector<unsigned char> f(D,0);
  for(u32 i=2;i<=R;++i)if(!f[i]){
    small.push_back(i);
    for(u32 j=i*i;j<=R;j+=i)f[j]=1;
  }
  for(u64 lo=0;lo<=Q;lo+=D){
    fill(f.begin(),f.end(),0);
    for(u64 k:small)if(k!=2){
      u64 a=max(k*k,((lo+k-1)/k)*k);
      if(!(a&1))a+=k;
      for(u32 j=u32(a-lo);j<D;j+=2*k)f[j]=1;
    }
    for(u32 j=1;j<D&&lo+j<=Q;j+=2)if(lo+j>=7&&!f[j])p.push_back(lo+j);
  }
  return p;
}
struct Hit{u32 q;u32 minus;u32 plus;};
static inline Hit roots(u64 m,u32 q){
  // i == +/- 1/30 - m mod q.  q^4 == 1 mod 30.
  const u64 t=q%30;
  const u64 inv=(1+(30-(t*t*t)%30)*q)/30;
  const u64 dx=m%q;
  const u64 a=inv+q-dx, b=2*u64(q)-inv-dx;
  return {q,u32(a<q?a:a-q),u32(b<q?b:b-q)};
}
static inline void strike(u64 *mask,u64 i){
  mask[i>>6]|=u64(1)<<(i&63);
}
static u64 count_block(u64 m,const vector<u32>& p){
  constexpr u32 D=1U<<18;
  vector<u64> mask(N/64,0);
  vector<Hit> small;
  size_t k=0;
  while(p[k]<=D){
    small.push_back(roots(m,p[k]));
    ++k;
  }
  for(u32 o=0;o<N;o+=D){
    u64 *dst=mask.data()+o/64;
    for(auto& h:small){
      u32 a=h.minus,b=h.plus;
      for(;a<D;a+=h.q)strike(dst,a);
      for(;b<D;b+=h.q)strike(dst,b);
      h.minus=a-D; h.plus=b-D;
    }
  }
  for(;k<p.size();++k){
    u32 q=p[k];
    auto h=roots(m,q);
    for(u64 i=h.minus;i<N;i+=q)strike(mask.data(),i);
    for(u64 i=h.plus;i<N;i+=q)strike(mask.data(),i);
  }
  u64 n=0;
  for(u64 w:mask)n+=__builtin_popcountll(~w);
  return n;
}
int main(int argc,char** argv){
  if(argc!=3)return 1;
  u64 first=strtoull(argv[1],nullptr,10), stop=strtoull(argv[2],nullptr,10);
  if(first>=stop||stop>CAP)return 1;
  double t=omp_get_wtime();
  auto p=primes();
  fprintf(stderr,"%zu primes in [7,%llu] after %.3fs\n",p.size(),(unsigned long long)Q,omp_get_wtime()-t);
  #pragma omp parallel for schedule(dynamic)
  for(u64 i=first;i<stop;++i){
    u64 m=M+N*i;
    u64 n=count_block(m,p);
    #pragma omp critical
    {
      printf("%llu %llu %llu %llu\n",(unsigned long long)i,(unsigned long long)(30*m-1),(unsigned long long)(30*(m+N-1)+1),(unsigned long long)n);
      fflush(stdout);
      fprintf(stderr,"block %llu completed after %.3fs\n",(unsigned long long)i,omp_get_wtime()-t);
    }
  }
}
