# 定理 MIX-4 の群論側(便 73 (2.10))を n = 4*n0, n0 = 3,5,7,9,11,15 で確認。
# 算術側(L の交差)は紙上。ここは (2.10) の族的成立と位数式のみ。K^(5) の封印量には触れない
# (触れているのは GT(K^(5)) の位数 = 正典 Thm 4.6 の公開値のみ)。
from math import gcd
def kappa(m): return m+1 if m%2 else -m
def Kord(n): return n if n%2==0 else 2*n
def n1(n):   return n//2 if n%2==0 else n
def phi(n):  return sum(1 for j in range(1,n+1) if gcd(j,n)==1)
def shadows(n):
    M,N1 = Kord(n), n1(n)
    return [(m,k) for m in range(M) if gcd(2*m+1,M)==1
            for k in range(N1) if not (n%4==0 and (k-kappa(m)//2)%2)]
def red(d,s): return (s[0]%Kord(d), s[1]%n1(d))
def chi4(s):  return (2*s[0]+1)%4

print(f"{'n0':>3} {'n=4n0':>6} {'|GT(K^n0)|':>11} {'|GT(K^4)|':>10} {'|GT(K^n)|':>10} {'Thm4.6':>8} {'RxR単射':>8} {'=chi4積':>8}")
allok=True
S4 = shadows(4)
for n0 in (3,5,7,9,11,15):
    n = 4*n0
    Sn, Sn0 = shadows(n), shadows(n0)
    thm46 = n0*phi(n0)*4                      # n0*phi(n0)*2^(2a-2), a=2
    inj = {}
    ok_inj = True
    for s in Sn:
        key = (red(4,s), red(n0,s))
        if key[0] not in set(S4) or key[1] not in set(Sn0): ok_inj=False; break
        if key in inj: ok_inj=False; break
        inj[key]=s
    fib = {(a,b) for a in S4 for b in Sn0 if chi4(a)==chi4(b)}
    ok_fib = (set(inj)==fib)
    ok = (len(Sn)==thm46) and (len(Sn0)==2*n0*phi(n0)) and ok_inj and ok_fib \
         and (len(S4)*len(Sn0)//2 == len(Sn))
    allok &= ok
    print(f"{n0:>3} {n:>6} {len(Sn0):>11} {len(S4):>10} {len(Sn):>10} {thm46:>8} {str(ok_inj):>8} {str(ok_fib):>8}")
print()
print("  各行で |GT(K^4)|*|GT(K^n0)|/2 = |GT(K^n)| = n0*phi(n0)*4 を確認済")
print("  => 便 73 (2.10) の群論側は n0 = 3,5,7,9,11,15 で実データ一致")
print("\nALL PASS" if allok else "\nFAIL")
