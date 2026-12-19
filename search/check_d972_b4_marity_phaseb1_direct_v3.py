#!/usr/bin/env python3
"""Helper-disjoint replay checker for the direct PB3 -> GM^20 artifact."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
from collections import deque

ROOT=Path(__file__).resolve().parents[1]
DEFAULT_ARTIFACT=ROOT/"ci"/"out"/"d972_b4_marity_phaseb1_direct_v3.json"
MOD=0b1011
LINES=tuple([(1,i) for i in range(8)]+[(0,1)])
Perm=tuple[int,...]

def comp(a:Perm,b:Perm)->Perm: return tuple(b[a[i]] for i in range(len(a)))
def ident(n:int)->Perm: return tuple(range(n))
def inv(a:Perm)->Perm:
    r=[0]*len(a)
    for i,j in enumerate(a): r[j]=i
    return tuple(r)
def pw(a:Perm,n:int)->Perm:
    if n<0:return pw(inv(a),-n)
    r=ident(len(a))
    while n:
        if n&1:r=comp(r,a)
        a=comp(a,a);n//=2
    return r
def order(a:Perm)->int:
    seen=set(); z=1
    for i in range(len(a)):
        if i not in seen:
            j=i; n=0
            while j not in seen: seen.add(j); j=a[j]; n+=1
            z=math.lcm(z,n)
    return z
def gf_mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&8:a^=MOD
    return v&7
def gf_inv(a): return next(x for x in range(1,8) if gf_mul(a,x)==1)
def mat_perm(m):
    out=[]
    for a,b in LINES:
        x=gf_mul(a,m[0][0])^gf_mul(b,m[1][0]); y=gf_mul(a,m[0][1])^gf_mul(b,m[1][1])
        line=(1,gf_mul(y,gf_inv(x))) if x else (0,1)
        out.append(LINES.index(line))
    return tuple(out)
def shifted(p,off,total): return tuple((off+x if off<=i<off+len(p) else i) for i,x in enumerate(tuple(range(total)))) if False else tuple((off+p[i-off]) if off<=i<off+len(p) else i for i in range(total))
def block_sum(ps):
    out=[]; off=0
    for p in ps:
        out.extend(off+x for x in p); off+=len(p)
    return tuple(out)
def make_gn(n):
    r=tuple((i+1)%n for i in range(n)); s=tuple((-i)%n for i in range(n))
    def tr(p,k): return shifted(p,k*n,3*n)
    x=comp(comp(tr(r,0),tr(s,1)),tr(s,2)); sr=comp(s,r); y=comp(comp(tr(sr,0),tr(r,1)),tr(sr,2))
    return x,y
def eval_word(w,imgs):
    z=ident(len(imgs[0]))
    for k in w:z=comp(z,imgs[abs(k)-1] if k>0 else inv(imgs[-k-1]))
    return z
def direct_blocks(blocks): return block_sum(blocks)
def arrays_equal(a,b): return a==[x+1 for x in b]

def expected():
    gx,gy=make_gn(9)
    s=mat_perm(((1,0),(1,1))); t=mat_perm(((4,3),(1,5))); x= pw(comp(s,inv(t)),2); y=comp(comp(inv(s),x),s)
    xm=block_sum((gx, x)); ym=block_sum((gy,y)); m=(xm,comp(inv(xm),inv(ym)),ym)
    rows=(((),(),(),(1,),(2,),(3,)),((),(1,),(2,),(),(),(3,)),((1,),(),(2,),(),(3,),()),((1,),(2,),(),(3,),(),()))
    dels=[tuple(eval_word(w,m) for w in row) for row in rows]
    cofaces=(((1,),(2,),(4,)),((4,),(5,),(6,)),((2,4),(3,5),(6,)),((1,2),(3,),(5,6)),((1,),(2,3),(4,5)))
    blocks=[]; ids=[]
    for k,cf in enumerate(cofaces,1):
        for i,row in enumerate(dels,1):
            b=tuple(eval_word(w, row) for w in cf)
            blocks.append(b)
            if b==m:ids.append([k,i])
    gens=[direct_blocks(tuple(b[j] for b in blocks)) for j in range(3)]
    center=eval_word((1,2,3),gens)
    full=__import__("sympy.combinatorics",fromlist=["Permutation","PermutationGroup"])
    P=full.Permutation; G=full.PermutationGroup
    qorder=int(G(*[P([v for v in x],size=720) for x in gens]).order())
    f2order=int(G(P([v for v in gens[0]],size=720),P([v for v in gens[2]],size=720)).order())
    co=order(center)
    return {"generator_arrays":[[x+1 for x in g] for g in gens],"center_image":[x+1 for x in center],"center_order":co,"N_ord":math.lcm(order(gens[0]),order(gens[2]),co),"identity_coordinates":ids,"target_marking":["X","X^-1Y^-1","Y"],"central_split":{"status":"CONDITIONAL_SPLIT_NUMERIC_GATE" if qorder==1469664*18 and f2order==1469664 and co==18 else "NOT_ESTABLISHED","required_quotient_order":1469664*18,"required_F2_order":1469664,"required_center_order":18}}

def validate(o,source="artifact"):
    if not isinstance(o,dict) or o.get("schema")!="d972-b4-marity-phaseb1-direct/v3": raise AssertionError(f"{source}: schema")
    if o.get("status")!="DIRECT_20_BLOCK_TYPED" or o.get("degree")!=720 or o.get("block_count")!=20 or o.get("block_degree")!=36: raise AssertionError(f"{source}: shape")
    if o.get("source_marking")!=["x12","x13","x23"] or o.get("target_marking")!=["X","X^-1Y^-1","Y"] or o.get("pb3_index")!=6 or o.get("pb4_index")!=24: raise AssertionError(f"{source}: marking")
    if o.get("gentle_fiber_gate")!={"status":"BLOCKED_MISSING_TYPED_B3_EXTENSION","expected_targets":972,"enumerated":False}: raise AssertionError(f"{source}: fiber gate")
    e=expected()
    if o.get("generator_arrays")!=e["generator_arrays"]: raise AssertionError(f"{source}: independent generator replay")
    if o.get("center_image")!=e["center_image"] or o.get("center",{}).get("image")!=e["center_image"]: raise AssertionError(f"{source}: center replay")
    if o.get("center",{}).get("order")!=e["center_order"] or o.get("center_order",e["center_order"])!=e["center_order"]: raise AssertionError(f"{source}: center order")
    if o.get("N_ord")!=e["N_ord"]: raise AssertionError(f"{source}: N_ord")
    if o.get("identity_coordinates")!=e["identity_coordinates"]: raise AssertionError(f"{source}: identity coordinate")
    try:
        from sympy.combinatorics import Permutation, PermutationGroup
        def go(xs): return int(PermutationGroup(*[Permutation([v-1 for v in x], size=720) for x in xs]).order())
        full_order=go(o["generator_arrays"])
        f2_order=go([o["generator_arrays"][0],o["generator_arrays"][2]])
    except Exception as exc:
        raise AssertionError(f"{source}: independent Schreier-Sims unavailable/failed: {exc}")
    if o.get("N3_quotient_order")!=full_order or o.get("N3_F2_image_order")!=f2_order: raise AssertionError(f"{source}: quotient/F2 order replay")
    if full_order%1469664 or o.get("M_over_N3_ratio")!=full_order//1469664: raise AssertionError(f"{source}: ratio replay")
    if o.get("central_split")!={"status":"CONDITIONAL_SPLIT_NUMERIC_GATE" if full_order==1469664*18 and f2_order==1469664 and e["center_order"]==18 else "NOT_ESTABLISHED","required_quotient_order":1469664*18,"required_F2_order":1469664,"required_center_order":18}: raise AssertionError(f"{source}: central split gate")
    labels=o.get("coface_labels",{});
    if labels.get("paper")!=[["x12","x23","x13"],["x23","x34","x24"],["x13*x23","x34","x14*x24"],["x12*x13","x24*x34","x14"],["x12","x23*x24","x13*x14"]] or labels.get("canonical")!=[["x12","x13","x23"],["x23","x24","x34"],["x13*x23","x14*x24","x34"],["x12*x13","x14","x24*x34"],["x12","x13*x14","x23*x24"]]: raise AssertionError(f"{source}: labels")

def selftest():
    e=expected()
    from sympy.combinatorics import Permutation, PermutationGroup
    def go(xs): return int(PermutationGroup(*[Permutation([v-1 for v in x], size=720) for x in xs]).order())
    full=go(e["generator_arrays"]); f2=go([e["generator_arrays"][0],e["generator_arrays"][2]])
    o={"schema":"d972-b4-marity-phaseb1-direct/v3","status":"DIRECT_20_BLOCK_TYPED","degree":720,"block_count":20,"block_degree":36,"source_marking":["x12","x13","x23"],"target_marking":["X","X^-1Y^-1","Y"],"pb3_index":6,"pb4_index":24,"generator_arrays":e["generator_arrays"],"center_image":e["center_image"],"center_order":e["center_order"],"N_ord":e["N_ord"],"identity_coordinates":e["identity_coordinates"],"N3_quotient_order":full,"N3_F2_image_order":f2,"M_over_N3_ratio":full//1469664,"central_split":{"status":"CONDITIONAL_SPLIT_NUMERIC_GATE" if full==1469664*18 and f2==1469664 and e["center_order"]==18 else "NOT_ESTABLISHED","required_quotient_order":1469664*18,"required_F2_order":1469664,"required_center_order":18},"center":{"image":e["center_image"],"order":e["center_order"]},"coface_labels":{"paper":[["x12","x23","x13"],["x23","x34","x24"],["x13*x23","x34","x14*x24"],["x12*x13","x24*x34","x14"],["x12","x23*x24","x13*x14"]],"canonical":[["x12","x13","x23"],["x23","x24","x34"],["x13*x23","x14*x24","x34"],["x12*x13","x14","x24*x34"],["x12","x13*x14","x23*x24"]]},"gentle_fiber_gate":{"status":"BLOCKED_MISSING_TYPED_B3_EXTENSION","expected_targets":972,"enumerated":False}}
    validate(o,"selftest"); print("D972_B4_MARITY_PHASEB1_DIRECT_V3_SELFTEST_PASS")
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--selftest",action="store_true");ap.add_argument("--check",type=Path,default=DEFAULT_ARTIFACT);a=ap.parse_args()
    if a.selftest:selftest()
    else:validate(json.loads(a.check.read_text(encoding="utf-8")),str(a.check));print("D972_B4_MARITY_PHASEB1_DIRECT_V3_CHECK_PASS",a.check)
if __name__=="__main__":main()
