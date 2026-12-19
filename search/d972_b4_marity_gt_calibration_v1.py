#!/usr/bin/env python3
"""Bounded source-map/roof-word calibration producer (no GAP)."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/"search/certs/nf972_sourcemap_a_tuples_v2_20260804.json"
B=ROOT/"search/certs/nf972_sourcemap_b_tuples_v3_20260804.json"
S=ROOT/"search/certs/d972_b4_p2_magnus_input_v2_20260816.json"
W=ROOT/"search/certs/d972_b4_word_key_artifact_v1_20260816.json"
PINS={"a_sha":"cfa1f3a917e2cd9d21ceaa7f77539633ccb22e8585da8b3248609008d0391801","b_sha":"8cd10f3a471b3dbae0c8db4961e81f7b4ca22330a51a9337d4e6d2430968254a","source_sha":"c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9","word_sha":"564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9","tuple_sha":"32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91","target_sha":"9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62","roof_sha":"3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8","rows_sha":"283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"}
def cjson(x):return json.dumps(x,ensure_ascii=True,separators=(",",":" )).encode()
def sha(x):return hashlib.sha256(cjson(x)).hexdigest()
def fsha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ser(r):return f"({r[0]};{','.join(str(a) for pair in r[1] for a in pair)};{','.join(map(str,r[2]))})"
def build():
 for p,k in ((A,"a_sha"),(B,"b_sha"),(S,"source_sha"),(W,"word_sha")):
  if fsha(p)!=PINS[k]:raise ValueError(f"input digest {p}")
 a=json.loads(A.read_text(encoding="utf-8"));b=json.loads(B.read_text(encoding="utf-8"));s=json.loads(S.read_text(encoding="utf-8"));w=json.loads(W.read_text(encoding="utf-8"))
 keys=[ser(x) for x in a["tuples"]]
 if len(keys)!=972 or len(set(keys))!=972 or keys!=s["target_keys"] or set(keys)!=set(b["tuples"]):raise ValueError("canonical target order/set drift")
 if sha(a["tuples"])!=PINS["tuple_sha"] or s.get("target_key_digest")!=PINS["target_sha"] or sha(s["roof_words"])!=PINS["roof_sha"]:raise ValueError("source map digest")
 if w.get("canonical_bytes_sha256")!=PINS["rows_sha"] or sha(w["rows"])!=PINS["rows_sha"]:raise ValueError("word rows digest")
 rows=[]
 for i,row in enumerate(w["rows"]):
  if row[2]!=s["roof_words"][i]:raise ValueError(f"roof row {i}")
  rows.append({"index":i,"target_key":keys[i],"m":row[0],"structured_key":row[1],"f_word":row[2]})
 return {"schema":"d972-b4-marity-gt-calibration/v1","status":"CALIBRATED_SOURCE_MAP_A_B","count":972,"inputs":{"source_map_a_sha256":PINS["a_sha"],"source_map_b_sha256":PINS["b_sha"],"p2_source_sha256":PINS["source_sha"],"word_artifact_sha256":PINS["word_sha"],"target_key_sha256":PINS["target_sha"],"roof_words_sha256":PINS["roof_sha"],"tuple_sha256":PINS["tuple_sha"],"rows_sha256":PINS["rows_sha"]},"semantic_boundary":{"canonical_key_binding":True,"word_binding":True,"GT_M_equations_replayed":False,"B3_extension_replayed":False,"fiber_verdict":False},"rows":rows}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--selftest",action="store_true");ap.add_argument("--output",type=Path,default=ROOT/"ci/out/d972_b4_marity_gt_calibration_v1.json");a=ap.parse_args();o=build()
 if a.selftest:print("D972_B4_MARITY_GT_CALIBRATION_V1_SELFTEST_PASS count=972");return
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(o,ensure_ascii=True,separators=(",",":"))+"\n",encoding="utf-8");print("D972_B4_MARITY_GT_CALIBRATION_V1_WRITTEN",a.output)
if __name__=="__main__":main()
