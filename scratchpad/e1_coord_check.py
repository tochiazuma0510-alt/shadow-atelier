# E1 自然座標の検算(整数演算のみ)。正典 Thm 4.3 (4.12)+(4.18)(4.19)(4.20)。
from math import gcd
def kappa(m):  # ϰ(m) = m+1 (m odd) / -m (m even)
    return m+1 if m%2 else -m

def shadows(n):  # n odd >= 3 ; K_ord = 2n ; 4∤n なので追加条件なし
    X = [m for m in range(2*n) if gcd(2*m+1, 2*n)==1]
    return [(m,k) for m in X for k in range(n)]

def compose(n,a,b):
    (m1,k1),(m2,k2) = a,b
    m = (2*m1*m2+m1+m2) % (2*n)
    u1 = 2*m1+1
    k = (k1+u1*k2) % n
    return (m,k)

def theta(n,s):  # (k, u, eps)
    m,k = s
    return (k % n, (2*m+1) % n, m % 2)

ok=True
for n in [3,5,7,9,11,15,21,25]:
    S = shadows(n)
    # 1) 位数
    assert len(S)==2*n*sum(1 for j in range(1,n+1) if gcd(j,n)==1), n
    # 2) Θ が全単射
    T = {theta(n,s) for s in S}
    assert len(T)==len(S), (n,"theta not injective")
    units = [u for u in range(n) if gcd(u,n)==1]
    assert T == {(k,u,e) for k in range(n) for u in units for e in (0,1)}, (n,"image")
    # 3) 合成が Aff(Z/n)xC2 の積になる
    for a in S:
        for b in S:
            c = compose(n,a,b)
            assert c in set(S), (n,a,b,"not closed")
            k1,u1,e1 = theta(n,a); k2,u2,e2 = theta(n,b)
            pred = ((k1+u1*k2)%n, (u1*u2)%n, (e1+e2)%2)
            if theta(n,c)!=pred:
                ok=False; print("MISMATCH",n,a,b,theta(n,c),pred)
    # 4) 第三成分 ϰ の恒等式 (4.20)
    for (m1,_) in S:
        for (m2,_) in S:
            m = (2*m1*m2+m1+m2)
            lhs = (kappa(m1)+kappa(m2)-2*kappa(m1)*kappa(m2)) % n
            assert lhs == kappa(m % (2*n)) % n, (n,m1,m2,"kappa")
    # 5) reduction が成分ごとか(d|n, d odd>=3)
    for d in range(3,n+1,2):
        if n%d: continue
        for s in S:
            m,k = s
            r = (m % (2*d), k % d)
            assert theta(d,r) == (theta(n,s)[0]%d, theta(n,s)[1]%d, theta(n,s)[2]), (n,d,s)
    print(f"n={n:3d}  |GT|={len(S):5d} = 2n*phi(n)={2*n*len(units):5d}  |X_n|={len(S)//n:3d}=phi(4n)  ALL PASS")
print("OK" if ok else "FAIL")
