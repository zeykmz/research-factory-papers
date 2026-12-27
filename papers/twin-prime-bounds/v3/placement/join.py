"""Exact lower sum for the three-prime union of placements."""
import sys

def gain(N):
    assert N % 1000==0 and 1000<=N<=80000
    # All levels are scaled by 8*N. Keep .180<=u<t<.200 and t+4u>=.980.
    mass=hits=0
    for i in range(180*N//1000,N//5):
        for j in range(180*N//1000,i+1):
            if i+4*j<98*N//100: continue
            for k in range(N//50, N//8):
                assert k+1<j
                # 8N times the upper and lower new levels.
                lo=min(4*(N+i+k),8*N-12*(i+k+2),8*N-16*(j+1))
                hi=min(4*(N+i+k+2),8*N-12*(i+k),8*N-16*j)
                lo=max(lo,min(4*(N+j+k),8*N-12*(j+k+2),8*N-16*(i+1)))
                hi=max(hi,min(4*(N+j+k+2),8*N-12*(j+k),8*N-16*i))
                old=max(4*(N+i+1),min(5*N-3*k,8*N-16*j))
                D=lo-max(old,8*(i+j+3*k+5))
                if D<=0:continue
                # s_new <= A/B, and A/B <= 4 on retained boxes.
                A=hi-8*(i+j+k)
                B=8*k
                if A>4*B:continue
                assert A>2*B
                # f'(A/B) >= 2/s^2 [s/(s-1)-2z-2z^3/(3(1-z^2))], z=1-2/s
                # Numerator of bracket on denominator 6 A B (A-B).
                Z=A-2*B
                M=6*A*A*B-12*Z*B*(A-B)-Z**3
                assert M>0
                num=10**18*N*D*B*M
                den=7*(i+1)*(j+1)*(k+1)**3*8*3*A**3*(A-B)*(1+(i==j))
                mass+=num//den
                hits+=1
    return hits,mass

if __name__=='__main__':
    for a in sys.argv[1:] or ['5000','10000']:
        N=int(a)
        print(N,*gain(N),flush=True)
