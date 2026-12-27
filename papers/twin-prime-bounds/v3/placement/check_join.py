"""Second evaluation with actual corners and rational differentiation."""
from fractions import Fraction as Q
from pathlib import Path

def check(N):
    U=8*N
    def T(x):return min(4*(N+x),U-12*x)
    def F(x,y,z):
        levels=[T(x),T(x+y),T(x+y+z),min(5*N-3*z,U-16*y)]
        for a,b in ((x,y),(y,x)):
            t=T(a+z)
            if t>8*(a+z+2*b):levels.append(t)
        return max(levels)
    def G(x,y,z):return max(min(T(x+z),U-16*y),min(T(y+z),U-16*x))
    number=total=0
    for j in range(N*195//1000,N//5):
        for i in range(max(j,196*N//1000,98*N//100-4*j),N//5):
            for k in range(40*N//1000,74*N//1000):
                p=max(F(i,j,k),F(i+1,j,k))
                # On this domain T(t+v) and T(u+v) have a maximum at .25.
                def range_of_option(b,c):
                    low=min(T(b+k),T(b+k+2),U-16*(c+1))
                    high=max(T(b+k),T(b+k+1),T(b+k+2))
                    return low,min(high,U-16*c)
                low,high=map(max,zip(range_of_option(i,j),range_of_option(j,i)))
                p=max(p,8*(i+j+3*k+5))
                if low<=p:continue
                s=Q(high-8*(i+j+k),8*k)
                if s>4:continue
                assert s>2
                z=1-2/s
                derivative=2*(s/(s-1)-2*z-Q(2,3)*z**3/(1-z*z))/s**2
                increment=Q(low-p,8*(k+1))
                volume=Q(1,N**3*(2 if i==j else 1))
                lower=derivative*increment*volume*N**4/(7*(i+1)*(j+1)*(k+1)**2)
                total+=int(lower*10**18)
                number+=1
    return number,total
if __name__=='__main__':
    for row in Path(__file__).with_name('join.txt').read_text().splitlines():
        n,c,t=map(int,row.split())
        assert check(n)==(c,t),n
        print('matched',n,c,t,flush=True)
