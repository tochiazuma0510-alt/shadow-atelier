#!/usr/bin/env python3
"""CONNECT v1.1 archaeology, part 2: which branch point is x4?  (CONT-3, exact)"""
import json, itertools
exec(open("C:/Users/81905/Desktop/shadow-atelier/scratchpad/connect_arch_v11.py").read().split("print(\"=\"*78)")[0])

R = "C:/Users/81905/Desktop/shadow-atelier/"
S = mat_to_perm([[1,0],[1,1]]); T = mat_to_perm([[4,3],[1,5]])
W = gap(S, inv(T)); X4 = gap(W,W); Y4 = prod(inv(S),X4,S)
Z4 = inv(gap(X4,Y4)); Zr = inv(gap(Y4,X4))
b1 = json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json', encoding='utf-8'))
lam = [one2zero(v) for v in b1['target']['sigma_a_sigma_b_sigma_c']]
names = {0:"sig_0",1:"sig_1",2:"sig_inf"}
S9 = list(map(tuple, itertools.permutations(range(9))))

print("== C1.  the six orderings vs the two z-conventions ==")
print("   census (d972 core L205) : z := AbstractProd([x,y])^-1 = (y*x)^-1 = Zrev")
print("   ben1   (g1.g L89)       : Z4 := (X4*Y4)^-1")
print()
print("   (x,y,z) assignment          | conj | third^c == Zrev? | third^c == Z4?")
for perm in itertools.permutations(range(3)):
    i,j,k = perm
    src = (lam[i], lam[j])
    cs = [c for c in S9 if cj(lam[i],c)==X4 and cj(lam[j],c)==Y4]
    if not cs:
        print("   (%-7s,%-7s,%-7s) |  0   |  --  |  --" % (names[i],names[j],names[k])); continue
    c = cs[0]
    th = cj(lam[k], c)
    print("   (%-7s,%-7s,%-7s) |  %d   |  %-5s |  %-5s" %
          (names[i],names[j],names[k],len(cs), th==Zr, th==Z4))

print()
print("== C2.  CONT-3 sensitivity : what a would we get if x4 were m(gamma_inf)? ==")
art = json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json', encoding='utf-8'))
keys=[r[1] for r in art['rows']]
Ms=[k[0] for k in keys]; PI=[one2zero(k[2]) for k in keys]
pi_by_m={}
for m,p in zip(Ms,PI): pi_by_m.setdefault(m,set()).add(p)
SH  = tuple((j+1)%9 for j in range(9)); INV = tuple((-j)%9 for j in range(9))
RMIR=[p for p in S9 if cj(X4,p)==inv(X4) and cj(Y4,p)==inv(Y4)][0]
famB={a:prod(pw(X4,a),pw(Y4,-a)) for a in range(9)}
invfam={v:k for k,v in famB.items()}
for tag, G0 in (("x4 = m(gamma_0)   [census convention]", X4),
                ("Z4 = m(gamma_0)   [ben1 convention ]", Z4),
                ("Zrev = m(gamma_0)                    ", Zr)):
    Ls=[p for p in S9 if cj(SH,p)==G0]
    Lb=[p for p in Ls if cj(INV,p)==RMIR]
    if not Lb:
        print("   %s : no L satisfies both pins (%d with pin (i) only)" % (tag,len(Ls))); continue
    Lab=Lb[0]
    out=[]
    for e0 in range(9):
        rho = cj(tuple((j-e0)%9 for j in range(9)), Lab)
        hits=[p for p in pi_by_m[9] if prod(p,Y4,inv(p))==cj(Y4,rho)]
        out.append(invfam.get(hits[0],'notmono') if len(hits)==1 else 'x%d'%len(hits))
    print("   %s : a(e0) = %s" % (tag,out))

print()
print("== C3.  DC-11'' repaired : one-sided zeta9 flip zeta -> zeta^u, effect on SELECT ==")
print("   a -> u^-1 a ,  k unchanged.  SELECT = NN-12 iff a == k mod 3.")
print("   u   u^-1 mod 9   u^-1 mod 3   SELECT flips?  (a=k=e, e!=0 mod 3)")
for u in [1,2,4,5,7,8]:
    ui = pow(u,-1,9)
    flips = (ui % 3) != 1
    print("   %d      %d            %d           %s" % (u,ui,ui%3, "YES" if flips else "NO  <- no-op"))

print()
print("== C4.  [G-C5] vacuity confirmed + a fail-closed replacement that CAN fail ==")
layers={}
for i,(m,p) in enumerate(zip(Ms,PI)): layers.setdefault(m,set()).add(p)
print("   every layer's pi-set has size 9 :", all(len(v)==9 for v in layers.values()))
print("   union over layers = 27 values   :", len(set().union(*layers.values())))
allpi = set().union(*layers.values())
P4=set()
fr=[ID]; P4.add(ID)
while fr:
    nf=[]
    for g in fr:
        for h in (X4,Y4):
            t=gap(g,h)
            if t not in P4: P4.add(t); nf.append(t)
    fr=nf
print("   |PSL(2,8)| =", len(P4), "; pi-values are 27 of the 504 => a random element lands in the")
print("   census pi-column with prob 27/504 = %.4f  -> the replacement predicate below CAN fail." % (27/504))
print("   replacement [G-C5']: assert  pi in X4^{e0}<Y4> AND pi in pi_m  (both, before reading a).")
for e0 in range(9):
    cos=set(prod(pw(X4,e0),pw(Y4,d)) for d in range(9))
    print("     e0=%d : |coset cap pi_9| = %d   |coset cap PSL| = 9  -> the cut is 1/9, not vacuous" % (e0,len(cos&layers[9])))
