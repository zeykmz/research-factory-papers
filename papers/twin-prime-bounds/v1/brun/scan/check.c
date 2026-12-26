/* Standalone C11 cross-check using ordinary multiples of each sieving prime.
   cc -O3 -std=c11 check.c -o check && ./check 0 1
   Arguments indicate a half-open range of block numbers. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#define WIDTH (UINT64_C(1)<<29)
#define TILE (UINT64_C(1)<<21)
#define LIMIT UINT64_C(3163000000)
#define SIEVE (UINT64_C(1)<<20)
static uint8_t forbidden[WIDTH/8], composite[SIEVE];
static unsigned small[10000], nsmall;
static uint64_t scale[30][2];
static const uint64_t start=UINT64_C(10000060000000000019);
static void initialize(void){
    for(unsigned i=2;i<=57000;++i){
        unsigned j=0;
        while(j<nsmall && i%small[j]!=0 && small[j]*small[j]<=i)++j;
        if(j==nsmall || small[j]*small[j]>i)small[nsmall++]=i;
    }
    /* Each scale[r][s] is the residue k modulo 30 where q*k is 29 or 1. */
    for(unsigned r=1;r<30;++r)
        for(unsigned k=1;k<30;++k){
            if(r*k%30==29)scale[r][0]=k;
            if(r*k%30== 1)scale[r][1]=k;
        }
}
static inline void cross(uint64_t left,uint64_t q,uint64_t len,uint8_t *bits){
    uint64_t k0=left/q;
    uint64_t d=k0-k0%30, r=q%30;
    for(unsigned s=0;s<2;++s){
        uint64_t base=left+2*s, num=(d+scale[r][s])*q;
        if(num<base)num+=30*q;
        uint64_t i=(num-base)/30;
        for(;i<len;i+=q)bits[i/8]|=1u<<(i%8);
    }
}
static void block(uint64_t index){
    uint64_t lo=start+30*WIDTH*index;
    memset(forbidden,0,sizeof forbidden);
    /* Ordinary integer sieve, not an odd sieve. */
    for(uint64_t l=0;l<=LIMIT;l+=SIEVE){
        memset(composite,0,sizeof composite);
        for(unsigned i=0;i<nsmall;++i){
            uint64_t p=small[i], f=p*p;
            if(f<l)f=((l+p-1)/p)*p;
            for(;f<l+SIEVE;f+=p)composite[f-l]=1;
        }
        if(l==0){
            for(uint64_t o=0;o<WIDTH;o+=TILE)
                for(uint64_t q=7;q<SIEVE;q+=2)
                    if(!composite[q])cross(lo+30*o,q,TILE,forbidden+o/8);
        }else{
            for(uint64_t i=1;i<SIEVE && l+i<=LIMIT;i+=2)
                if(!composite[i])cross(lo,l+i,WIDTH,forbidden);
        }
    }
    uint64_t n=0;
    for(size_t i=0;i<sizeof forbidden;++i)n+=8-__builtin_popcount(forbidden[i]);
    printf("%" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 "\n",index,lo,lo+30*(WIDTH-1)+2,n);
    fflush(stdout);
}
int main(int argc,char**argv){
    if(argc!=3)return 1;
    uint64_t a=strtoull(argv[1],0,10),b=strtoull(argv[2],0,10);
    if(a>=b||b>200000)return 1;
    initialize();
    for(;a<b;++a)block(a);
    return 0;
}
