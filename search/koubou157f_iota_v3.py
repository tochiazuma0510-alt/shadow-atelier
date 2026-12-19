"""koubou157f_iota_v2.py

Lane koubou157f-iota-v2 (docs/notes/iota_column_action_v1.md sections 2-5).
Implements Step 2 of the iota lane once FRZ-I0-c (gate: does iota descend to
E4?) has PASSED (verified separately by search/koubou157f_iota_i0c_v1.g,
ci/out/koubou157f_iota_i0c_v1.json, overall_verdict = true):

  S0  76 base_columns.occurrences: verify eval(section_word) == element_hex
      (the word-to-element evaluation route itself, before trusting it for
      iota).
  S1  materialize the 7 h-elements of the Fox Jacobian J (spec section 2.3)
      as WORDS in the 6 marks, then as E4 elements.
  S2  the 38 distinct occurrence elements' iota-images via route (d):
      substitute each section_word's letters a_i -> w_i (the frozen iota
      a-words), never a_i -> a_i^-1 (that is wrong for non-adjacent pairs;
      commander correction 2026-08-21).
  S3  emit the 196 pre-collection terms of the closed-form chain rule
      nabla(iota u) = iota_*(nabla u) . J, collect into 11 image columns.
  S4  canaries: X1 (d1=0, theorem), X2 (iota_col^2 = id, byte-exact on the
      11 image columns), X3 (the 8 section_word collisions still agree
      after iota).
  Also verifies iota_*(J).J = I_6 as a concrete matrix identity over the
  group ring F3[E4] (a numeric instantiation of the mathematician's ZF-level
  identity; both are recorded and distinguished in the cert).

FRZ-I1' predicate (docs/notes/iota_column_action_v1.md section 3.3):
  I1'-4 (= FRZ-I0-c) is the only true fork and was already decided
  (PASSED) by the GAP job.  I1'-1..3,5 here are canaries/theorems, not
  independent verdicts.  The old step-3b "translate-set membership"
  predicate is retired (wrong predicate per commander correction #2,
  2026-08-21): the beta decomposition (e_+ = 2(1+iota), e_- = 2(1-iota))
  is PASS by theorem (Corollary C2/C3 of docs/notes/iota_column_action_v1.md)
  and requires no execution; this script records that fact without running
  anything for it.

Grade: candidate.  X0-X3 and the J-matrix identity are implementer-level
numeric canaries in the concrete quotient E4, not a re-derivation of the
mathematician's abstract ZF-level proofs; falsifier review is still
required for the overall canonicalization.

Self-test / expected runtime: pure Python, no GAP calls.  A few hundred E4
group operations (144-point permutation multiplication + 10-generator pc
collection).  Expected wall time well under 15 seconds.  Run directly:
    python search/koubou157f_iota_v2.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou157f-iota-v3/v1"
# v3: falsifier-repair (2026-08-21) of koubou157f_iota_v2.py -- see the
# "FALSIFIER REPAIR 2026-08-21" markers below for the specific fixes
# (fail-open closure on X2/X3 requires, dummy sentinels on h-distinctness
# and off-diagonal J nonzero-ness).  koubou157f_iota_v2.py and its cert
# search/certs/koubou157f_iota_v2_20260821.json remain the frozen v2
# record; this file is the successor, not an in-place rewrite of history.
LANE = "koubou157f-iota-v2"

Q3_CHIEF = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

GAP_REWRITE_OUTPUT = Path("ci/out/koubou157f_iota_rewrite_v1.json")
GAP_REWRITE_SHA = "651291a073a33632301e17965a7212bca9f00c86bbc66ad5e9a61536c92ef48f"
GAP_REWRITE_BYTES = 2057

GAP_I0C_OUTPUT = Path("ci/out/koubou157f_iota_i0c_v1.json")

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

PIN_SPECS = {
    "q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "gap_iota_rewrite_output": (GAP_REWRITE_OUTPUT, GAP_REWRITE_SHA, GAP_REWRITE_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}

# J table, spec docs/notes/iota_column_action_v1.md section 2.3.  Each entry
# (i,j) -> list of (h_name, F3 coefficient).  h_name indexes H_NAMES/H_WORDS
# below.  2 == -1 mod 3.
J_TABLE: dict[tuple[int, int], list[tuple[str, int]]] = {
    (1, 1): [("h1", 2)],
    (2, 2): [("h42", 2)],
    (2, 4): [("h4", 2), ("h42", 1)],
    (3, 3): [("h653", 2)],
    (3, 5): [("h65", 2), ("h653", 1)],
    (3, 6): [("h6", 2), ("h6535", 1)],
    (4, 4): [("h4", 2)],
    (5, 5): [("h65", 2)],
    (5, 6): [("h6", 2), ("h65", 1)],
    (6, 6): [("h6", 2)],
}

H_WORDS: dict[str, list[int]] = {
    "h1": [-1],
    "h4": [-4],
    "h42": [-4, -2],
    "h6": [-6],
    "h65": [-6, -5],
    "h653": [-6, -5, -3],
    "h6535": [-6, -5, -3, 5],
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
        require(full.is_file(), f"koubou157f iota-v2 pin missing file: {name}")
        require(full.stat().st_size == size,
                f"koubou157f iota-v2 pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou157f iota-v2 pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou157f_seedspan_triple4_v1_v2", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def blob_hex(seedspan: Any, value: Any) -> str:
    return (value[0] + value[1]).hex()


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    seedspan = load_seedspan()

    # FRZ-I0-c must already have PASSED; read (do not recompute) its GAP
    # verdict and bind it into this cert by content, but this script does
    # not proceed past a NEGATIVE verdict.
    require((ROOT / GAP_I0C_OUTPUT).is_file(),
            "FRZ-I0-c output missing; run search/koubou157f_iota_i0c_v1.g first")
    i0c = json.loads((ROOT / GAP_I0C_OUTPUT).read_text(encoding="utf-8"))
    i0c_sha = sha_file(ROOT / GAP_I0C_OUTPUT)
    provenance["gap_i0c_output"] = {
        "path": GAP_I0C_OUTPUT.as_posix(), "sha256": i0c_sha,
        "bytes": (ROOT / GAP_I0C_OUTPUT).stat().st_size,
    }
    require(i0c["schema"] == "koubou157f-iota-i0c/v1", "i0c schema")

    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    gap_out = json.loads((ROOT / GAP_REWRITE_OUTPUT).read_text(encoding="utf-8"))
    require(gap_out["all_roundtrip_pass"] and gap_out["all_adjacent_checks_pass"]
            and gap_out["all_iota_squared_pass"], "gap rewrite gates")
    pairs = gap_out["pairs"]
    iota_a_words: list[list[int]] = [None] * 6  # type: ignore[list-item]
    for row in gap_out["results"]:
        iota_a_words[row["component"] - 1] = [int(x) for x in row["iota_a_word"]]
    require(all(w is not None for w in iota_a_words), "missing iota a-word component")

    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    occurrences = lex["base_columns"]["occurrences"]
    require(len(occurrences) == 76, "occurrence count drift")

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/iota_column_action_v1.md sections 2-5",
        "input_provenance": provenance,
        "frz_i0c_gate": {
            "source": "ci/out/koubou157f_iota_i0c_v1.json (GAP, produced separately)",
            "size_Q4": i0c["q4_factor"]["size_Q4"],
            "size_Gamma_Q": i0c["q4_factor"]["size_Gamma_Q"],
            "q4_factor_pass": i0c["q4_factor"]["pass"],
            "size_Pi4": i0c["pi4_factor"]["size_Pi4"],
            "size_Gamma_Pi": i0c["pi4_factor"]["size_Gamma_Pi"],
            "pi4_factor_pass": i0c["pi4_factor"]["pass"],
            "overall_verdict_iota_descends_to_E4": i0c["verdict_iota_descends_to_E4"],
        },
    }

    if not i0c["verdict_iota_descends_to_E4"]:
        cert["preregistered"] = {
            "FRZ-I1prime-4_I0c": {"status": "NEGATIVE",
                "reason": "iota does not descend to E4 (|Gamma| != |E4| on "
                          "at least one factor); wall7 dies; FC-21-B4 "
                          "closes. First-class negative result; stopping "
                          "before S0-S4 per spec."}
        }
        cert["grade"] = "candidate; NEGATIVE terminal, no further steps run"
        write_cert(cert)
        print("KOUBOU157F_IOTA_V2_NEGATIVE (I0-c failed); stopped, cert written.")
        return 0

    # -----------------------------------------------------------------
    # S0: eval(section_word) == element_hex for all 76 occurrences.
    # -----------------------------------------------------------------
    s0_failures = []
    for row in occurrences:
        value = e4.eval(row["section_word"])
        got = blob_hex(seedspan, value)
        if got != row["element_hex"]:
            s0_failures.append({"relator_index": row["relator_index"],
                                 "component": row["component"],
                                 "expected": row["element_hex"], "got": got})
    s0_pass = len(s0_failures) == 0
    require(s0_pass, f"S0 evaluation-route check failed: {s0_failures[:3]}")

    # -----------------------------------------------------------------
    # S1: materialize the 7 h-elements (words + E4 values), and their
    # iota-images (via substitution, never sign negation).
    # -----------------------------------------------------------------
    h_values = {name: e4.eval(word) for name, word in H_WORDS.items()}
    iota_h_words = {name: seedspan.word_substitute(word, iota_a_words)
                     for name, word in H_WORDS.items()}
    iota_h_values = {name: e4.eval(word) for name, word in iota_h_words.items()}

    # Falsifier repair 2026-08-21, item 7 (dummy sentinels closing the
    # D1/D3/P13-class blind spots the falsifier's mutation battery found):
    # a degenerate/collapsed input (all h trivial, or h's not pairwise
    # distinct) could otherwise sail through the rest of this script
    # producing a hollow but internally "consistent" PASS.  Assert the 7
    # h-elements are pairwise distinct and none is the E4 identity.
    require(len(set(h_values.values())) == 7,
            "the 7 h-elements are not pairwise distinct (degenerate J input)")
    require(e4.identity not in h_values.values(),
            "at least one h-element is the E4 identity (degenerate J input)")

    # -----------------------------------------------------------------
    # J . iota_*(J) matrix-identity canary over the group ring F3[E4]
    # (numeric instantiation; the abstract ZF-level identity was verified
    # by the mathematician separately -- this is the implementer-level
    # concrete re-check requested before use).
    # -----------------------------------------------------------------
    def ring_entry_from_table(entry: list[tuple[str, int]], iota: bool) -> dict[Any, int]:
        out: dict[Any, int] = defaultdict(int)
        for name, coeff in entry:
            g = iota_h_values[name] if iota else h_values[name]
            out[g] = (out[g] + coeff) % 3
        return {g: c for g, c in out.items() if c}

    J_ring = {(i, j): ring_entry_from_table(J_TABLE.get((i, j), []), iota=False)
              for i in range(1, 7) for j in range(1, 7)}
    iotaJ_ring = {(i, j): ring_entry_from_table(J_TABLE.get((i, j), []), iota=True)
                  for i in range(1, 7) for j in range(1, 7)}

    # Falsifier repair 2026-08-21, item 7: assert the 4 off-diagonal J
    # entries (the actual component-mixing terms; a J degenerated to
    # diagonal-only, as in the falsifier's D1 mutation probe, silently
    # collapses iota_col to a non-mixing map) are genuinely nonzero group-
    # ring elements.
    OFF_DIAGONAL_J_ENTRIES = [(2, 4), (3, 5), (3, 6), (5, 6)]
    require(all(J_ring[key] for key in OFF_DIAGONAL_J_ENTRIES),
            f"an off-diagonal J entry is the zero group-ring element (degenerate J): "
            f"{[key for key in OFF_DIAGONAL_J_ENTRIES if not J_ring[key]]}")

    def ring_mul_matrices(A: dict[tuple[int, int], dict[Any, int]],
                           B: dict[tuple[int, int], dict[Any, int]]) -> dict[tuple[int, int], dict[Any, int]]:
        out: dict[tuple[int, int], dict[Any, int]] = {}
        for i in range(1, 7):
            for l in range(1, 7):
                acc: dict[Any, int] = defaultdict(int)
                for j in range(1, 7):
                    for g, cg in A[(i, j)].items():
                        for h, ch in B[(j, l)].items():
                            prod = e4.mul(g, h)
                            acc[prod] = (acc[prod] + cg * ch) % 3
                out[(i, l)] = {g: c for g, c in acc.items() if c}
        return out

    product = ring_mul_matrices(iotaJ_ring, J_ring)
    identity_ok = True
    identity_detail = {}
    for i in range(1, 7):
        for l in range(1, 7):
            entry = product[(i, l)]
            expected = {e4.identity: 1} if i == l else {}
            ok = entry == expected
            identity_detail[f"{i},{l}"] = ok
            identity_ok = identity_ok and ok
    require(identity_ok, "iota_*(J).J != I_6 numerically in F3[E4] (canary failed)")

    # -----------------------------------------------------------------
    # S2: 38 distinct occurrence elements' iota-images via route (d), and
    # X3: the section_word collisions still agree after iota.
    # -----------------------------------------------------------------
    distinct_words: dict[tuple[int, ...], str] = {}
    word_to_blob: dict[tuple[int, ...], str] = {}
    blob_to_words: dict[str, set[tuple[int, ...]]] = defaultdict(set)
    for row in occurrences:
        w = tuple(row["section_word"])
        distinct_words[w] = row["element_hex"]
        word_to_blob[w] = row["element_hex"]
        blob_to_words[row["element_hex"]].add(w)

    require(len(distinct_words) == 46, f"expected 46 distinct section_words, got {len(distinct_words)}")
    require(len(blob_to_words) == 38, f"expected 38 distinct blobs, got {len(blob_to_words)}")

    iota_of_blob: dict[str, str] = {}
    word_for_blob: dict[str, tuple[int, ...]] = {}
    for w, blob in word_to_blob.items():
        if blob not in word_for_blob:
            word_for_blob[blob] = w
        iw = seedspan.word_substitute(list(w), iota_a_words)
        iv = e4.eval(iw)
        ib = blob_hex(seedspan, iv)
        if blob in iota_of_blob:
            require(iota_of_blob[blob] == ib,
                    f"route(d) gave inconsistent iota image for the same blob via a different word: {blob}")
        else:
            iota_of_blob[blob] = ib

    collisions = {blob: sorted(["".join(str(x) for x in w) for w in words])
                  for blob, words in blob_to_words.items() if len(words) > 1}
    x3_pass = True
    x3_detail = []
    for blob, words in blob_to_words.items():
        if len(words) < 2:
            continue
        images = set()
        for w in words:
            iw = seedspan.word_substitute(list(w), iota_a_words)
            images.add(blob_hex(seedspan, e4.eval(iw)))
        ok = len(images) == 1
        x3_pass = x3_pass and ok
        x3_detail.append({"blob": blob, "word_count": len(words), "iota_images_agree": ok})
    require(x3_pass, f"X3 (collision agreement after iota) failed: "
            f"{[d for d in x3_detail if not d['iota_images_agree']]}")

    excess_word_count = len(distinct_words) - len(blob_to_words)
    require(excess_word_count == 8,
            f"expected 46-38=8 excess word->blob collapses, got {excess_word_count} "
            f"(across {len(collisions)} distinct colliding blobs)")

    # -----------------------------------------------------------------
    # S3: emit 196 pre-collection terms, collect into 11 image columns.
    # Also track a representative word per emitted (component,blob) so
    # canary X2 (apply the whole procedure again) can look iota up for
    # elements that only appear inside the image columns.
    # -----------------------------------------------------------------
    def emit_image_columns(occ_rows: list[dict[str, Any]],
                            iota_lookup_word: dict[str, tuple[int, ...]]) \
            -> tuple[dict[int, dict[tuple[int, str], int]], dict[tuple[int, str], tuple[int, ...]]]:
        pre: dict[int, list[tuple[int, str, int]]] = defaultdict(list)
        word_by_key: dict[tuple[int, str], tuple[int, ...]] = {}
        for row in occ_rows:
            k = row["relator_index"]
            i = row["component"]
            blob = row["element_hex"]
            c = row["coefficient"]
            gi_word = seedspan.word_substitute(list(iota_lookup_word[blob]), iota_a_words)
            for (jj, entry) in [(j, J_TABLE.get((i, j))) for j in range(1, 7)]:
                if not entry:
                    continue
                for name, m in entry:
                    new_word = tuple(gi_word) + tuple(H_WORDS[name])
                    new_value = e4.eval(list(new_word))
                    new_blob = blob_hex(seedspan, new_value)
                    coeff = (c * m) % 3
                    pre[k].append((jj, new_blob, coeff))
                    key = (jj, new_blob)
                    if key not in word_by_key:
                        word_by_key[key] = new_word
        cols: dict[int, dict[tuple[int, str], int]] = {}
        for k, terms in pre.items():
            acc: dict[tuple[int, str], int] = defaultdict(int)
            for jj, blob, coeff in terms:
                acc[(jj, blob)] = (acc[(jj, blob)] + coeff) % 3
            cols[k] = {key: v for key, v in acc.items() if v}
        return cols, word_by_key

    image_columns, word_by_key = emit_image_columns(occurrences, word_for_blob)
    total_pre_terms = sum(
        len([1 for row in occurrences if row["component"] == i]) * len(J_TABLE.get((i, j), []) or [])
        for i in range(1, 7) for j in range(1, 7)
    )
    require(total_pre_terms == 196, f"expected 196 pre-collection terms, got {total_pre_terms}")

    # -----------------------------------------------------------------
    # X1: d1 = 0 for every image column (theorem; implementation canary).
    # -----------------------------------------------------------------
    x1_pass = True
    x1_detail = {}
    for k, col in image_columns.items():
        sparse: dict[tuple[int, Any], int] = {}
        for (j, blob), coeff in col.items():
            perm = bytes.fromhex(blob[:288])
            pc = bytes.fromhex(blob[288:])
            sparse[(j, (perm, pc))] = coeff
        boundary = seedspan.d1(sparse, e4)
        ok = all(v % 3 == 0 for v in boundary.values())
        x1_detail[k] = ok
        x1_pass = x1_pass and ok
    require(x1_pass, f"X1 (d1=0) failed: {x1_detail}")

    # -----------------------------------------------------------------
    # X2: apply the SAME procedure to the image columns and demand exact
    # (byte-for-byte, up to F3 coefficients) recovery of the original 11
    # base columns (iota_col^2 = id).
    # -----------------------------------------------------------------
    original_columns: dict[int, dict[tuple[int, str], int]] = defaultdict(dict)
    for row in occurrences:
        key = (row["component"], row["element_hex"])
        original_columns[row["relator_index"]][key] = (
            original_columns[row["relator_index"]].get(key, 0) + row["coefficient"]) % 3
    original_columns = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in original_columns.items()}

    second_pass_rows = []
    for k, col in image_columns.items():
        for (j, blob), coeff in col.items():
            second_pass_rows.append({"relator_index": k, "component": j,
                                      "element_hex": blob, "coefficient": coeff})
    image_columns2, _ = emit_image_columns(second_pass_rows, word_by_key_to_blobword(word_by_key))

    x2_pass = (image_columns2 == original_columns)
    require(x2_pass, "X2 (iota_col^2 = id, byte-exact) failed -- "
            "falsifier repair 2026-08-21: this require() was MISSING "
            "(fail-open bug: x2_pass was computed but never asserted, so "
            "a false X2 would still write a _PASS-labeled cert and exit 0)")
    x2_detail = {"relators_matching": sum(1 for k in original_columns
                                           if image_columns2.get(k) == original_columns[k]),
                 "relators_total": len(original_columns)}

    all_canaries = s0_pass and identity_ok and x1_pass and x3_pass and x2_pass

    cert["s0_evaluation_route_check"] = {"all_76_pass": s0_pass}
    cert["j_matrix"] = {
        "table_source": "docs/notes/iota_column_action_v1.md section 2.3",
        "entry_count": sum(len(v) for v in J_TABLE.values()),
        "h_values_hex": {name: blob_hex(seedspan, v) for name, v in h_values.items()},
        "iota_h_values_hex": {name: blob_hex(seedspan, v) for name, v in iota_h_values.items()},
        "iota_star_J_times_J_equals_I6_numeric_in_F3E4": identity_ok,
        "identity_detail_by_ij": identity_detail,
        "note": "this is a concrete F3[E4] instantiation of the mathematician's "
                "abstract ZF-level identity (docs/notes/iota_column_action_v1.md "
                "section 2.2/8); both are recorded, not conflated",
    }
    cert["route_d_38_elements"] = {
        "distinct_section_words": len(distinct_words),
        "distinct_blobs": len(blob_to_words),
        "collision_count": len(collisions),
        "x3_collisions_agree_after_iota": x3_pass,
        "x3_detail": x3_detail,
    }
    cert["s3_emission"] = {
        "pre_collection_term_count": total_pre_terms,
        "image_column_nonzero_term_counts": {k: len(v) for k, v in image_columns.items()},
    }
    cert["canaries"] = {
        "X1_d1_zero_all_image_columns": x1_pass,
        "X1_detail_by_relator": x1_detail,
        "X2_iota_col_squared_is_identity_byte_exact": x2_pass,
        "X2_detail": x2_detail,
        "X3_section_word_collisions_agree_after_iota": x3_pass,
        "all_canaries_pass": all_canaries,
    }
    cert["beta_decomposition"] = {
        "status": "PASS by theorem (Corollary C2/C3, "
                  "docs/notes/iota_column_action_v1.md section 2.2); "
                  "no execution performed per commander instruction "
                  "2026-08-21 (\"旧 step 3b の述語は走らせるまでもなく成立\")",
        "statement": "im(D2^full) = W = W+ (+) W- with e_+ = 2(1+iota_col), "
                     "e_- = 2(1-iota_col) exact orthogonal idempotents in "
                     "char 3 (2^-1 = 2); beta in W iff beta+ in W+ and "
                     "beta- in W-",
    }
    cert["preregistered"] = {
        "FRZ-I1prime": {
            "I1prime-1_X1": {"predicted": "TRUE (theorem)", "result": x1_pass},
            "I1prime-2_X2": {"predicted": "TRUE (theorem + descent)", "result": x2_pass},
            "I1prime-3_X3": {"predicted": "TRUE", "result": x3_pass},
            "I1prime-4_I0c": {"predicted": "UNKNOWN (the only true fork)",
                               "result": i0c["verdict_iota_descends_to_E4"]},
            "I1prime-5_membership": {"predicted": "TRUE (theorem, measurement optional)",
                                       "result": "not measured (theorem per Corollary C2)"},
        },
        "wall7_verdict": "FIRES (2x, multiplicative with walls 1/2/6 per "
                         "screening spec section 6.1) -- I0-c PASSED and all "
                         "canaries PASSED" if all_canaries else
                         "BLOCKED pending canary failure investigation",
    }
    cert["grade"] = ("candidate; canonicalization NOT falsifier-reviewed. "
                      "I0-c is a machine-checked GAP fact (group-order "
                      "equality); the column-action chain rule (section 2.2) "
                      "and Corollary C2/C3 are the mathematician's proofs, "
                      "reproduced here only as numeric canaries in the "
                      "concrete quotient E4, not re-derived abstractly.")

    write_cert(cert)
    print(f"KOUBOU157F_IOTA_V2_PASS all_canaries={all_canaries} "
          f"x1={x1_pass} x2={x2_pass} x3={x3_pass} "
          f"j_identity={identity_ok} s0={s0_pass}")
    return 0


def word_by_key_to_blobword(word_by_key: dict[tuple[int, str], tuple[int, ...]]) -> dict[str, tuple[int, ...]]:
    # emit_image_columns's second call needs a {blob: word} lookup keyed only
    # by blob (component is redundant for word purposes: the word already
    # fully determines the element regardless of which column slot it sits
    # in).  word_by_key is keyed by (component, blob); collapse it.
    out: dict[str, tuple[int, ...]] = {}
    for (_j, blob), w in word_by_key.items():
        out.setdefault(blob, w)
    return out


def write_cert(cert: dict[str, Any]) -> None:
    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou157f_iota_v3_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")
    print(f"  output={out_path.as_posix()}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
