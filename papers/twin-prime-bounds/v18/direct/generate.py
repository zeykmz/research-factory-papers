"""Build direct.cpp from the prior directed traversal, retaining its sieve tables and masks."""
from pathlib import Path
import sys

def patch(old,new,n=1):
    global s
    assert s.count(old)==n,(old,s.count(old))
    s=s.replace(old,new)

path = Path(sys.argv[1]) if len(sys.argv)>1 else Path('../../v15/grids/direct.cpp')
s=path.read_text()
patch('// Compute two whole cell floors and the additional gain outside v6 cubes.', '''// Independent direct traversal of the v16 ordinary and short domains.
// Compare the previous v15 paid integer with the larger paired-density one.
// Store the eligible increase separately for use in the joint ledger.''')
patch('#include <omp.h>', '#include <omp.h>\n#include <cmath>')
patch('corner=1000000;', 'corner=1000000,worst=1000000;')
patch('int center2,int high){','int center2,int high,int far){')
patch('corner=min(corner,high);','corner=min(corner,high);worst=min(worst,far);')
patch('end?loss(h-n):1000000);','end?loss(h-n):1000000,\n              end?max(loss(h),loss(h-n)):1000000);')
patch('max(x+3,y+16));','max(x+3,y+16),max(x+3,y+16));')
patch('    Amount payment(int corner,I density,int z,int s,int a,int p,const Pair& q,bool distinct,bool tied,Z factor)const{',r'''
    using Indices=std::array<int,K>;
    static constexpr I fixed=I(1)<<32;
    static constexpr I factorial=K==3?24:K==4?120:K==5?720:5040;
    static constexpr I mult=factorial<<(6*K);
    static constexpr I power(I x){
        I y=x*x;
        if constexpr(K==3)return y*x;
        if constexpr(K==4)return y*y;
        if constexpr(K==5)return y*y*x;
        return y*y*y;
    }
    // A_j, the monomial cost before the coefficient is applied.
    static constexpr auto costs(){
        std::array<I,97> t{};
        for(I i=1;i<=96;i++)t[i]=i*power(i*K);
        return t;
    }
    static constexpr auto price=costs();
    static int trial(I m,I val){
        Z budget=Z(m)*mult;
        int lo=0,hi=96;
        while(lo<hi){
            int j=(lo+hi)/2;
            if(Z(val)*(price[j+1]-price[j])>budget)hi=j;
            else lo=j+1;
        }
        return lo;
    }
    static I charge(int j,I m,I val,I d){
        Z value=Z(m)*mult*j-Z(val)*price[j];
        return value<=0?0:I(value*K*K/(Z(mult)*d));
    }
    // Fixed-point power with every multiplication directed down.
    template<int shift> static I unit_power(I x){
        I t=x;
        for(int j=0;j<K;j++)t=(Z(t)*x)>>shift;
        return t;
    }
    static I coefficient(I cap,I ratio){
        return ((Z(cap)*ratio-1)>>32)+1;
    }
    static I nonlinear(I h,I penalty,int s,int k0){
        if(h==0)return 0;
        const I d=64*(s+K);
        const int best=trial(h,penalty);
        const I a=best*K*K*(k0+1);
        I compressed=penalty;
        if(a>d){
            // Reduce only the linear penalty by the translated orthant.
            const I frac=(I(1)<<24)-ceildiv(d<<24,a);
            const I drop=unit_power<24>(frac);
            compressed=((Z(penalty)*((I(1)<<24)-drop)-1)>>24)+1;
        }
        const I e=charge(best,h,compressed,d);
        assert(0<=10*e && 10*e<=K*h);
        // Jensen at the linear bound. Evaluate the whole ratio rather
        // than adding the fractional part to the previous iterate.
        constexpr I unit=I(1)<<60;
        I base=(Z(K*h)<<60)/(K*h-e),product=base;
        for(int i=1;i<K;i++)product=(Z(product)*base)>>60;
        I answer=max(I((Z(product)*h)>>60)-h,e+I((Z(e)*e*(K+1))/(2*K*h)));

        const I z=2*k0+1;
        const I logUpper=(6*z*z-4)*d;
        const I logBase=3*z*(z-1)*(z+1);
        for(int j=max(best,1);j<=min(96,best+2);j++){
            const I n=K*K*j;
            // lambda=n/d. An upward geometric ratio and the original
            // penalty are required before subtracting the log wall.
            I tax=fixed+ceildiv(n<<32,(K+2)*d-n);
            if(n*logBase>logUpper){
                I missing=((Z(logUpper)<<32)-1)/(n*logBase)+1;
                tax-=unit_power<32>(fixed-missing);
            }
            I cost=coefficient(tax,penalty);
            I x=(n<<32)/d;
            I x2=Z(x)*x>>32;
            I x3=Z(x)*x2>>32;
            I weight=h+I((Z(h)*(x/2+x2/6+x3/24))>>32);
            answer=max(answer,charge(j,weight,cost,d));
        }
        assert(answer<h);
        return answer;
    }
    static I upward_root(I n){
        I v=I(std::sqrt(double(n)))+1;
        while((v-1)*(v-1)>=n)v--;
        while(v*v<n)v++;
        return v;
    }
    static I min_product(const Indices& index){
        I product=baseMass,var=0,curvature=0;
        for(int k:index){
            I d=2*k+1;
            product=product*(d+1)/d;
            var+=ceildiv(baseMass*baseMass,4*d*d);
            curvature+=baseMass/(6*d*(d+1));
        }
        // The older lower bound uses a larger root and has no
        // nonnegative cubic correction, so it cannot win here.
        I g=upward_root(var)-curvature;
        assert(g>=0 && g<=baseMass);
        I poly=baseMass-g+(Z(g)*g*(3*baseMass-g))/(6*baseMass*baseMass);
        return max(baseMass,(poly*product)/baseMass);
    }
    Amount payment(const Levels& level,I density,int z,int s,int a,int p,const Pair& q,bool distinct,
                   int run,Z factor,const Indices& index,I& paired,I& ratio)const{
        bool tied=run>1;
''')
patch('extraRatio<210000000','extraRatio<230000000')
start=s.index('        I prior=max(current,candidate);')
end=s.index('    Amount terminal(',start)
s=s[:start]+r'''        I prior=max(current,candidate);
        if(tied){
            // Accounting for the smallest member of the tied final run.
            I tilted=extraRatio*((run+1)*(z+1))/((run+1)*z+1);
            I next=Z(best)*tilted*scale/(denominator*baseMass);
            return {prior,max(prior,next)};
        }
        I ordinary=z*(pair-2*first);
        I surplus=max(ordinary,2*(z+1)*(max(average,aligned)-first));
        if(!distinct || surplus<=0)return {prior,prior};

        // Inputs are losses from 5N. The masks eligible at the upper
        // corner each give a lower bound throughout the entire box.
        auto upper=[&](int spread){
            assert(spread>0);
            I lower=max<I>(floorIndex,((cap-spread-8*(s+K))*I(mesh))/(8*(z+1))-mesh);
            I higher=lower+ceildiv(I(spread)*mesh,8*z);
            I ceiling=min<I>(Q*2,ceildiv(I(spread)*Q*(odd?1:2),8*z));
            if(higher<=top)ceiling=min<I>(ceiling,function[higher]-function[lower]+4000);
            return 2*(z+1)*(ceiling-first);
        };
        assert(level.worst<=level.corner+4*K);
        I parent_bound=upper(level.corner+4*K);
        I new_bound=min(parent_bound,upper(level.worst));
        assert(surplus<=new_bound && ordinary>=0);
        if(!ratio){
            I diag=power(s+K);
            Z geom=(factor/7)*power(K);
            assert(factor%7==0 && geom<=diag);
            ratio=((geom<<32)-1)/diag+1;
        }
        I penalty=coefficient(parent_bound,ratio);
        int j=trial(surplus,penalty);
        I simple=charge(j,surplus,penalty,64*(s+K));
        I old15=max(prior,I((cost+Z(simple)*baseMass)*scale/(denominator*baseMass)));

        I reserved=Z(ordinary)*(2*z+2)/(2*z+1);
        I mass=max(reserved,surplus);
        assert(mass<=new_bound);
        I price_cap=coefficient(new_bound,ratio);
        I one=nonlinear(mass,price_cap,s,index[0]);
        Z bonus=Z(one)*baseMass;
        if(reserved>0){
            if(!paired)paired=min_product(index);
            I other=nonlinear(mass-reserved,price_cap,s,index[0]);
            bonus=max(bonus,Z(other)*baseMass+Z(reserved)*(paired-baseMass));
        }
        // cost already contains the original surplus.
        Z improved=cost+Z(mass-surplus)*baseMass+bonus;
        I revised16=improved*scale/(denominator*baseMass);
        return {old15,max(old15,revised16)};
    }
''' + s[end:]
patch('Amount terminal(I density,','Amount terminal(const Indices& index,I density,')
patch('        Amount amount;\n        for(int j=end;', '        Amount amount;\n        I paired=0,ratio=0;\n        for(int j=end;')
patch('payment(old.corner,density,j,sum,old.a,p,q,distinct&&j<last,j==last,\n                            j<last?factor:factor*(run+1));',
'''payment(old,density,j,sum,old.a,p,q,distinct&&j<last,j==last?run+1:1,
                            j<last?factor:factor*(run+1),index,paired,ratio);''')
patch('Amount descend(I density,','Amount descend(Indices& index,I density,')
patch('return terminal(density,','return terminal(index,density,')
patch('result+=descend<R+1>(lift(density,z),','index[R]=z;\n                result+=descend<R+1>(index,lift(density,z),')
patch('return descend<3>(lift(', 'Indices index{t,u,v};\n        return descend<3>(index,lift(')
Path('direct.cpp').write_text(s)
