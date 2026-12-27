#pragma once
constexpr int KAP=7;
inline int newweight(int i,int N){
    if(1000*i<125*N)return KAP;
    if(1000*i<155*N)return 6;
    if(1000*i<180*N)return 5;
    if(1000*i<200*N)return 4;
    if(1000*i<250*N)return 3;
    if(1000*i<261*N)return 2;
    if(1000*i<277*N)return 1;
    return 0;
}
