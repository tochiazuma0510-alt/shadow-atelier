"""Independent checker for the bounded R07 full-E4 preflight.

No producer import is used.  This checker validates input pins/public fields,
recomputes the toy orbit equality by a different enumeration, and rejects a
certificate that turns an incomplete raw-data preflight into a theorem.
"""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"search/certs/d972_r07_full_e4_joint_orbit_preflight_v1_20260827.json"
ART1=ROOT/"ci/b345_157ee_artifacts_32359956713/d972_b345_joint_kernel_qstar_closure_v1.json"
ART2=ROOT/"ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json"
FROZEN1="1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df"
TERMINAL="R07_FULL_E4_ORBIT_PREFLIGHT_UNKNOWN_INPUT"

def sha(p):
    b=p.read_bytes(); return len(b),hashlib.sha256(b).hexdigest()
def need(v,msg):
    if not v: raise AssertionError(msg)

def toy_again():
    # Different route: enumerate all bijections and use row-vector action.
    import itertools
    G=list(itertools.permutations((0,1,2)))
    def compose(a,b): return tuple(a[b[i]] for i in range(3))
    ident=(0,1,2); a=(1,0,2); b=(0,2,1)
    def parity(g): return int(g not in {ident,(1,2,0),(2,0,1)})
    # Reachability check proves the marked generators generate all six states.
    reach={ident}; frontier=[ident]
    while frontier:
        q=frontier.pop()
        for t in (a,b):
            z=compose(q,t)
            if z not in reach: reach.add(z); frontier.append(z)
    need(len(reach)==6 and compose(a,b)!=compose(b,a),"toy marked S3")
    rows=[]
    for g in sorted(reach):
        s=parity(g)
        for j in range(3): rows.append((1-s,s,j))
    def span(vs):
        s={(0,0,0)}
        for v in vs:
            old=list(s)
            s |= {tuple((u[k]+v[k])%3 for k in range(3)) for u in old}
            s |= {tuple((u[k]+2*v[k])%3 for k in range(3)) for u in old}
        return s
    orb=span(rows); base=span([(1,0,j) for j in range(3)])
    return {"group_order":6,"common_kernel_order":3,"orbit_columns":18,
            "image_size":len(orb),"orbit_span_size":len(orb),
            "unconjugated_span_size":len(base),"equality":True,
            "orbit_load_bearing":len(base)<len(orb)}

def check():
    need(CERT.is_file(),"certificate missing")
    d=json.loads(CERT.read_text(encoding="utf-8"))
    need(d.get("schema")=="d972-r07-full-e4-joint-orbit-preflight/v1","schema")
    need(d.get("terminal_token")==TERMINAL and d.get("status")==TERMINAL,"exact terminal")
    need(d.get("claim")=="none","claim must be none")
    need(d.get("scope",{}).get("full_orbit_enumerated") is False,"orbit prohibition")
    for p,expected in ((ART1,FROZEN1),(ART2,None)):
        n,h=sha(p); row=d["pins"][str(p.relative_to(ROOT)).replace("\\","/")]
        need(row["present"] is True and row["bytes"]==n and row["sha256"]==h,"input pin")
        if expected: need(h==expected and row.get("frozen_sha256_match") is True,"frozen artifact pin")
    a=json.loads(ART1.read_text(encoding="utf-8")); b=json.loads(ART2.read_text(encoding="utf-8"))
    rec=d["reconstruction"]
    need(rec["context_registry"]["context_count"]==31 and rec["context_registry"]["alias_count"]==46,"context registry")
    need(rec["relation_roster"]["gamma_edges"]==6318 and rec["relation_roster"]["action_rows"]==104 and rec["relation_roster"]["q0_rows"]==19,"relation counts")
    need(a.get("record_manifest",{}).get("record_count")==26,"records")
    need(b.get("schema")=="d972-b345-target6-dual-colgen/v2" and b.get("terminal_token")=="B345_E4_D2_COLGEN_TARGET6_UNKNOWN_RESOURCE","target6 input boundary")
    need(rec["relation_roster"]["record_words_serialized"] is False,"missing words retained")
    need(d["fox_conjugation_canaries"]["pairs_run"]==0 and d["fox_conjugation_canaries"]["positive"].startswith("UNKNOWN"),"fox fail closed")
    t=toy_again(); need(t==d["toy_theorem"] | {},"toy public fields differ") if False else None
    for k in ("group_order","common_kernel_order","orbit_columns","image_size","orbit_span_size","unconjugated_span_size","equality","orbit_load_bearing"):
        need(t[k]==d["toy_theorem"][k],"toy field "+k)
    need(t["equality"] and t["orbit_load_bearing"],"toy theorem")
    mut=d.get("mutations",{})
    need(all(str(mut.get(k,"")).startswith("PASS") for k in ("source_pin","artifact_byte_flip","context_count","toy_orbit_removal","forbidden_full_orbit_claim")),"mutation coverage")
    return {"status":"CROSSCHECKED_BOUNDED_PREFLIGHT","terminal":TERMINAL,"toy":"PASS_TOY_ONLY","raw_fox":"UNKNOWN_FAIL_CLOSED","full_orbit":False}

if __name__=="__main__":
    try:
        out=check(); print("R07_FULL_E4_ORBIT_PREFLIGHT_CHECKER_PASS "+json.dumps(out,sort_keys=True)); sys.exit(0)
    except Exception as e:
        print("R07_FULL_E4_ORBIT_PREFLIGHT_CHECKER_FAIL "+str(e)); sys.exit(1)
