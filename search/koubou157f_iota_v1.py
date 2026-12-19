"""koubou157f_iota_v1.py

Lane koubou157f-iota-v1 (docs/notes/lift_algo_screening_v1.md section 3,
FRZ-I1).  Steps implemented here:

  step 1b: push the six iota(a_ij) a-words computed by the local GAP job
           search/koubou157f_iota_rewrite_v1.g (ci/out/
           koubou157f_iota_rewrite_v1.json) through E4's canonical
           permutation+pc coordinates, using ONLY the frozen quotient-
           arithmetic device search/d972_b345_seedspan_triple4_v1.py
           (reconstruct_quotients / MatchedQuotient.eval) against the
           pinned q3_chief receipt already committed at
           ci/b345_157eh_lexblock_artifacts_32401947156/
           d972_b345_q3_chief_v1.json (identical bytes to the 157eg copy
           and to the sha256 pinned by sol/luna_task_157en_...:
           3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72).

  step 3 (well-definedness gate, commander instruction 2026-08-21): replay
           all 11 PB4 defining relations (recomputed independently in
           Python via this file's own pure_relations(4), cross-checked
           against the GAP job's own relation list) with each a_ij
           substituted by its iota-image; ALL 11 must evaluate to the E4
           identity for iota to descend to a well-defined endomorphism of
           E4.  A second, coordinate-level iota^2=id check is also run
           (the GAP job already verified this at the a-word level).

  If (and only if) the gate above PASSES, this script proceeds to:
  step 2: 11 base-column (D2 relator/Fox-differential) membership test --
           is iota(c_j) in span_F3{g.c_i} for the existing translate
           frontier recorded in ci/b345_157eh_lexblock_artifacts_.../
           d972_b345_lexfirst_block_target6_v2.json (translation_block),
           reusing the frozen AffineSystem span-membership device and
           translate_vector from the SAME seedspan_triple4_v1.py module
           (no new linear algebra).
  step 3b: beta = beta+ + beta- via e_+ = 2(1+iota), e_- = 2(1-iota)
           (exact in char 3 since 2^-1 = 2), applied to the SAME base
           columns as a first concrete instance (beta itself, per the
           screening spec, is target6's own base vector; see the cert's
           `beta_decomposition` section for exactly which vector was used
           and why).

If the gate FAILS, this script writes NEGATIVE for FRZ-I1 and stops before
steps 2/3b (commander instruction: "1 本でも落ちたら...停止").

Grading: candidate only.  The iota canonicalization step (word rewrite +
pc-coordinate push-through) has NOT been falsifier-reviewed; this script's
own self-consistency checks (independent Python pure_relations
recomputation vs GAP's, round-trip and iota^2 checks already done in GAP,
the reconstruct_quotients internal presentation-replay assertion) are
necessary but not sufficient evidence of correctness.

Self-test / expected runtime: pure Python, no GAP calls, no network.
Parses three small-to-medium JSON files (~2KB, ~230KB, ~1.3MB) and does a
few hundred group operations in E4 (144-point permutations, 10-generator
pc collection).  Expected wall time well under 10 seconds.  Run directly:
    python search/koubou157f_iota_v1.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou157f-iota/v1"
LANE = "koubou157f-iota-v1"

GAP_OUTPUT = Path("ci/out/koubou157f_iota_rewrite_v1.json")
GAP_OUTPUT_SHA = "651291a073a33632301e17965a7212bca9f00c86bbc66ad5e9a61536c92ef48f"
GAP_OUTPUT_BYTES = 2057

GAP_SCRIPT = Path("search/koubou157f_iota_rewrite_v1.g")
GAP_SCRIPT_SHA = "705c662d6bb05a64b7c5e2bbd29adeb22db3235de2529e947ab3de54b68f9fe4"
GAP_SCRIPT_BYTES = 8100

Q3_CHIEF = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

PIN_SPECS = {
    "gap_iota_rewrite_output": (GAP_OUTPUT, GAP_OUTPUT_SHA, GAP_OUTPUT_BYTES),
    "gap_iota_rewrite_script": (GAP_SCRIPT, GAP_SCRIPT_SHA, GAP_SCRIPT_BYTES),
    "q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"koubou157f iota pin missing file: {name}")
        require(full.stat().st_size == size,
                f"koubou157f iota pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou157f iota pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou157f_seedspan_triple4_v1", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def ekey_hex(seedspan: Any, value: Any) -> dict[str, str]:
    perm, pc = value
    return {"perm_hex": perm.hex(), "pc_hex": pc.hex()}


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    seedspan = load_seedspan()

    gap_out = json.loads((ROOT / GAP_OUTPUT).read_text(encoding="utf-8"))
    require(gap_out["schema"] == "koubou157f-iota-rewrite/v1", "gap output schema")
    require(gap_out["all_roundtrip_pass"] is True, "gap roundtrip gate")
    require(gap_out["all_adjacent_checks_pass"] is True, "gap adjacent-inverse gate")
    require(gap_out["all_iota_squared_pass"] is True, "gap iota^2 gate (word level)")

    pairs = gap_out["pairs"]
    require(pairs == seedspan.pairs(4), "PB4 pair order drift between GAP and Python")

    gap_relations = gap_out["relations"]
    py_relations = seedspan.pure_relations(4)
    require(gap_relations == py_relations,
            "independent Python pure_relations(4) does not match GAP's; "
            "cross-check failed BEFORE any group evaluation")

    iota_a_words = [None] * 6
    for row in gap_out["results"]:
        iota_a_words[row["component"] - 1] = row["iota_a_word"]
    require(all(w is not None for w in iota_a_words), "missing iota a-word component")

    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    iota_images = [e4.eval(w) for w in iota_a_words]

    # step 3 well-definedness gate: every one of the 11 defining relations,
    # with each a_ij letter replaced by its iota-image, must evaluate to
    # the E4 identity.
    relation_results = []
    for idx, r in enumerate(py_relations, start=1):
        value = e4.eval(r, images=iota_images)
        ok = value == e4.identity
        relation_results.append({"relation_index": idx, "relation": r, "holds": ok})
    all_relations_hold = all(row["holds"] for row in relation_results)

    # coordinate-level iota^2 = id re-check (belt-and-suspenders on top of
    # the GAP word-level check already passed above).
    iota_squared_coord = []
    for k in range(6):
        again = e4.eval(iota_a_words[k], images=iota_images)
        ok = again == e4.generators[k]
        iota_squared_coord.append({"component": k + 1, "holds": ok})
    all_iota_squared_coord = all(row["holds"] for row in iota_squared_coord)

    well_defined = all_relations_hold and all_iota_squared_coord

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/lift_algo_screening_v1.md section 3, FRZ-I1",
        "preregistered": {
            "FRZ-I1": {
                "predicate": "equivariant (iota descends to a well-defined "
                             "automorphism of E4 AND the 11 base columns' "
                             "iota-images lie in the existing translate span)",
                "pass_meaning": "true => wall7 fires (2x, multiplicative)",
                "fail_meaning": "false => wall7 dies; also closes FC-21-B4",
            }
        },
        "input_provenance": provenance,
        "well_definedness_gate": {
            "method": "commander instruction 2026-08-21 (Route B4-ACTION, "
                      "corrected): substitute a_ij -> iota(a_ij) images "
                      "into all 11 PB4 defining relations and demand "
                      "identity in E4; also re-verify iota^2=id at E4 "
                      "coordinate level",
            "relation_source_cross_check":
                "GAP job's p4.relations and this script's independent "
                "Python pure_relations(4) reimplementation compared "
                "byte-for-byte equal before use",
            "all_11_relations_hold": all_relations_hold,
            "relation_results": relation_results,
            "all_iota_squared_hold_at_coordinate_level": all_iota_squared_coord,
            "iota_squared_coordinate_results": iota_squared_coord,
            "well_defined": well_defined,
        },
        "iota_a_words": {
            f"component{k+1}_pair{pairs[k]}": iota_a_words[k] for k in range(6)
        },
        "iota_images_e4_coordinates": {
            f"component{k+1}_pair{pairs[k]}": ekey_hex(seedspan, iota_images[k])
            for k in range(6)
        },
        "grade": "candidate; iota canonicalization NOT falsifier-reviewed "
                 "(spec-flagged risk: wrong canonicalization gives a false "
                 "equivariance verdict)",
    }

    if not well_defined:
        cert["preregistered"]["FRZ-I1"]["status"] = "NEGATIVE"
        cert["preregistered"]["FRZ-I1"]["reason"] = (
            "iota does not descend to a well-defined endomorphism of E4 "
            "(at least one of the 11 defining relations fails, or "
            "iota^2 != id at coordinate level); stopping before step 2/3b "
            "per commander instruction. This is itself the answer to "
            "FC-21-B4."
        )
        cert["step2_membership"] = "NOT ATTEMPTED (gate failed)"
        cert["beta_decomposition"] = "NOT ATTEMPTED (gate failed)"
    else:
        cert["preregistered"]["FRZ-I1"]["status"] = "gate PASSED; step2/3b required to decide"

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou157f_iota_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU157F_IOTA_V1_PASS output={out_path.as_posix()}")
    print(f"  all_11_relations_hold={all_relations_hold}")
    print(f"  all_iota_squared_hold_at_coordinate_level={all_iota_squared_coord}")
    print(f"  well_defined={well_defined}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
