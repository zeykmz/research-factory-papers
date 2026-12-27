// Start of the new traversal and the per-section accounting checks.
static_assert(tail::S==Q && tail::N==Y && tail::U==100000);
struct Account {
    Z old=0,current=0,increment=0,fused=0;
    Z carry=0,lift=0,excess=0;
    Z alt=0,prior=0,pure=0,fees=0;
    I count=0,positive=0,extra=0,active=0,used=0,needed=0,improved=0;
};
struct Factor {
    Z num,den;
    I operator()(I price)const{
        assert(price>=0 && price<3*Q);
        Z a=num*price/den;
        assert(a>=0 && a<=numeric_limits<I>::max());
        return I(a);
    }
};
ofstream trace;
template<int R> void section(const array<int,R>& k,int j,Account& acc){
    int net=-DEN;
    for(int i=0;i<R;i++){
        int w=W[k[i]];
        net+=w;
        for(int z=0;z<i;z++)net-=max(w+W[k[z]]-DEN,0);
    }
    if(net<=0)return;
    assert(net<=400000);
    Z denom=DEN*tail::factorial(R-1);
    Z num=Z(1000000000)*net*tail::eulerian(R,j);
    int run=1;
    for(int i=0;i<R;i++){
        num*=R;
        if(i>0)run=k[i]==k[i-1]?run+1:1;
        denom*=run*(R*k[i]+j);
    }
    Factor amount{num,denom};
    // Sets valid for P and P' use all proper subsets. The terminal child
    // and the .600 fallback use only the one- and two-label options.
    coverage::Cuts cover;
    int slots[32],singles[32],ns=0,nr=0;
    int directlevel=36000;
    tail::Levels best=tail::both;
    tail::Bid bid;
    bool permit=false;
    for(int mask=(1<<R)-2;mask>0;--mask){
        int size=0,total=0;
        for(int i=0;i<R;++i)if(mask&(1<<i)){++size;total+=k[i];}
        int lo=total+max(0,j+size-R),hi=total+min(size,j);
        int w=hi-lo;
        assert(w>=1 && w<=2);
        cover.add(lo,hi);
        int d=min(tail::d(lo),tail::d(hi));
        if(hi<=400){
            singles[ns++]=lo+400*(w-1);
            if(lo>=125){
                int band=(w==1?0:(R==4?1:(size==j?2:3)));
                slots[nr++]=lo+END*band;
                directlevel=max(directlevel,d);
                bid.consider(lo,w,R,j,size,total);
            }else assert(d<=36000);
        }else assert(d<=36000);
        if(size>2)continue;
        if(hi<=180 || (lo>=209 && hi<=390))permit=true;
        if(lo>400)continue;
        const auto& other=tail::children[w-1][lo];
        for(int q=0;q<165;q++)best[q]=max(best[q],other[q]);
    }
    assert(directlevel>=36000&&directlevel<=37500);
    int levels[coverage::last+1]={};
    bool audit_now=acc.count%1024==0;
    cover.generate(levels,audit_now);
    auto [base,better]=audit::paired(slots,nr,singles,ns,directlevel,levels);
    if(audit_now){
        auto before=audit::evaluate(slots,nr,singles,ns,directlevel);
        assert(before.both==base.both);
    }
    assert(0<=base.both && base.both<=better);
    I oldbonus=bonus(directlevel,k.data(),R);
    I directcredit=max<I>(0,tail::price(directlevel));
    I line=bid.old;
    I before=max({base.both+oldbonus,directcredit,line});
    I replaced=max({better+oldbonus,directcredit,line});

    // First compute J and T without consulting the continuation prices.
    int J[50];
    I T=0;
    for(int band=0;band<50;band++){
        int a=12000+10*band;
        int here=max((Y+a)/2,directlevel);
        for(int label:k){
            if(label<125 || label>=200)continue;
            int u=60*label+a;
            int trial=min(Y-u-70,24000+3*u/5);
            here=max(here,trial);
        }
        assert(36000<=here&&here<=37500);
        J[band]=here;
        T+=tail::terminal[here-36000][band];
    }
    I baseline=max(directcredit,T);
    bool need_safe=line>baseline;
    I costs[165];
    for(int q=0;q<165;q++){
        int h=best[q];
        assert(!h || (h>36000 && h<=37500));
        costs[q]=(h?tail::rates[h-36000].high[q]:100*Q);
    }
    int cached=0;
    tail::Charges last{},peak{};
    bool known=false;
    I G=0,safe=0,active=0,active_safe=0;
    for(int b=0;b<50;b++){
        int h=J[b];
        bool full=h>=3*(12010+10*b);
        if(!full && !permit)continue;
        if(h!=cached){
            cached=h;
            last=tail::evaluate(costs,h);
        }
        I inc=last.price(b,h,full);
        I sec=inc;
        if(need_safe && h<bid.top){
            if(!known){
                peak=tail::evaluate(costs,bid.top);
                known=true;
            }
            // Left price at U. Penalty and permitted bands remain those at J.
            sec=peak.price(b,h,full);
        }
        assert(inc>=sec&&sec>=0);
        G+=inc;safe+=sec;
        if(full){active+=inc;active_safe+=sec;}
    }
    I oldterm=max(safe,G-max<I>(0,line-baseline));
    I oldactive=max(active_safe,active-max<I>(0,line-baseline));
    assert(oldterm==max(baseline+G,line+safe)-max(baseline,line));
    I whole=max(max(better+oldbonus,baseline)+G,line+safe);
    I missing=max<I>(0,replaced+oldterm-whole);
    assert(missing==0);
    I x=amount(replaced),y=amount(oldterm),f=amount(whole);
    I stdcarry=amount(replaced+oldterm)-x-y;
    I altcarry=f-x-amount(whole-replaced);
    I add=f-amount(replaced+oldterm);
    assert((stdcarry==0||stdcarry==1) && (altcarry==0||altcarry==1) && add>=0);
    ++acc.count;
    acc.old+=amount(before);
    acc.current+=x;
    acc.increment+=y;
    acc.fused+=f;
    acc.carry+=stdcarry;
    acc.lift+=add;
    acc.excess+=missing;
    acc.alt+=altcarry;
    acc.prior+=amount(before+oldterm)-amount(before)-y;
    acc.pure+=amount(whole-replaced-oldterm);
    acc.positive+=oldterm>0;
    acc.active+=amount(oldactive);
    acc.used+=G>0;
    acc.needed+=need_safe;
    acc.improved+=whole>replaced+oldterm;
    acc.extra+=add>0;
    acc.fees+=G-safe;
    if(audit_now || (R==4 && j==1 && k[0]==120 && k[1]==245 && k[2]==280 && k[3]==354)
       || (add>0 && acc.extra==1)){
        trace<<R<<' '<<j;
        for(int a:k)trace<<' '<<a;
        trace<<' '<<net<<' '<<decimal(num)<<' '<<decimal(denom)<<' '<<directlevel<<' '<<permit
             <<' '<<base.both<<' '<<better<<' '<<oldbonus<<' '<<directcredit<<' '<<line
             <<' '<<bid.top<<' '<<T<<' '<<G<<' '<<safe<<' '<<oldterm<<' '<<whole<<' '<<x
             <<' '<<y<<' '<<f<<' '<<stdcarry<<' '<<add<<'\n';
    }
}

template<int R> void go(ostream& detail,int cutoff){
    Z total=0;
    I profiles=0;
    for(int j=1;j<R;++j){
        for(int first=120;first<=cutoff && R*first<=1000-j;++first){
            Account a;
            array<int,R> k{};
            k[0]=first;
            // Exhaust sorted tuples using only sum and order constraints.
            auto walk=[&](auto self,int i,int left)->void{
                if(i==R-1){
                    assert(left>=k[i-1] && left<1000);
                    k[i]=left;
                    section<R>(k,j,a);
                    return;
                }
                for(int p=left/(R-i);p>=k[i-1];--p){
                    k[i]=p;
                    self(self,i+1,left-p);
                }
            };
            walk(walk,1,1000-j-first);
            if(!a.count)continue;
            assert(a.fused==a.current+a.increment+a.lift+a.carry);
            auto key=[&](ostream& out)->ostream&{return out<<R<<' '<<j<<' '<<first<<' '<<a.count;};
            key(cout)<<' '<<decimal(a.old)<<' '<<decimal(a.current)<<' '<<decimal(a.increment)
                     <<' '<<decimal(a.fused)<<' '<<decimal(a.carry)<<' '<<decimal(a.lift)
                     <<' '<<decimal(a.excess)<<'\n';
            key(detail)<<' '<<a.positive<<' '<<a.active<<' '<<decimal(a.increment)
                       <<' '<<decimal(a.alt)<<' '<<decimal(a.prior)<<' '<<decimal(a.pure)
                       <<' '<<a.used<<' '<<a.needed<<' '<<a.improved<<' '<<a.extra<<' '<<decimal(a.fees)<<'\n';
            total+=a.fused;
            profiles+=a.count;
        }
        cout.flush();detail.flush();trace.flush();
        cerr<<"r "<<R<<" j "<<j<<" running "<<profiles<<" "<<decimal(total)<<endl;
    }
    if(cutoff>=249)assert(profiles==(R==4?1567829:7083081));
}

int main(int argc,char** argv){
    assert(argc==6 || argc==7);
    int cutoff=argc==7?atoi(argv[6]):249;
    assert(cutoff>=120 && cutoff<=249);
    read_weight(argv[3]);
    auto saved=cout.rdbuf(cerr.rdbuf());
    init(argv[1],argv[2]);
    cout.rdbuf(saved);
    assert(width==840 && cap==tail::Cap && start_cut==120 && DEN==tail::U);
    prepare_terminal();
    audit::table();audit::readBands();audit::makePairs();audit::makeSingles();
    assert(freopen(argv[3],"r",stdin));
    tail::setup();tail::fill_options<true>();
    for(int i=start_cut;i<N;i++)assert(W[i]==tail::weight[i]);
    ofstream detail(argv[4]);
    trace.open(argv[5]);
    assert(detail&&trace);
    go<4>(detail,cutoff);go<5>(detail,cutoff);
    assert(detail&&trace&&cout);
    return 0;
}
