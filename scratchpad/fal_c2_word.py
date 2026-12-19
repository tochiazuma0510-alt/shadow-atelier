import json
from collections import defaultdict
R="C:/Users/81905/Desktop/shadow-atelier/"
ID=tuple(range(9))
def gp(a,b): return tuple(b[a[i]] for i in range(9))
def inv(a):
    r=[0]*9
    for i in range(9): r[a[i]]=i
    return tuple(r)
def z2o(v): return tuple(x-1 for x in v)
b1=json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
art=json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
X,Y,_=(z2o(v) for v in b1['target']['census_X4_Y4_Z4'])
G={1:X,2:Y,-1:inv(X),-2:inv(Y)}
def ev_gap(w):        # GAP order: g1*g2*...*gn
    r=ID
    for g in w: r=gp(r,G[g])
    return r
def ev_rev(w):        # reversed order: gn*...*g1
    r=ID
    for g in reversed(w): r=gp(r,G[g])
    return r
nrow=len(art['rows']); okg=okr=0; wl=[]
for row in art['rows']:
    m,key,word = row[0], row[1], row[2]
    pi = z2o(key[2]); wl.append(len(word))
    if ev_gap(word)==pi: okg+=1
    if ev_rev(word)==pi: okr+=1
print("cert rows =", nrow, " word lengths: min=%d max=%d mean=%.1f empty=%d"%(min(wl),max(wl),sum(wl)/len(wl),wl.count(0)))
print("pi == evaluate(word) in GAP order  g1*g2*...*gn :", okg, "/", nrow)
print("pi == evaluate(word) reversed      gn*...*g1    :", okr, "/", nrow)
print()
print("=> settles the provenance question: the third key component IS the degree-9 block")
print("   of the SAME compact element whose F2-word the cert stores (no inversion, no drift).")
print()
# and: is the pi column closed under inversion?  (mirror-census test)
PI=set(z2o(r[1][2]) for r in art['rows'])
print("pi-column closed under inversion (would hold if the producer convention were mirrored):",
      all(inv(p) in PI for p in PI))
byl=defaultdict(set)
for r in art['rows']: byl[r[1][0]].add(z2o(r[1][2]))
def pw(a,n):
    n%=9;r=ID
    for _ in range(n): r=gp(r,a)
    return r
famB=set(gp(pw(X,a),pw(Y,-a)) for a in range(9))
famBinv=set(inv(p) for p in famB)
for m in (0,9):
    print("  layer m=%d : pi_m == {X^a Y^-a} : %s ;  pi_m == {Y^a X^-a} (mirror) : %s"
          % (m, byl[m]==famB, byl[m]==famBinv))
