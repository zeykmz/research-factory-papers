// Appended to a temporary copy of terminal.cpp by verify.py.
// Derive independent midpoint/trapezoid enclosures at twice the resolution.
namespace verify {
constexpr int MM=400000, C=MM+4;
constexpr I R=10000000000000000LL;
struct Interval { I lo,hi; };
Interval F[C],f[C];
I up(Z a,I b){return I((a+b-1)/b);}
void tables(){
    Z al=2*Z(R)*MM,ah=al,bl=0,bh=0;
    I largest=0,spread=0;
    int count=0;
    for(int i=MM;i<=12*MM;i++){
        Z q=al,r=ah,p=bl,t=bh;
        int j=i-MM;
        Interval s=F[j%C],m=F[(j+C-1)%C];
        if(i>2*MM){
            if(i%2==0){
                bl+=2*m.lo;bh+=F[(j+C-2)%C].hi+s.hi;
                p=bl;t=bh;
            }else{
                p+=s.lo;t+=m.hi;
            }
        }
        if(i>3*MM){
            Interval h=f[j%C],g=f[(j+C-1)%C];
            if(i%2==0){
                al+=f[(j+C-2)%C].lo+h.lo;ah+=2*g.hi;
                q=al;r=ah;
            }else{
                q+=g.lo;r+=h.hi;
            }
        }
        F[i%C]={I(q/i),up(r,i)};
        f[i%C]={I(p/i),up(t,i)};
        if(i%2==0){
            for(auto e:{0,1}){
                auto a=e?f[i%C]:F[i%C];
                assert(0<=a.lo && a.lo<=a.hi && a.hi<=2*R);
                I b=(e?small[i/2]:tab[i/2])*(R/B);
                largest=max(largest,max(a.hi-b,b-a.lo));
                spread=max(spread,a.hi-a.lo);
                assert(a.hi-b<=25*(R/B)&&b-a.lo<=25*(R/B));
                ++count;
            }
        }
    }
    cout<<"Both ordinate tables, nodes, scale, maximum enclosure width, maximum discrepancy "
        <<count<<" "<<R<<" "<<spread<<" "<<largest<<"\n";
}
void costs(){
    int low=0,high=0,sentinel=0;
    for(int q=35;q<200;q++){
        auto check=[&](int h,I price,bool upper){
            if(h<36300&&upper){assert(price==2000000000);sentinel++;return;}
            assert(h>=36000&&h<=37500);
            const I x=h-12000-60*q;
            Z a=0;
            if(q>=107){
                assert(x<=180*q);
                a=Z(price)*x*(q+1)-Z(2)*U*Y;
            }else{
                int i=upper?x*200000/(60*q):up(x*200000,60*q);
                assert(i>=200000&&i<=12*200000);
                Z raw=(Z(price)*(q+1)*(q+1)+(Z(4800000000000LL)/(q+1)/(q+1))*(q+1)*(q+1));
                a=raw-Z(tab[i]+(upper?25:-25))*10;
            }
            if(upper){assert(a>=0);high++;}else{assert(a<=0);low++;}
        };
        I last=2000000000;
        for(int h=36000;h<=37500;++h){
            I pr=leftSide[h-36000].price[q-35];
            check(h,pr,false);
            assert(pr<=last&&pr>0);
            last=pr;
        }
        const int x=12000+60*q,y=12500+60*(q+1);
        const int level=min(60000-3*y/2,(60000+x)/2);
        check(level,block.price[q-35],true);
        if(level>=36300)assert(4*(level-y)>60000);
        for(int width:{1,2}) for(int k=0;k<1000;k++){
            int h=60000-60*(k+width+q+1);
            h=min(h,(120000+180*(k+q))/5);
            check(h,upperChild[width-1][k].price[q-35],true);
            if(h>=36300){
                assert(h-60*(k+width+q+1)>=2*h-60000);
                assert(2*h-60000>12500);
            }
        }
    }
    cout<<"Lower, upper and omitted cost entries "<<low<<" "<<high<<" "<<sentinel<<"\n";
    int n=0;
    for(int s=0;s<50;s++){
        int b=12010+10*s;
        for(int h=36000;h<=37500;h++){
            auto t=penalty[s][h-36000];
            Z u=I(h-b)*(36000-2*b),v=Z(2)*U*Y*max(3*b-h,0);
            assert(t*u>=v&&(t-1)*u<v);
            ++n;
        }
    }
    cout<<"Uncovered-tail penalties "<<n<<"\n";
}
}
int main(int argc,char**argv){
    assert(argc==2);
    prepare(argv[1]);
    verify::tables();
    verify::costs();
    cout<<"PASS\n";
}
