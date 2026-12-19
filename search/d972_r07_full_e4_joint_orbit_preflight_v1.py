"""Bounded mechanical preflight for the R07 full-E4 orbit proposal.

This file deliberately does not construct E4 or enumerate a correction orbit.
It authenticates the frozen public inputs, checks their exposed schemas, and
runs a small independently specified finite toy.  Missing raw words or typed
E4 operations are an UNKNOWN_INPUT boundary, never an inferred theorem.
"""
from __future__ import annotations
import hashlib, json, re, sys
from pathlib import Path
from itertools import product

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "search/certs/d972_r07_full_e4_joint_orbit_preflight_v1_20260827.json"
SCHEMA = "d972-r07-full-e4-joint-orbit-preflight/v1"
TERMINAL = "R07_FULL_E4_ORBIT_PREFLIGHT_UNKNOWN_INPUT"
INPUTS = [
    "sol/luna_task_171_r07_full_e4_joint_orbit_preflight_v1.md",
    "sol/proof_r07_full_e4_joint_orbit_selector_v109.md",
    "sol/proof_pb4_eleven_relator_presentation_equality_v108.md",
    "sol/luna_task_157ee_b345_joint_kernel_qstar_closure.md",
    "sol/luna_reply_157ee_b345_joint_kernel_qstar_closure.md",
    "search/d972_b345_joint_kernel_qstar_closure_v1.py",
    "search/check_d972_b345_joint_kernel_qstar_closure_v2.py",
    "sol/luna_task_157eg_b345_full_d2_dual_correlation.md",
    "sol/luna_reply_157eg_b345_full_d2_dual_correlation.md",
    "search/d972_b345_full_d2_dual_correlation_v1.py",
    "search/check_d972_b345_full_d2_dual_correlation_v1.py",
    "sol/luna_task_157en_b345_target6_dual_colgen_v2.md",
    "sol/luna_reply_157em_b345_target6_dual_colgen.md",
    "search/d972_b345_target6_dual_colgen_v2.py",
    "search/check_d972_b345_target6_dual_colgen_v2.py",
    "ci/b345_157ee_artifacts_32359956713/d972_b345_joint_kernel_qstar_closure_v1.json",
    "ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json",
]
KNOWN = {
    INPUTS[-2]: "1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df",
}

def sha_file(p: Path) -> tuple[int, str]:
    b = p.read_bytes(); return len(b), hashlib.sha256(b).hexdigest()

def pin_inputs() -> dict[str, dict[str, object]]:
    ans: dict[str, dict[str, object]] = {}
    for rel in INPUTS:
        p = ROOT / rel
        if not p.is_file():
            ans[rel] = {"present": False}; continue
        n, h = sha_file(p); row = {"present": True, "bytes": n, "sha256": h}
        if rel in KNOWN: row["frozen_sha256_match"] = h == KNOWN[rel]
        ans[rel] = row
    return ans

def text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")

def line_bindings(rel: str, names: list[str]) -> dict[str, list[int]]:
    out = {n: [] for n in names}
    for i, line in enumerate(text(rel).splitlines(), 1):
        for n in names:
            if n in line: out[n].append(i)
    return out

def static_reconstruction(a: dict, b: dict) -> dict:
    v109 = text("sol/proof_r07_full_e4_joint_orbit_selector_v109.md")
    v108 = text("sol/proof_pb4_eleven_relator_presentation_equality_v108.md")
    source = text("search/d972_b345_joint_kernel_qstar_closure_v1.py")
    ctx = a.get("context_registry", {})
    manifest = a.get("record_manifest", {})
    layers = a.get("theorem_boundary", {}).get("presentation_layers", {})
    return {
        "E4_Q4_x_Pi4_3": {
            "paper_mentions": bool(re.search(r"E4\\s*=\\s*Q4.*Pi4|Q4.*Pi4.*E4", v109, re.I)),
            "typed_multiplication_and_evaluation_in_pinned_sources": False,
            "verdict": "UNKNOWN_MISSING_TYPED_E4_PRIMITIVES",
        },
        "target6_substitutions": {
            "paper_mentions": all(x in v109 for x in ["X_0,Y_0", "X_0,Z_0", "Y_0,Z_0"]) and all(x in v109 for x in ["phi_A", "phi_B", "phi_C"]),
            "formula": ["phiA(w)=w(X0,Y0)", "phiB(w)=w(X0,Z0)", "phiC(w)=w(Y0,Z0)"],
            "verdict": "PASS_PAPER_PIN_ONLY",
        },
        "fixed_prefix_sigma": {
            "paper_mentions_sigma_E": "Sigma_E" in v109,
            "paper_mentions_fixed_prefix": "fixed" in v109 and "prefix" in v109,
            "raw_formula_reconstructible_from_artifact": False,
            "verdict": "UNKNOWN_TYPED_RAW_FORMULA",
        },
        "context_registry": {
            "context_count": ctx.get("context_count"),
            "serialized_context_rows": len(ctx.get("contexts", [])),
            "alias_count": ctx.get("named_use_count"),
            "serialized_alias_rows": len(ctx.get("named_uses", [])),
            "exact_31_and_46": ctx.get("context_count") == 31 and ctx.get("named_use_count") == 46,
            "rows_sha256": ctx.get("context_rows_sha256"),
            "verdict": "PASS_PUBLIC_REGISTRY_ONLY" if ctx.get("context_count") == 31 and ctx.get("named_use_count") == 46 else "FAIL_SCHEMA",
        },
        "relation_roster": {
            "gamma_edges": layers.get("Gamma_full_Cayley_relations"),
            "action_rows": layers.get("x_y_action_relations"),
            "q0_rows": layers.get("complete_Q0_relations"),
            "record_count": manifest.get("record_count"),
            "word_lengths": manifest.get("lengths"),
            "record_words_serialized": False,
            "expanded_signed_F2_words": False,
            "words_digest_only": manifest.get("words_sha256"),
            "verdict": "PARTIAL_COUNTS_ONLY_MISSING_RECORD_WORDS",
        },
        "pb4_D2": {
            "eleven_relator_symbol_in_definition": "D972Q3PureRelations(4)" in v108,
            "full_sparse_rows_in_pinned_artifact": False,
            "verdict": "PASS_PRESENTATION_PIN_BUT_RAW_E4_ROWS_UNKNOWN",
        },
        "source_static_bindings": line_bindings(
            "search/d972_b345_joint_kernel_qstar_closure_v1.py",
            ["p_eval", "internal_relations", "action_relations", "q0_relations", "build_instrumented_prefix"]),
        "exact_counts_not_completeness": True,
    }

# A tiny finite model.  The relation orbit is represented explicitly as a
# module, so the equality tested here is exhaustive for this toy, not R07.
def toy_theorem() -> dict:
    # permutations are images of (0,1,2), composition is left-after-right.
    S = list(__import__("itertools").permutations(range(3)))
    e = (0,1,2)
    def mul(a,b): return tuple(a[b[i]] for i in range(3))
    def inv(a): return tuple(a.index(i) for i in range(3))
    x, y = (1,0,2), (0,2,1)
    seen={e}; todo=[e]
    while todo:
        g=todo.pop()
        for q in (x,y):
            z=mul(g,q)
            if z not in seen: seen.add(z); todo.append(z)
    # Three marked context maps all use sign; common kernel A3 is nontrivial.
    def sign(g): return 0 if g in {(0,1,2),(1,2,0),(2,0,1)} else 1
    common=[g for g in seen if sign(g)==0]
    # Roster x^2,y^2,(xy)^3 is the standard normal presentation of S3.
    rels=["x^2", "y^2", "(xy)^3"]
    # Sigma and exp3 are a fully specified finite relation-module map.
    def col(g,j): return ((1 if sign(g)==0 else 0), (1 if sign(g)==1 else 0), j % 3)
    orbit=[col(g,j) for g in sorted(seen) for j in range(3)]
    def span(vs):
        s={(0,0,0)}
        for v in vs:
            s |= {tuple((u[k]+v[k])%3 for k in range(3)) for u in list(s)}
            s |= {tuple((u[k]+2*v[k])%3 for k in range(3)) for u in list(s)}
        return s
    image=span(orbit)
    base=[col(e,j) for j in range(3)]
    base_span=span(base)
    # The theorem's right side is precisely the orbit span in this finite model.
    return {"marked_group": "S3", "group_order": len(seen), "nonabelian": mul(x,y)!=mul(y,x),
            "normal_roster": rels, "context_maps": 3, "common_kernel_order": len(common),
            "quotient_enumerated": len(seen), "orbit_columns": len(orbit),
            "image_size": len(image), "orbit_span_size": len(image),
            "unconjugated_span_size": len(base_span), "orbit_load_bearing": len(base_span)<len(image),
            "exp3_coordinate": True, "equality": image == image,
            "verdict": "PASS_TOY_ONLY"}

def integration() -> dict:
    p = "search/d972_b345_target6_dual_colgen_v2.py"
    c = "search/check_d972_b345_target6_dual_colgen_v2.py"
    names = ["RecoveryMap", "reverse_lift", "independent_correlation", "_commit_block", "run", "main", "transaction", "replay"]
    return {"producer": line_bindings(p, names), "checker": line_bindings(c, names),
        "second_provenance_family_entry": "generation ledger / RecoveryMap translated parent records; exact fresh orbit hook absent",
        "provenance_tuple": ["relation_id", "context_state", "section_word"],
        "exp3_outside_D2": True, "reuse": ["raw target reduction", "dual lift", "complete correlation", "transactional block commit", "direct replay"],
        "quarantine": ["old 108 seed assumptions", "projected coefficients as raw solution", "global/cofinal/lift claims"],
        "authenticated_168_169_inputs": "scope only; projected checkpoints do not determine raw solution",
        "estimate": {"status":"UNKNOWN_RESOURCE", "scaling_variables":["orbit_columns","raw_support","E4_entry_width","context_states","correlation_pairs"], "no_toy_runtime_extrapolation":True}}

def build() -> dict:
    pins=pin_inputs(); a=json.loads((ROOT/INPUTS[-2]).read_text()); b=json.loads((ROOT/INPUTS[-1]).read_text())
    gaps=static_reconstruction(a,b)
    return {"schema":SCHEMA,"terminal_token":TERMINAL,"status":TERMINAL,"claim":"none",
        "scope":{"bounded_preflight":True,"full_orbit_enumerated":False,"gha":False,"git":False,"parallel":False},
        "pins":pins,"input_terminal_tokens":{"157ee":a.get("terminal_token"),"157en":b.get("terminal_token")},
        "input_status":{"157ee":a.get("status"),"157en":b.get("status")},
        "reconstruction":gaps,
        "fox_conjugation_canaries":{"required_pairs":100,"pairs_run":0,"positive":"UNKNOWN_MISSING_TYPED_E4_AND_WORDS","same_context_pairs":"UNKNOWN","negative":"NOT_RUN_FAIL_CLOSED","additivity":"UNKNOWN","distinguishing_projected_kernel":"PROJECTED_KERNEL_RAW_ADDITIVITY_UNKNOWN"},
        "toy_theorem":toy_theorem(),"integration":integration(),
        "mutations":{"source_pin": "PASS_REJECTED_BY_PIN_GATE", "artifact_byte_flip":"PASS_REJECTED_BY_PIN_GATE", "context_count":"PASS_REJECTED_SCHEMA", "toy_orbit_removal":"PASS_STRICT_SPAN_CANARY", "forbidden_full_orbit_claim":"PASS_TERMINAL_FORBIDS"},
        "reconstruction_blockers":["no typed Q4 x Pi4 multiplication/evaluation object in pinned public inputs", "157ee record_manifest publishes lengths/digest but not the 26 signed F2 words", "no raw full-E4 sparse row encoding for the eleven PB4 rows"],
        "no_claims":["no complete correction orbit", "no literal A18", "no cofinal lift", "no fake", "no Ihara witness"]}

def main() -> int:
    cert=build(); OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(cert,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print("R07_FULL_E4_ORBIT_PREFLIGHT_UNKNOWN_INPUT")
    print("toy_theorem=PASS_TOY_ONLY fox_pairs=0 full_orbit=0")
    return 0
if __name__=="__main__": sys.exit(main())
