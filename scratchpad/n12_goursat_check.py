# n=12 Goursat 一段の整数検算。正典 Thm 4.3 (4.12)(4.9)・(4.18)(4.19)(4.20)。
# 手計算を機械に確認させる目的のみ(証明はこの数値に依存しない)。
from math import gcd
from itertools import product

def kappa(m): return m+1 if m%2 else -m
def Kord(n): return n if n%2==0 else 2*n          # lcm(n,2)
def n1(n):   return n//2 if n%2==0 else n         # ord(r^2)

def shadows(n):
    """Thm 4.3 (4.12): (m,k), m in X_n, k mod n1; 4|n のときのみ k = kappa(m)/2 mod 2."""
    M = Kord(n); N1 = n1(n)
    X = [m for m in range(M) if gcd(2*m+1, M) == 1]
    out = []
    for m in X:
        for k in range(N1):
            if n % 4 == 0 and (k - kappa(m)//2) % 2 != 0: continue
            out.append((m,k))
    return X, out

def compose(n, a, b):
    (m1,k1),(m2,k2) = a,b
    return ((2*m1*m2+m1+m2) % Kord(n), (k1 + (2*m1+1)*k2) % n1(n))

def red(n, d, s):           # R_{K^(n),K^(d)} : (m,k) -> (m mod K_ord(d), k mod n1(d))
    m,k = s
    return (m % Kord(d), k % n1(d))

def chi4(n, s): return (2*s[0]+1) % 4

def order_profile(n, S):
    prof = {}
    for s in S:
        e, t = 1, s
        while t != (0,0): t = compose(n,t,s); e += 1
        prof[e] = prof.get(e,0)+1
    return dict(sorted(prof.items()))

print("=== (i) 位数(正典 Thm 4.6: 2n0*phi(n0) [a<=1] / n0*phi(n0)*2^(2a-2) [a>=2]) ===")
exp = {12:24, 4:4, 3:12}
S = {}
for n in (12,4,3):
    X, S[n] = shadows(n)
    assert len(S[n]) == exp[n], (n, len(S[n]))
    # 群であること(閉性・単位元・逆元)
    assert all(compose(n,a,b) in set(S[n]) for a in S[n] for b in S[n])
    assert all(compose(n,(0,0),a)==a and compose(n,a,(0,0))==a for a in S[n])
    print(f"  n={n:2d}: |X_n|={len(X):2d}  |GT(K^({n}))|={len(S[n]):2d} (期待 {exp[n]:2d}) OK   位数分布={order_profile(n,S[n])}")

print("=== (ii) R x R : GT(K^(12)) -> GT(K^(4)) x GT(K^(3)) が単射(便 73 (2.7))===")
img = {}
for s in S[12]:
    key = (red(12,4,s), red(12,3,s))
    assert key[0] in set(S[4]) and key[1] in set(S[3]), ("reduction が shadow を外れた", s, key)
    assert key not in img, ("単射でない", s, img.get(key))
    img[key] = s
print(f"  像の相異個数 = {len(img)}/{len(S[12])}  -> 単射 OK")

print("=== (iii) 像 = chi_4 fiber 積(便 73 (2.8))===")
fib = {(a,b) for a in S[4] for b in S[3] if chi4(4,a)==chi4(3,b)}
assert set(img) == fib, ("像 != fiber 積", len(set(img)), len(fib))
print(f"  |T_4 x_chi4 T_3| = {len(fib)} = |T_12| = {len(S[12])}  -> 一致 OK   (4*12/2 = {4*12//2})")

print("=== (iv) chi_4 が両側で全射(共通商 C_2 が退化しない)===")
for n in (4,3,12):
    v = sorted({chi4(n,s) for s in S[n]})
    assert v == [1,3], (n,v)
print("  chi_4(T_4)=chi_4(T_3)=chi_4(T_12)={1,3}=(Z/4)^x  -> 共通商は真に C_2  OK")

print("=== (v) Gal(L_3/Q) = S_3 x C_2 の指数 2 部分群は 3 個(= L_3 の二次部分体は 3 個)===")
G = [(p,e) for p in [(0,1,2),(1,0,2),(2,1,0),(1,2,0),(2,0,1),(0,2,1)] for e in (0,1)]  # S3 x C2
def mul(g,h):
    (p,e),(q,f) = g,h
    return (tuple(p[q[i]] for i in range(3)), (e+f)%2)
idx2 = []
for mask in range(1,1<<12):
    H = [G[i] for i in range(12) if mask>>i & 1]
    if len(H)!=6: continue
    Hs = set(H)
    if ((tuple(range(3)),0) in Hs and all(mul(a,b) in Hs for a in H for b in H)): idx2.append(Hs)
assert len(idx2)==3, len(idx2)
print(f"  指数 2 部分群 = {len(idx2)} 個  -> L_3 の二次部分体はちょうど 3 個  OK")
print("     (最大アーベル部分拡大 = L_3^[G,G], [G,G]=A_3=C_3, 次数 12/3=4 = Q(zeta_12) => 3 個は Q(i),Q(√3),Q(√-3))")

print("=== (vi) 合成体の次数(P-d)(P-e)(P-g)===")
print(f"  [L_4:Q]=4, [L_3:Q]=12, [L_4∩L_3:Q]=[Q(i):Q]=2  =>  [L_4L_3:Q] = 4*12/2 = {4*12//2}")
print(f"  |GT(K^(12))| = {len(S[12])}   ->  一致 => Im(Ih_12) = GT(K^(12))")
print("\nALL CHECKS PASS")
