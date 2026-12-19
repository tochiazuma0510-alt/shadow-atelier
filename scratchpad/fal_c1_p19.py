#!/usr/bin/env python3
"""A6 continued: nail the mod-19 degree patterns with a third method, and audit the
ben6 example_primes ledger anomaly for t0=5 (UC-6)."""
import json, itertools as it
R = "C:/Users/81905/Desktop/shadow-atelier/"
b6 = json.load(open(R+'search/certs/pilot2_ben6_final_v1_20260829.json', encoding='utf-8'))
mods = b6['part_CONN1']['reduced_monic_models']
fc   = b6['part_CONN1']['frobenius_census']
p = 19

def berlekamp_r(asc, q):
    n = len(asc)-1
    def red(r):
        for d in range(len(r)-1, n-1, -1):
            c = r[d] % q
            if c:
                r[d] = 0
                for j in range(n): r[d-n+j] = (r[d-n+j]-c*asc[j]) % q
        return [x % q for x in r[:n]]
    def mul(a,b):
        r=[0]*(2*n-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
        return red(r)
    cols=[]
    for i in range(n):
        base=[0]*n; base[i]=1
        acc=[0]*n; acc[0]=1; b=base[:]; e=q
        while e:
            if e&1: acc=mul(acc,b)
            b=mul(b,b); e>>=1
        cols.append(acc)
    M=[[(cols[j][i]-(1 if i==j else 0))%q for j in range(n)] for i in range(n)]
    rank=0
    for col in range(n):
        piv=next((r for r in range(rank,n) if M[r][col]%q),None)
        if piv is None: continue
        M[rank],M[piv]=M[piv],M[rank]
        ivp=pow(M[rank][col],q-2,q); M[rank]=[x*ivp%q for x in M[rank]]
        for r in range(n):
            if r!=rank and M[r][col]%q:
                f=M[r][col]; M[r]=[(M[r][c]-f*M[rank][c])%q for c in range(n)]
        rank+=1
    return n-rank

def roots_ext(asc, q, d):
    """count roots of monic asc in F_{q^d}; F_{q^d} = F_q[u]/(u^d - sum mp_j u^j)."""
    if d==1:
        return sum(1 for a in range(q) if sum(c*pow(a,i,q) for i,c in enumerate(asc))%q==0)
    mp=None
    for tail in it.product(range(q), repeat=d):
        if all((pow(a,d,q) - sum(tail[i]*pow(a,i,q) for i in range(d)))%q!=0 for a in range(q)):
            mp=list(tail); break
    assert mp is not None
    def mul(a,b):
        r=[0]*(2*d-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
        for e in range(len(r)-1,d-1,-1):
            c=r[e]%q
            if c:
                r[e]=0
                for j in range(d): r[e-d+j]=(r[e-d+j]+c*mp[j])%q
        return [x%q for x in r[:d]]
    cnt=0
    for vec in it.product(range(q),repeat=d):
        acc=[0]*d
        for c in reversed(asc):
            acc=mul(acc,list(vec)); acc[0]=(acc[0]+c)%q
        if acc==[0]*d: cnt+=1
    return cnt

print("== degree pattern mod 19: Berlekamp rank + brute-force root counts (no gcd, no DDF, no sympy) ==")
for t0 in ['3','4','5','7','1/5']:
    co  = mods[t0]['primitive_coeffs_desc']
    asc = [c % p for c in reversed(co)]
    iv  = pow(asc[-1], p-2, p); asc=[c*iv%p for c in asc]
    r   = berlekamp_r(asc,p)
    n1,n2,n3 = roots_ext(asc,p,1), roots_ext(asc,p,2), roots_ext(asc,p,3)
    d1 = n1; d2 = (n2-n1)//2; d3 = (n3-n1)//3
    rest = 9 - d1 - 2*d2 - 3*d3
    tag = "[9]" if (r==1 and d1==0) else ("[7,1,1]" if (r==3 and d1==2 and d2==0 and d3==0 and rest==7) else "?")
    print("  t0=%-4s  r=%d  roots F19=%d F19^2=%d F19^3=%d  =>  #deg1=%d #deg2=%d #deg3=%d  remaining=%d  => %s"
          % (t0,r,n1,n2,n3,d1,d2,d3,rest,tag))

print("\n== ben6 ledger audit (UC-6): why is 19 missing from t0=5's psl_only list? ==")
for t0 in ['5','1/5']:
    e=fc[t0]
    gp=e.get('good_primes')
    print("\n t0=%s : good_primes type=%s" % (t0, type(gp).__name__))
    if isinstance(gp,list):
        print("   len=%d  first 12=%s   19 in good_primes: %s" % (len(gp),gp[:12],19 in gp))
    else:
        print("   good_primes =", gp)
    print("   prime_bound =", e.get('prime_bound'))
    print("   n_psl_only=%s n_outside_only=%s n_ambiguous=%s n_alien=%s alien=%s" %
          (e.get('n_psl_only'),e.get('n_outside_only'),e.get('n_ambiguous'),e.get('n_alien'),e.get('alien_primes')))
    print("   observed_patterns =", json.dumps(e.get('observed_patterns'))[:400])
    print("   CONN2_unambiguous_primes =", str(e.get('CONN2_unambiguous_primes'))[:200])
    print("   CONN2_consistent =", e.get('CONN2_consistent'), " violations =", e.get('CONN2_violations'))
    print("   psl_only[:6] =", e['example_primes_psl_only'][:6])
print("\n t0=5 vs t0=1/5 psl_only lists identical after dropping 19 :",
      fc['5']['example_primes_psl_only'][:14] == fc['1/5']['example_primes_psl_only'][1:15])
print(" t0=5 vs t0=1/5 outside_only lists identical :",
      fc['5']['example_primes_outside_only'] == fc['1/5']['example_primes_outside_only'])
