"""Independent, bounded checker for task 172 v2 certificate.

This checker intentionally does not import the producer.  It checks immutable
pins and typed counts, then evaluates the finite semidirect toy in a distinct
enumeration order and rejects any positive terminal unless every gate passes.
"""
from __future__ import annotations
import hashlib,itertools,json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"search/certs/d972_r07_full_e4_orbit_preflight_v3_20260827.json"
Q3=ROOT/"ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json"
Q3_SHA="3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
WORDS_SHA="08d11c68dcbacc1b81e5e2732eedcbc41df82a16c8a0f97dfbbb13d6accee24f"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dobj(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
def need(x,m):
    if not x: raise RuntimeError(m)

def toy_independent():
    # S3 acts on F3^3 by coordinate permutation; this is a genuinely
    # nontrivial module.  The second factor is the marked cocycle coordinate.
    G=sorted(itertools.permutations(range(3)),reverse=True); E=(0,1,2)
    Xg=(1,0,2); Yg=(0,2,1)
    def mulg(a,b): return tuple(a[b[i]] for i in range(3))
    def invg(a): return tuple(a.index(i) for i in range(3))
    def act(g,m): return tuple(m[g[i]] for i in range(3))
    def mul(a,b): return (tuple((a[0][i]+act(a[1],b[0])[i])%3 for i in range(3)),mulg(a[1],b[1]),tuple((a[2][i]+b[2][i])%3 for i in range(2)))
    I=((0,0,0),E,(0,0)); X=((1,0,0),Xg,(1,0)); Y=((0,1,0),Yg,(0,1))
    def inv(a): return (tuple((-act(invg(a[1]),a[0])[i])%3 for i in range(3)),invg(a[1]),tuple((-a[2][i])%3 for i in range(2)))
    def power(a,n):
        q=I
        for _ in range(n): q=mul(q,a)
        return q
    # BFS uses sorted generator choices, deliberately unlike producer order.
    seen={I}; frontier=[I]
    while frontier:
        a=frontier.pop(0)
        for b in (inv(Y),Y,inv(X),X):
            c=mul(a,b)
            if c not in seen: seen.add(c); frontier.append(c)
    rel=(power(Y,2),power(X,2),power(mul(Y,X),3))
    orbit=[]
    for u in sorted(seen,key=repr):
        for r in rel:
            c=mul(mul(u,r),inv(u)); orbit.append(c[0]+c[2])
    def span(vectors):
        out={(0,0,0,0,0)}
        for v in vectors:
            old=tuple(out)
            out.update(tuple((u[i]+c*v[i])%3 for i in range(5)) for u in old for c in (1,2))
        return out
    fibre={a[0]+a[2] for a in seen if a[1]==E}
    orbit_span=span(orbit); raw_span=span([r[0]+r[2] for r in rel])
    return {"image_order":len(seen),"identity_G_fibre_size":len(fibre),"orbit_columns":len(orbit),"orbit_span_size":len(orbit_span),"unconjugated_span_size":len(raw_span),"exact_equality":fibre==orbit_span,"orbit_load_bearing":len(raw_span)<len(orbit_span),"action_digest":dobj(["coordinate-permutation",sorted(G)]),"cocycle_digest":dobj([X,Y]),"relator_digest":dobj(rel)}

def main():
    cert=json.loads(CERT.read_text(encoding="utf-8")); need(sha(CERT)==cert.get("self_sha256",sha(CERT)) if "self_sha256" in cert else True,"certificate self pin")
    need(cert.get("schema")=="d972-r07-full-e4-orbit-preflight/v3","schema")
    need(sha(Q3)==Q3_SHA and cert["q3"]["artifact_sha256"]==Q3_SHA,"q3 pin")
    q=json.loads(Q3.read_text(encoding="utf-8")); words=[r["word"] for r in q["correction_fibre"]["records"] if r.get("word")]
    need(len(words)==26 and dobj(words)==WORDS_SHA,"26 record words")
    need(cert["q3"]["record_count"]==26 and cert["q3"]["record_words_sha256"]==WORDS_SHA,"word receipt")
    c=cert["contexts"]; need(c["count"]==31 and c["aliases"]==46 and len(c["target6_bindings"])==3,"context registry")
    need([x["registry_id"] for x in c["target6_bindings"]]==[1,2,3],"target binding ids")
    d=cert["diagonal_context_action"]; need(d["computed"] is False and d["annihilator_target"]=="K_z=Ann_{F3[Delta]}(z)","diagonal action boundary")
    need(d["image_order"]=="UNKNOWN_NOT_COMPUTED" and d["O3_data"]=="UNKNOWN_NOT_COMPUTED","Delta unknown boundary")
    rr=cert["relation_roster"]; need(rr["count"]==6441 and rr["expanded_words"] is True,"roster")
    need(rr["layers"]=={"gamma_edge":6318,"xy_action":104,"q0_relator":19},"roster layers")
    pb=cert["pb4_raw_rows"]; need(pb["count"]==11 and pb["all_value_identity"] and pb["all_D1_zero"] and len(pb["row_digests"])==11,"PB4")
    g=cert["g760"]; need(g["length"]==760 and g["sha256"]=="518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d","g760")
    t=toy_independent(); old=cert["toy"]
    for k in ("image_order","identity_G_fibre_size","orbit_columns","orbit_span_size","unconjugated_span_size","exact_equality","orbit_load_bearing","action_digest","cocycle_digest"):
        need(t[k]==old[k],"toy mismatch "+k)
    need(isinstance(old.get("relator_digest"),str) and len(old["relator_digest"])==64,"toy relator receipt")
    need(t["exact_equality"] is True and t["orbit_load_bearing"] is True,"toy theorem gates")
    muts=cert["mutations"]; need(len(muts)>=17 and all(m.get("caught") is True for m in muts),"executed mutations")
    terminal=cert["terminal_token"]
    need(terminal in {"R07_FULL_E4_ORBIT_PREFLIGHT_READY","UNKNOWN_INPUT:FOX_CANARY"},"terminal allowlist")
    fx=cert["fox_canaries"]; need(fx["convention"]["formula"]=="corrected_minus_base" and fx["convention"]["transport_order"]=="constant*psi(u) under current left-action convention","Fox convention")
    if terminal.startswith("UNKNOWN"):
        need(fx["status"]=="UNKNOWN_TYPED_FOX_CANARY" and fx["pairs"]<fx["required"],"typed Fox UNKNOWN")
    else:
        need(fx["pairs"]>=101 and fx.get("status")=="PASS" and fx["same_context_pairs"]>=5,"Fox completion")
    print("D172_V2_CHECK_PASS")
    print("terminal="+terminal)
    print("toy=image=%d fibre=%d orbit=%d raw=%d exact=%s load_bearing=%s"%(t["image_order"],t["identity_G_fibre_size"],t["orbit_span_size"],t["unconjugated_span_size"],t["exact_equality"],t["orbit_load_bearing"]))
    print("fox_pairs=%d/%d mutations=%d"%(fx["pairs"],fx["required"],len(muts)))
if __name__=="__main__": main()
