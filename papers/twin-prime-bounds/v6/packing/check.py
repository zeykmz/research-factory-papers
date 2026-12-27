"""Every scale by interval union. Prime exponents are on mesh 1/N."""
from itertools import product
import sys

def diagnostic(N):
    Q=312*N
    def T(a):
        return min((Q+a)//2,Q-3*a//2)
    def covers(loads,J):
        L=2*J-Q
        U=(2*Q-2*J)//3
        intervals=[]
        for x,y,z in loads:
            if y>U:continue
            stop=min(J-y-z,J-L-z)
            if stop<x:continue
            if y>=L:intervals.append((x,stop))
            intervals.append((max(x,J-U-z),stop))
            intervals.append((x,min(stop,x+U-L)))
        end=0
        for l,h in sorted(intervals):
            if l>end:break
            end=max(end,h)
            if 3*end>=Q:return True
        return False
    checks=regional=feasible=extra=outside=exact=0
    for t in range(312,Q//4,312):
        for u in range(312,t,312):
            if 5*u>=Q or t+4*u>=Q:break
            for v in range(312,min(u,Q//8),312):
                s=t+u+v
                lower=max(s+2*v,T(t),T(t+u),T(s),min((5*Q-3*v)//8,Q-2*u),
                          min(T(t+v),Q-2*u),min(T(u+v),Q-2*t))
                if lower>=5*Q//8:continue
                old=min(T(u+v),Q-t-u,(5*Q-3*(t-u))//8)
                f1=min(T(u+v),Q-2*u,(5*Q-3*(t-u))//8)
                f2=min(T(u+v),Q-t-u,(7*Q+6*u)//13)
                pred=max(f1,f2)
                loads=[]
                for role in product(range(3),repeat=3):
                    xyz=[0,0,0]
                    for i,a in zip(role,(t,u,v)):xyz[i]+=a
                    loads.append(xyz)
                levels=set(range(lower+39,5*Q//8+1,39))
                if pred>lower:levels.add(pred)
                for J in levels:
                    ok=covers(loads,J)
                    domain=(3*u>=Q-J and s>Q-J)
                    if (J<=pred and not ok) or (domain and ok and J>pred):
                        raise ArithmeticError((Q,t,u,v,J,pred,ok,domain))
                    checks+=1
                    regional+=domain
                    feasible+=J<=pred
                    extra+=old<J<=pred
                    outside+=ok and J>pred
                    exact+=J==pred
    print('N tests converse_domain feasible_by_formula gains_over_v5 extra_elsewhere exact_endpoints')
    print(N,checks,regional,feasible,extra,outside,exact)
if __name__=='__main__':diagnostic(int(sys.argv[1]) if len(sys.argv)>1 else 240)
