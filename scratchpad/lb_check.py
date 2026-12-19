from itertools import product
from math import gcd

def divisors(m):
    return [d for d in range(1,m+1) if m%d==0]

def primes_of(n):
    ps=[];k=n;d=2
    while d*d<=k:
        if k%d==0:
            ps.append(d)
            while k%d==0: k//=d
        d+=1
    if k>1: ps.append(k)
    return ps

def order(x,m):
    # x tuple in (Z/m)^r
    o=1
    for c in x:
        o = o*m//gcd(o, m//gcd(c,m)) if False else o
    # simpler: order of x = m / gcd(m, gcd(all c))
    g = 0
    for c in x: g = gcd(g,c)
    return m//gcd(m,g)

def in_power(x,m,k):
    # A = (Z/m)^r ; A^k = {k*a} = (kZ/m)^r ; x in A^k iff every coord in kZ/mZ
    return all(c % gcd(k,m) == 0 for c in x)

fails=0; tested=0
for n in [3,5,7,9,15,21,25,27]:
    m=2*n
    ps=primes_of(n)
    for r in [1,2]:
        for x in product(range(m),repeat=r):
            tested+=1
            lhs = (order(x,m)==n)
            rhs = in_power(x,m,2) and all(not in_power(x,m,p) for p in ps)
            if lhs!=rhs:
                fails+=1
                if fails<5: print("MISMATCH",n,r,x,order(x,m))
print("LB-gen model check: tested=%d fails=%d"%(tested,fails))

# order formula: ord(x) = m / max{k | m : x in A^k}
fails2=0;tested2=0
for m in range(2,31):
    for r in [1,2]:
        for x in product(range(m),repeat=r):
            tested2+=1
            ks=[k for k in divisors(m) if in_power(x,m,k)]
            if m//max(ks)!=order(x,m):
                fails2+=1
print("order-formula check: tested=%d fails=%d"%(tested2,fails2))

# ramification indices in Q(zeta_28) and phi values
def phi(n):
    r=n; k=n; d=2
    while d*d<=k:
        if k%d==0:
            while k%d==0: k//=d
            r-=r//d
        d+=1
    if k>1: r-=r//k
    return r
print("phi(28)=",phi(28)," e_2=phi(4)=",phi(4)," e_7=phi(7)=",phi(7))
print("7 | e for no e in {1,2,6}:", all(e%7!=0 for e in [1,2,6]))
print("7 | e*k  <=>  7 | k   for e in {1,2,6}:",
      all(((e*k)%7==0)==(k%7==0) for e in [1,2,6] for k in range(-30,31)))
print("phi(12)=",phi(12)," phi(36)=",phi(36))
# genus of W_n : 2g-2 = -2*(2n) + (2n-1)+(n-1)+(2n-1)
for n in [3,5,7,9]:
    g=((-4*n)+(5*n-3)+2)//2
    print("n=%d deg=%d genus=%d"%(n,2*n,g))
