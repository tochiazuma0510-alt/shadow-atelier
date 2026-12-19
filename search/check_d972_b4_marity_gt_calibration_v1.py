#!/usr/bin/env python3
"""Independent checker for the 972 canonical-key/roof-word calibration."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/"search/certs/nf972_sourcemap_a_tuples_v2_20260804.json";B=ROOT/"search/certs/nf972_sourcemap_b_tuples_v3_20260804.json";S=ROOT/"search/certs/d972_b4_p2_magnus_input_v2_20260816.json";W=ROOT/"search/certs/d972_b4_word_key_artifact_v1_20260816.json"
PINS={"a":"cfa1f3a917e2cd9d21ceaa7f77539633ccb22e8585da8b3248609008d0391801","b":"8cd10f3a471b3dbae0c8db4961e81f7b4ca22330a51a9337d4e6d2430968254a","s":"c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9","w":"564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9","tuple":"32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91","target":"9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62","roof":"3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8","rows":"283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"}
def cj(x):return json.dumps(x,ensure_ascii=True,separators=(",",":" )).encode()
def sj(x):return hashlib.sha256(cj(x)).hexdigest()
def sf(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ser(r):return f"({r[0]};{','.join(str(a) for pair in r[1] for a in pair)};{','.join(map(str,r[2]))})"
def canonical():
 for p,k in ((A,"a"),(B,"b"),(S,"s"),(W,"w")):
  if sf(p)!=PINS[k]:raise ValueError(f"input bytes {p}")
 a=json.loads(A.read_text(encoding="utf-8"));b=json.loads(B.read_text(encoding="utf-8"));s=json.loads(S.read_text(encoding="utf-8"));w=json.loads(W.read_text(encoding="utf-8"))
 keys=[ser(x) for x in a["tuples"]]
 if len(keys)!=972 or len(set(keys))!=972 or keys!=s["target_keys"] or set(keys)!=set(b["tuples"]):raise ValueError("A/B/source key binding")
 if sj(a["tuples"])!=PINS["tuple"] or s.get("target_key_digest")!=PINS["target"] or sj(s["roof_words"])!=PINS["roof"]:raise ValueError("canonical input digest")
 if w.get("canonical_bytes_sha256")!=PINS["rows"] or sj(w["rows"])!=PINS["rows"]:raise ValueError("word rows digest")
 if len(w["rows"])!=972 or any(w["rows"][i][2]!=s["roof_words"][i] for i in range(972)):raise ValueError("roof word binding")
 return keys,w["rows"]
def check(path:Path):
 keys,rows=canonical();o=json.loads(path.read_text(encoding="utf-8"))
 if o.get("schema")!="d972-b4-marity-gt-calibration/v1" or o.get("status")!="CALIBRATED_SOURCE_MAP_A_B" or o.get("count")!=972:raise ValueError("receipt schema/status/count")
 if o.get("semantic_boundary")!={"canonical_key_binding":True,"word_binding":True,"GT_M_equations_replayed":False,"B3_extension_replayed":False,"fiber_verdict":False}:raise ValueError("receipt semantic boundary")
 rs=o.get("rows")
 if not isinstance(rs,list) or len(rs)!=972:raise ValueError("receipt rows")
 for i,r in enumerate(rs):
  if r.get("index")!=i or r.get("target_key")!=keys[i] or r.get("m")!=rows[i][0] or r.get("structured_key")!=rows[i][1] or r.get("f_word")!=rows[i][2]:raise ValueError(f"receipt row {i}")
 print("D972_B4_MARITY_GT_CALIBRATION_V1_CHECK_PASS",path)
def selftest():
 keys,rows=canonical()
 if len(keys)!=972 or len(rows)!=972:raise AssertionError("calibration selftest")
 print("D972_B4_MARITY_GT_CALIBRATION_V1_SELFTEST_PASS count=972")
if __name__=="__main__":
 ap=argparse.ArgumentParser();ap.add_argument("--selftest",action="store_true");ap.add_argument("--check",type=Path);a=ap.parse_args()
 if a.selftest:selftest()
 elif a.check is not None:check(a.check)
 else:ap.error("--check or --selftest required")
