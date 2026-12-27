"""Finite diagnostic. Test every scale exactly by a union of assignment intervals."""
from itertools import product
import sys

def diagnostic(n):
    # Prime exponents have denominator n and levels 8n.
    # A third subdivision keeps a=1/3 and all scale endpoints integral.
    unit = 24*n
    def T(x):
        return min((unit+x)//2,unit-3*x//2)
    def possible(choices,J):
        pieces=[]
        for x,y,z in choices:
            # Group two is filled. Group three has capacity J-a-y.
            if 2*J-y<=unit and 2*J+3*y<=2*unit:
                pieces.append((x,J-y-z))
            # Group three is filled. Group two has capacity J-a-z.
            # The tests are J+a+z<=1 and 5J-3a-3z<=2.
            pieces.append((max(x,(5*J-2*unit)//3-z),min(J-y-z,unit-J-z)))
        end=0
        for i,j in sorted(pieces):
            if i>end:
                return False
            end=max(end,j)
            if 3*end>=unit:
                return True
        return False
    counts=[0,0,0,0]
    for t in range(24,unit//4,24):
        for u in range(24,t,24):
            if 5*u>=unit or t+4*u>=unit:
                break
            for v in range(24,min(u,unit//8),24):
                floor=max(t+u+3*v,T(t),T(t+u),T(t+u+v),
                          min((5*unit-3*v)//8,unit-2*u),
                          min(T(t+v),unit-2*u),min(T(u+v),unit-2*t))
                if floor>=5*unit//8+3:
                    continue
                cap=min(T(u+v),unit-t-u,(5*unit-3*(t-u))//8)
                choices=[]
                for assignment in product(range(3),repeat=3):
                    xyz=[0]*3
                    for i,size in zip(assignment,(t,u,v)):
                        xyz[i]+=size
                    choices.append(xyz)
                counts[0]+=1
                for J in range(floor+3,5*unit//8+4,3):
                    expected=J<=cap
                    got=possible(choices,J)
                    if got!=expected:
                        raise ArithmeticError((unit,t,u,v,J,floor,cap,expected,got))
                    counts[1]+=1
                    counts[2]+=got
                    counts[3]+=J==cap
    print('denominator, triples, tested levels, feasible, exact upper endpoints')
    print(n,*counts)

if __name__=='__main__':
    diagnostic(int(sys.argv[1]) if len(sys.argv)>1 else 160)
