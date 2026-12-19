#!/usr/bin/env python3
# fal_p2_aut_v1.py -- FALSIFIER: geometric automorphisms of the 6 members of the
# [9,9,9] passport, computed from the *representative-independent* characterisation
# (NOT from the cycle type of an arbitrary `Relabel` conjugator).
#
# Setup.  Delta(9,9,9) = ker( Delta(3,3,9) --chi--> C3 ),  chi(u)=1, chi(v)=-1.
#   elliptic generators of the kernel:  d0 = w, d1 = u w u^-1, d2 = u^2 w u^-2
#   and d0 d1 d2 = (wu)^3 = v^-3 = 1.                      (derivation in report)
#   => an order-3 automorphism h_mu of X exists iff there is g in S9 with
#         x^g = y,  y^g = z,  z^g = x            (then g^3 = 1 automatically,
#      because g^3 centralises <x,y,z> = G and C_{S9}(G) = 1), and g is UNIQUE.
#   The quotient orbifold Y = X/<h_mu> is a degree-9 cover of the (3,3,9) orbifold
#   with pi(u) = g^-1 and pi(v) = pi(u^-1 w^-1) = g . x^-1 ;  the fixed points of
#   h_mu on X are exactly the order-3 elliptic points of Y:
#         F3 = #Fix(pi(u)) + #Fix(pi(v)).
#
# Similarly Delta(9,9,9) = ker( Delta(2,9,18) -> C2 ) gives, for the involution
# tau that fixes one branch point and swaps the other two:
#   (d0,d1,d2) = (t, r^2, s t s)  with  d0 d1 d2 = 1  =>  z = x^S, S^2 = 1.
#   So the involution swapping the branch points carrying x and z is the UNIQUE
#   S with x^S = z (and then S^2 = 1 automatically).  Its fixed points on X:
#         Ftau = #Fix(S) + 1        (the +1 = the single point over the FIXED
#                                    branch point, whose monodromy is a 9-cycle).
import os, itertools
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)

ID9 = tuple(range(9))
def mul(a,b): return tuple(b[a[i]] for i in range(len(a)))
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def conj(a,g):
    gi=inv(g); return tuple(g[a[gi[i]]] for i in range(len(a)))
def order(a):
    idd=tuple(range(len(a))); n,x=1,a
    while x!=idd: x=mul(x,a); n+=1
    return n
def ctype(a):
    n=len(a); seen=[False]*n; ct=[]
    for i in range(n):
        if seen[i]: continue
        L=0;j=i
        while not seen[j]: seen[j]=True; j=a[j]; L+=1
        ct.append(L)
    return tuple(sorted(ct,reverse=True))
def cyc(a):
    n=len(a); seen=[False]*n; out=""
    for i in range(n):
        if seen[i] or a[i]==i: seen[i]=True; continue
        c=[];j=i
        while not seen[j]: seen[j]=True; c.append(j+1); j=a[j]
        out+="("+",".join(map(str,c))+")"
    return out or "()"
def nfix(a): return sum(1 for i in range(len(a)) if a[i]==i)
def simconj(t,u,n=9):
    """all g in S_n with t^g = u   (t transitive; propagation)"""
    res=[]
    for a in range(n):
        g=[None]*n; g[0]=a; fr=[0]; ok=True
        while fr and ok:
            nf=[]
            for xx in fr:
                for k in range(len(t)):
                    yy=t[k][xx]; gy=u[k][g[xx]]
                    if g[yy] is None: g[yy]=gy; nf.append(yy)
                    elif g[yy]!=gy: ok=False;break
                if not ok: break
            fr=nf
        if ok and None not in g and len(set(g))==n:
            gt=tuple(g)
            if tuple(conj(v,gt) for v in t)==u: res.append(gt)
    return res

# ---- the six passport members, in workshop order (x,y,z), xyz = id ---------
# transcribed from the parse in fal_p2_group_v1.py (image lists, 1-based)
raw_members = [
 ([8,3,7,1,6,2,4,9,5],[5,3,6,2,8,7,1,9,4],[9,3,4,6,8,1,2,7,5]),
 ([8,3,7,1,6,2,4,9,5],[3,4,8,9,2,1,5,7,6],[2,9,5,8,4,7,1,6,3]),
 ([8,3,7,1,6,2,4,9,5],[9,3,4,6,8,1,2,7,5],[3,4,7,8,1,9,2,6,5]),
 ([8,3,7,1,6,2,4,9,5],[3,5,6,9,1,4,8,2,7],[6,3,8,9,4,2,1,5,7]),
 ([8,3,7,1,6,2,4,9,5],[5,3,7,8,4,1,9,2,6],[5,9,8,3,7,1,2,6,4]),
 ([8,3,7,1,6,2,4,9,5],[2,3,7,9,8,4,5,6,1],[6,8,1,3,4,7,2,9,5]),
]
members = [tuple(tuple(v-1 for v in p) for p in m) for m in raw_members]
dbw = [(m[2],m[1],m[0]) for m in members]     # workshop order x*y*z = id
for i,t in enumerate(dbw):
    assert mul(mul(t[0],t[1]),t[2]) == ID9, i

say("### order-3 symmetry (h_mu) and X/C3 --------------------------------")
say("member | exists | g (=h_mu on the fibre) | ctype | Fix(pi u) | Fix(pi v) | F3 | g(X/C3)")
for i,(x,y,z) in enumerate(dbw):
    sol = simconj((x,y,z),(y,z,x))     # g with x^g=y, y^g=z, z^g=x
    if not sol:
        say("member",i+1,"| NO order-3 automorphism"); continue
    g = sol[0]
    assert order(g)==3, order(g)
    piu = inv(g); piv = mul(g, inv(x))
    F3 = nfix(piu)+nfix(piv)
    gq = (6-F3)/3.0
    say("member",i+1,"| yes | g =",cyc(g),"| ctype",ctype(g),
        "| pi(u)fix",nfix(piu),"| pi(v)fix",nfix(piv),
        "| F3 =",F3,"| g(X/C3) =",gq, "| n_sol",len(sol),
        "| pi(v) ctype",ctype(piv))

say("")
say("### involutions and X/C2 --------------------------------------------")
say("member | pair swapped | S | order | ctype | Fix(S) | Ftau | g(X/C2)")
for i,(x,y,z) in enumerate(dbw):
    for nm,(p,q,r) in (("x<->y (fix branch of z)",(0,1,2)),
                       ("x<->z (fix branch of y)",(0,2,1)),
                       ("y<->z (fix branch of x)",(1,2,0))):
        t = (x,y,z)
        a,b = t[p],t[q]
        sol = simconj((a,b,t[r]),(b,a,)+ (None,) ) if False else None
        # characterisation: S with a^S = b and b^S = a  (2-element simultaneous
        # conjugacy; <a,b> = G is transitive so propagation applies)
        sol = simconj((a,b),(b,a))
        if not sol:
            say("member",i+1,"|",nm,"| NONE"); continue
        S = sol[0]
        Ftau = nfix(S)+1
        gq = (10-Ftau)/4.0
        say("member",i+1,"|",nm,"| S =",cyc(S),"| order",order(S),"| ctype",ctype(S),
            "| Fix(S)",nfix(S),"| Ftau",Ftau,"| g(X/C2)",gq,"| n_sol",len(sol))

say("")
say("### cross-check: the spec's `Relabel`-conjugator vs the geometric one ---")
def relabel(t,p):
    a,b=t[p[0]],t[p[1]]; return (a,b,inv(mul(a,b)))
S3=list(itertools.permutations(range(3)))
t=dbw[1]
for p in S3:
    cc=simconj(relabel(t,p),t)
    if cc:
        say("member2 relabel",p,"-> Relabel-conjugator",cyc(cc[0]),
            "order",order(cc[0]),"ctype",ctype(cc[0]))
    else:
        say("member2 relabel",p,"-> none")

# --------------------------------------------------------------------------
say("")
say("### CAL-B: KMSV Example 5.27 (printed p.50), independent check --------")
# printed triple, cycle notation, degree 7
def frm_cycles(cycles, n):
    p=list(range(n))
    for c in cycles:
        for k in range(len(c)):
            p[c[k]-1]=c[(k+1)%len(c)]-1
    return tuple(p)
s0=frm_cycles([[1,2,3,4,5,6,7]],7)
s1=frm_cycles([[1,6,2,5,7,3,4]],7)
si=frm_cycles([[1,5,3,6,2,4,7]],7)
say("KMSV527 rel sigma_inf*sigma_1*sigma_0 == id (L->R):", mul(mul(si,s1),s0)==tuple(range(7)))
say("KMSV527 rel sigma_0*sigma_1*sigma_inf == id (L->R):", mul(mul(s0,s1),si)==tuple(range(7)))
def closure(gens,n):
    idd=tuple(range(n)); S={idd}; fr=[idd]
    while fr:
        nf=[]
        for a in fr:
            for g in gens:
                b=mul(a,g)
                if b not in S: S.add(b); nf.append(b)
        fr=nf
    return S
H=closure([s0,s1],7)
say("KMSV527 |G| =",len(H),"orders",[order(s0),order(s1),order(si)],
    "ctypes",[ctype(s0),ctype(s1),ctype(si)])
S7=list(itertools.permutations(range(7)))
NH=[g for g in S7 if conj(s0,g) in H and conj(s1,g) in H]
CH=[g for g in S7 if conj(s0,g)==s0 and conj(s1,g)==s1]
say("KMSV527 N_S7(G) =",len(NH)," C_S7(G) =",len(CH))
e7=[a for a in H if order(a)==7]
Hl=list(H); cls7=[]; seen=set()
for a in e7:
    if a in seen: continue
    o=set(conj(a,g) for g in Hl); seen|=o; cls7.append(o)
say("KMSV527 n_classes_order7 =",len(cls7),"sizes",[len(c) for c in cls7])
lab7={}
r0=e7[0]; refs=[r0]
p=mul(r0,mul(r0,r0))   # r0^3
refs.append(p)
for i,r in enumerate(refs):
    for c in cls7:
        if r in c:
            for zz in c: lab7[zz]=i+1
good7=[]
set7=set(e7)
for a in e7:
    for b in e7:
        c=mul(a,b)
        if c in set7 and len(closure([a,b],7))==168: good7.append((a,b,inv(c)))
say("KMSV527 n_generating_triples =",len(good7))
rp7={}
for t7 in good7: rp7.setdefault(tuple(lab7[v] for v in t7),[]).append(t7)
say("KMSV527 refined passports",sorted(rp7),"counts",[len(rp7[k]) for k in sorted(rp7)])
# dessins = N_S7(G)-orbits
assigned={}; nd=0
for t7 in good7:
    if t7 in assigned: continue
    o=set(tuple(conj(v,g) for v in t7) for g in NH)
    for u in o: assigned[u]=nd
    nd+=1
say("KMSV527 n_dessins =",nd)
say("KMSV527 powermap n=3 on the 2 classes:",
    [lab7[mul(refs[i],mul(refs[i],refs[i]))] for i in range(2)])
say("KMSV527 printed triple's refined passport:",tuple(lab7[v] for v in (s0,s1,si)))

open(os.path.join(ROOT,"scratchpad","fal_p2_aut_v1_out.txt"),"w",
     encoding="ascii",errors="replace").write("\n".join(OUT)+"\n")
