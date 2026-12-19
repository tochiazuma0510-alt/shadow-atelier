from math import comb, factorial as F
from fractions import Fraction
def cat(k): return comb(2*k,k)//(k+1)
for (l,t) in [(13,3),(17,3),(19,5),(29,7)]:
    n=l+t; s=n+t-1
    k=min(n//2, s-2*(n//3)); j=(s-k)//2
    while (s-k)%2 or j>n//3 or k>n//2:
        k-=1; j=(s-k)//2
    f2=n-2*k; f3=n-3*j; m=t+f2+f3-1
    val=Fraction(cat(m-1)*F(m), F(t)*F(f2)*F(f3))
    print("l=%d t=%d n=%d (k,j)=(%d,%d) f2=%d f3=%d m=%d (=j-t+1=%d) -> N = %s"%(l,t,n,k,j,f2,f3,m,j-t+1,val))
