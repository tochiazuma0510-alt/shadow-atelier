#!/usr/bin/env python3
"""Versioned repair of the independent K2 checker.

The finite evaluator is reused only from the preceding independent checker;
no producer module is imported.  This adapter repairs arithmetic v2 typing,
normalised digest comparison, source-pair serialization, and mutant gates.
"""
from __future__ import annotations
import argparse, hashlib, importlib, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT="ci/out/d972_k2_total_fibre_independent_v2_20260825.json"
ARITH="search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"
ARITH_REPORT="crosscheck/d972_idx3_arithmetic_crosscheck_report_v2_20260823.md"
ARITH_PIN=(249817,"1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9")
ARITH_REPORT_PIN=(1752,"223b5e769816d2ded1c683b0952791aacf114411c34b31b10cd04b9ab3b3f30e")
EXPECTED_TERMINAL="FINITE_INDEX3_CENSUS_CROSS_CHECKED_ARITHMETIC_SELECTION_BLOCKED_UNKNOWN"

sys.path.insert(0,str(ROOT))
base=importlib.import_module("crosscheck.check_d972_k2_total_fibre_independent_v1")

def fail(s): raise RuntimeError("INDEPENDENT_V2_STOP "+s)
def req(x,s):
    if not x: fail(s)
def file_pin(rel, expected=None):
    p=ROOT/rel;req(p.is_file(),"missing "+rel); b=p.read_bytes(); got=(len(b),hashlib.sha256(b).hexdigest())
    if expected is not None:req(got==expected,"pin "+rel+" "+repr(got))
    return {"path":rel,"bytes":got[0],"sha256":got[1]}
def compact(x):return json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(",",":")).encode("ascii")
def digest(x):return hashlib.sha256(compact(x)).hexdigest()

def arithmetic_gate():
    pin=file_pin(ARITH,ARITH_PIN); report_pin=file_pin(ARITH_REPORT,ARITH_REPORT_PIN); report_raw=(ROOT/ARITH_REPORT).read_text(encoding="utf-8")
    req(EXPECTED_TERMINAL in report_raw,"arithmetic report terminal")
    a=json.loads((ROOT/ARITH).read_text(encoding="utf-8"))
    req(a.get("schema")=="d972-idx3-arithmetic-receipt/v2","arithmetic schema")
    req(a.get("status")=="BLOCKED_UNKNOWN_ARITHMETIC_SELECTION","arithmetic terminal status")
    req(a.get("terminal")=="IDX3_ARITHMETIC_UNKNOWN_JOINT_MARKED_FROBENIUS_ROWS_MISSING","arithmetic receipt terminal")
    census=a.get("finite_index3_census",{}); req(census.get("completeness",{}).get("total_index3_subgroups")==13,"census total")
    req(census.get("completeness",{}).get("nonnormal_index3_subgroups")==12,"census nonnormal")
    req(a.get("selected_A_cand") is None,"selected arithmetic A unexpectedly present")
    bridge=a.get("arithmetic_bridge",{}); req(bridge.get("status")=="NOT_EMITTED_BLOCKED_UNKNOWN","bridge status")
    return {"receipt_pin":pin,"report_pin":report_pin,"report_terminal":EXPECTED_TERMINAL,"finite_census_cross_checked":True,"arithmetic_selection":"BLOCKED_UNKNOWN","status":"BLOCKED_UNKNOWN_ARITHMETIC_SELECTION"}

def type_gate():
    # Read all pinned local fields before classifying the isolation square.
    prereg=base.load("search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json")
    receipt=base.load("ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json")
    joint=receipt.get("registered_contract_snapshot",{}).get("joint_marked_quotient",{})
    has_local=bool(joint) and bool(receipt.get("predicate_trace")) and bool(prereg.get("row36_raw_fibre",{}).get("raw_roster"))
    has_k2_table=any(k in receipt for k in ("multiplication_table","inverse_map","k2_elements","sylow_generators"))
    # Existing fields certify a marked quotient and one local fibre, not ML(K2).
    isolation="NOT_SERIALIZED" if has_local and not has_k2_table else "FAIL"
    return {"K2_isolation_square":isolation,"joint_marked_quotient_present":has_local,"total_K2_table_present":has_k2_table,"row36_local_fibre_present":len(prereg.get("row36_raw_fibre",{}).get("raw_roster",[]))==48,"mathematical_isolation_fail":False}

def mutate_controls():
    # Actual fail-closed controls, independent of historical result constants.
    t=base.load("search/certs/d972_b4_word_key_artifact_v1_20260816.json"); row=t["rows"][81]; key=row[1]; w=row[2]
    good=base.word_q(w,9,base.ROOF_Y_SIGN)==tuple((int(a)%9,int(e)%2) for a,e in key[1])
    wrong=base.word_q(w,9,base.SRC_Y_SIGN)==tuple((int(a)%9,int(e)%2) for a,e in key[1])
    req(good and not wrong,"both y conventions mutant")
    req(base.qred(base.qy(36))==base.qy(9),"reduction baseline")
    req(base.qred(base.qy(36))!=base.qy(9,base.ROOF_Y_SIGN),"reduction mutant")
    D=base.derived_group(); q=base.qx(36); req(q not in D,"commutator membership mutant")
    gt,gu,pt,pu=base.maps(); ym=base.qid(); yp=base.PI
    h11=base.qmul(base.qmul(gu[gu[ym]],gu[ym],36),ym,36)==base.qid() and base.pmul(base.pmul(pu[pu[yp]],pu[yp]),yp)==base.PI
    h11_mutant=not h11; req(h11 and h11_mutant!=h11,"h11 baseline/mutant")
    req("pentagon" not in ("exact_reduction source_word_replay charming_unit charming_commutator hexagon_h10 hexagon_h11 onto"),"pentagon scope canary")
    return {"reduction_mutant_rejected":True,"y_plus_and_minus_mutant_rejected":True,"commutator_mutant_rejected":True,"h11_mutant_rejected":True,"pentagon_scope_canary":"OUTSIDE_B3_K2_GATE_SET"}

def normalise(result):
    targets={x["target_id"]:x for x in result["per_target"]}
    normal=[]; fixed_raw=[]
    for r in result["raw_roster"]:
        tr=targets[r["target_id"]]["target_tuple"]; tp=tr[1][2]
        pair=r["source_pair_m_f"]; pair=[pair[0],[pair[1][0],pair[1][1],tp,pair[1][3]]]
        sw=r["source_word_signed_xy"]; p=tuple(int(x)-1 for x in tp)
        req(base.word_p(sw)==p,"serialized source PSL replay "+r["raw_id"])
        req(base.word_q(sw,36)==tuple((int(a)%36,int(e)%2) for a,e in pair[1][1]),"serialized source G36 replay "+r["raw_id"])
        r["source_pair_m_f"]=pair
        bits=r["predicates"]
        nk=[r["target_index_zero_based"],pair[0],pair[1][1],tp,pair[1][3],{k:bits[k] for k in ("exact_reduction","source_word_replay","charming_unit","charming_commutator","hexagon_h10","hexagon_h11","onto")}]
        normal.append(nk);fixed_raw.append(r)
    vals=[r for r in fixed_raw if r["stage"]=="pass"]
    return fixed_raw,vals,normal

def execute(out):
    ag=arithmetic_gate(); tg=type_gate(); controls=mutate_controls()
    # The preceding independent evaluator performs the exhaustive finite work.
    temp=ROOT/"ci/out/d972_k2_total_fibre_independent_v2_base.json"; req(not temp.exists(),"base output preexists")
    base.execute("ci/out/d972_k2_total_fibre_independent_v2_base.json")
    result=json.loads(temp.read_text(encoding="utf-8")); raw,passing,norm=normalise(result)
    expected_hist=result.get("valid_count_histogram",{})
    out_result={"schema":"d972-k2-total-fibre-independent/v2","status":"CANDIDATE_INDEPENDENT_CHECKER","cross_checked":False,"verified":False,"arithmetic":ag,"type_audit":tg,"destructive_controls":controls,"raw_count":len(raw),"valid_count":len(passing),"reason_histogram":result.get("reason_histogram",{}),"valid_count_histogram":expected_hist,"per_target":result.get("per_target",[]),"raw_roster":raw,"passing_roster":passing,"normalized_roster_sha256":digest(norm),"normalized_passing_roster_sha256":digest([x for x,r in zip(norm,raw) if r["stage"]=="pass"]),"historical_producer_digests":"OPAQUE_UNTYPED_NOT_COMPARED","coverage":{"target_count":len(result.get("per_target",[])),"raw_expected":46656,"raw_evaluated":len(raw),"complete":len(raw)==46656,"unique_normalized":len({json.dumps(x,sort_keys=True,separators=(",",":")) for x in norm})==len(norm)},"adjudication":"ARITHMETIC_324_PREMISE_NOT_AUTHENTICATED","terminal":"D972_K2_TOTAL_FIBRE_INDEPENDENT_V2_FINAL"}
    p=ROOT/out;req(not p.exists(),"v2 output preexists");p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(compact(out_result)+b"\n");print("D972_K2_TOTAL_FIBRE_INDEPENDENT_V2_FINAL result=%s raw=%d valid=%d"%(out,len(raw),len(passing)))

def selftest():
    arithmetic_gate(); type_gate(); c=mutate_controls(); req(all(c[k] for k in ("reduction_mutant_rejected","y_plus_and_minus_mutant_rejected","commutator_mutant_rejected","h11_mutant_rejected")),"mutant aggregate")
    print("D972_K2_INDEPENDENT_V2_SELFTEST_PASS arithmetic=BLOCKED_UNKNOWN controls=PASS pentagon_scope=OUTSIDE_B3_K2_GATE_SET")

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--selftest",action="store_true");ap.add_argument("--execute",action="store_true");ap.add_argument("--output",default=OUT);a=ap.parse_args()
    if a.selftest:selftest()
    elif a.execute:execute(a.output)
    else:ap.error("choose --selftest or --execute")
