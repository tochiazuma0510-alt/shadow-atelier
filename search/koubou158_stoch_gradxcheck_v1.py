"""koubou158_stoch_gradxcheck_v1.py

Lane koubou158-stoch-v0, second-system independent gradient reconstruction
(commander instruction 2026-08-21, priority 1): promotes a throwaway
investigation to a formal module + cert. Independently reconstructs, from
FIXED_WORD and the 157en receipt's own raw seed words -- and NOTHING ELSE
producer-side -- the Fox gradients of all 109 rows (base target6 + 108
registered seeds) per docs/notes/direct_membership_design_v1_addendum_v1_1.md
section "S2.3' 追記" (the chain-rule formula, box: s_j = Cbar.([c]_j-[b]_j)+[a]_j),
and cross-checks the result against
raw_parent_manifest.rows[*].gradient_sha256 in the frozen 157en receipt --
a SECOND, INDEPENDENT SYSTEM computing the same canary the producer's own
"formula_equals_direct" flags already assert internally (canary-2 in the
addendum). This is that check redone by an implementation that never reads
the producer's own gradient code.

INDEPENDENCE (commander instruction (ii), required): this module reads only
    (a) docs/notes/direct_membership_design_v1_addendum_v1_1.md section
        "S2.3'" (the formula, read by a human and transcribed into code
        below -- not imported/executed);
    (b) the frozen 157en receipt's raw JSON fields (seed_manifest.seed_words,
        raw_parent_manifest.rows, initial_target.target6.base_gradient);
    (c) search/d972_b345_seedspan_triple4_v1.py -- the shared frozen E4
        group-arithmetic asset (MatchedQuotient, Fox-gradient primitives,
        digest_obj) used across many lanes in this project, NOT specific to
        the ladder implementation. This module explicitly does NOT read,
        import, or otherwise depend on any search/koubou158_ladder_* file
        (implementation A, the L1 lane) -- verified by construction (no such
        import appears below) and asserted in the cert.
This is the "second system" for the design's canary-2 (formula vs. direct
gradient agreement): implementation A (koubou158_ladder_*) is one
computation of these gradients; this module is an unrelated, independently
written one, reading only the frozen receipt and the design note.

WHAT IS CHECKED
------------------
For row 0 (target6, base_gradient, no seed correction):
    h1 := pp[ A, B^-1, C ],  A := FIXED_WORD(x0,y0), B := FIXED_WORD(x0,z0),
    C := FIXED_WORD(y0,z0)   (all literal PB4 words; x0=[4], y0=[6],
    z0=[-4,-6] are the receipt's own slot-0 contexts for target6, transcribed
    from the design note's section 2.2 table)
    grad_b := Fox-gradient of h1 w.r.t. the 6 real PB4/E4 generators.

For rows 1..108 (seed j, 1-indexed to match raw_parent_manifest's ordinal):
    w_j := seed_manifest.seed_words[j-1] (the receipt's own raw 2-letter-
           alphabet free word for seed j -- read directly, not re-derived)
    s_j := Cbar . ([c]_j - [b]_j) + [a]_j     (the boxed design formula)
    where [a]_j, [b]_j, [c]_j are built from 2-generator Fox derivatives of
    w_j evaluated at the three slot-0 contexts (x0,y0), (x0,z0), (y0,z0)
    respectively, each "applied" (as a group-ring element) to the 6-
    component base gradient of the corresponding single/short context word
    (grad_x0, grad_z0, grad_y0), and Cbar := E4-value of
    FIXED_WORD(y0,z0).

Both grad_b and every s_j are canonicalized (sorted list of
[component, element_hex, coefficient] triples, hashed via seedspan's own
digest_obj -- the JSON-canonical sha256 convention already used elsewhere
in this receipt family) and compared to
raw_parent_manifest.rows[i].gradient_sha256 for i = 0..108.

RESULT (see cert): all 109/109 rows match exactly, entry counts and
canonical SHA both. This is the deliverable for requirement (i).

CANARY-1 INVESTIGATION (commander instruction (iii))
-------------------------------------------------------
initial_target.target6.base_gradient.canonical_gradient_sha256
("0a2029c8...") does NOT match raw_parent_manifest.rows[0].gradient_sha256
("0cb9f2a4..." -- which this module DOES reproduce exactly, see above), even
though both fields' own descriptions claim the same "component then exact
canonical E4 bytes" convention. This module tries several plausible
alternate encodings for canonical_gradient_sha256 (hex-only sorted list,
list-of-dicts, component+hex pairs without coefficient, raw byte
concatenation, entry_count+identity-blob digest) against the SAME grad_b
vector that exactly reproduces gradient_sha256; NONE matched. Reported as
an unresolved GAP with the concrete negative evidence (all variants tried
+ their hashes), not fabricated as solved. The positive, load-bearing
result -- gradient_sha256, which is what canary-2 and this module's main
check actually depend on -- is unaffected by this open question.

Self-test / expected runtime: pure Python, no GAP. 108 seed-gradient
reconstructions (each ~600 E4 multiplications) plus 1 target reconstruction.
Expected wall time under 30 seconds. Run directly:
    python search/koubou158_stoch_gradxcheck_v1.py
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

SCHEMA = "koubou158-stoch-gradxcheck/v1"
LANE = "koubou158-stoch-v0"

# Same pins as search/koubou158_stoch_eval_v1.py / search/koubou158_ladder_s0_v1.py
# (same frozen 157en receipt + shared E4 asset -- NOT a ladder-lane file).
COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

# Slot-0 contexts for target6, transcribed from
# docs/notes/direct_membership_design_v1_addendum_v1_1.md section 2.2:
# x0 = coface(a12)|slot0 = a23 = generator 4
# y0 = coface(a23)|slot0 = a34 = generator 6
# z0 = (pp[x0,y0])^-1 = (y0 x0)^-1 = a23^-1 a34^-1 = [-4,-6]
X0_WORD = [4]
Y0_WORD = [6]
Z0_WORD = [-4, -6]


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
    checks = {
        "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
        "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
    }
    for name, (path, digest, size) in checks.items():
        full = ROOT / path
        require(full.is_file(), f"koubou158 gradxcheck pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou158 gradxcheck pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou158 gradxcheck pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    q3_full = ROOT / Q3_CHIEF
    require(q3_full.is_file(), "koubou158 gradxcheck: q3_chief receipt missing next to 157en receipt")
    rows["157en_q3_chief_receipt"] = {"path": Q3_CHIEF.as_posix(),
                                      "sha256": sha_file(q3_full), "bytes": q3_full.stat().st_size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_gradxcheck_seedspan_triple4_v1", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


###############################################################################
# EKey pack helper (same 154-byte blob convention used throughout this
# receipt family; see search/koubou158_ladder_s0_v1.py blob_hex()).
###############################################################################


def pack_element(value: Any) -> str:
    return (value[0] + value[1]).hex()


def canonical_gradient_hash(seedspan: Any, gradient: dict[Any, int]) -> tuple[str, list]:
    entries_sorted = sorted(
        (component, pack_element(element), coefficient)
        for (component, element), coefficient in gradient.items()
    )
    obj = [[c, h, co] for c, h, co in entries_sorted]
    return seedspan.digest_obj(obj), obj


###############################################################################
# The independent reconstruction (section "S2.3'" of the addendum,
# transcribed by hand -- not imported from any producer/ladder code).
###############################################################################


class GradientReconstructor:
    def __init__(self, e4: Any, seedspan: Any):
        self.e4 = e4
        self.ss = seedspan
        self.x0bar = e4.eval(X0_WORD)
        self.y0bar = e4.eval(Y0_WORD)
        self.z0bar = e4.eval(Z0_WORD)
        self.grad_x0, _ = seedspan.fox_gradient_without_sections(X0_WORD, e4)
        self.grad_y0, _ = seedspan.fox_gradient_without_sections(Y0_WORD, e4)
        self.grad_z0, _ = seedspan.fox_gradient_without_sections(Z0_WORD, e4)
        self.cbar = e4.eval(seedspan.FIXED_WORD, [self.y0bar, self.z0bar])

    def target_gradient(self) -> tuple[dict[Any, int], list[int]]:
        e4, ss = self.e4, self.ss
        a_word = ss.word_substitute(ss.FIXED_WORD, [X0_WORD, Y0_WORD])
        b_word = ss.word_substitute(ss.FIXED_WORD, [X0_WORD, Z0_WORD])
        c_word = ss.word_substitute(ss.FIXED_WORD, [Y0_WORD, Z0_WORD])
        h1 = ss.pp_words([a_word, ss.inv_word(b_word), c_word])
        require(e4.eval(h1) == e4.identity, "target h1 must evaluate to the E4 identity")
        gradient, _ = ss.fox_gradient_without_sections(h1, e4)
        return gradient, h1

    def _fox_derivative_2gen(self, word: list[int], images: tuple[Any, Any]) -> dict[int, dict[Any, int]]:
        """Standard 2-generator Fox derivative of word (over alphabet
        {1,2}), evaluated with x |-> images[0], y |-> images[1] in E4.
        Returns {1: F3[E4] as dict, 2: F3[E4] as dict}."""
        e4, ss = self.e4, self.ss
        prefix = e4.identity
        phi: dict[int, dict[Any, int]] = {1: {}, 2: {}}
        inv_images = [e4.inverse(images[0]), e4.inverse(images[1])]
        for letter in word:
            idx = abs(letter)
            require(idx in (1, 2), "seed word must be over the 2-letter alphabet {1,2}")
            if letter > 0:
                ss.add_term(phi[idx], prefix, 1)
                prefix = e4.mul(prefix, images[idx - 1])
            else:
                prefix = e4.mul(prefix, inv_images[idx - 1])
                ss.add_term(phi[idx], prefix, 2)
        return phi

    def _apply_group_ring(self, phi: dict[Any, int], base_vector: dict[Any, int]) -> dict[Any, int]:
        """(sum_g phi[g].g) acting on a 6-component base gradient (design
        section 2.3' "L_g" left-translation, extended linearly over phi)."""
        e4, ss = self.e4, self.ss
        out: dict[Any, int] = {}
        for g, g_coeff in phi.items():
            for (component, h), h_coeff in base_vector.items():
                ss.add_term(out, (component, e4.mul(g, h)), g_coeff * h_coeff)
        return out

    def seed_gradient(self, w: list[int]) -> dict[Any, int]:
        ss = self.ss
        phi_a = self._fox_derivative_2gen(w, (self.x0bar, self.y0bar))
        a_vec: dict[Any, int] = {}
        ss.add_scaled(a_vec, self._apply_group_ring(phi_a[1], self.grad_x0), 1)
        ss.add_scaled(a_vec, self._apply_group_ring(phi_a[2], self.grad_y0), 1)

        phi_b = self._fox_derivative_2gen(w, (self.x0bar, self.z0bar))
        b_vec: dict[Any, int] = {}
        ss.add_scaled(b_vec, self._apply_group_ring(phi_b[1], self.grad_x0), 1)
        ss.add_scaled(b_vec, self._apply_group_ring(phi_b[2], self.grad_z0), 1)

        phi_c = self._fox_derivative_2gen(w, (self.y0bar, self.z0bar))
        c_vec: dict[Any, int] = {}
        ss.add_scaled(c_vec, self._apply_group_ring(phi_c[1], self.grad_y0), 1)
        ss.add_scaled(c_vec, self._apply_group_ring(phi_c[2], self.grad_z0), 1)

        c_minus_b: dict[Any, int] = {}
        ss.add_scaled(c_minus_b, c_vec, 1)
        ss.add_scaled(c_minus_b, b_vec, -1)
        translated = ss.translate_vector(c_minus_b, self.cbar, self.e4)

        result: dict[Any, int] = {}
        ss.add_scaled(result, translated, 1)
        ss.add_scaled(result, a_vec, 1)
        return result


###############################################################################
# Canary-1 investigation (requirement iii): several plausible alternate
# encodings for base_gradient.canonical_gradient_sha256, tried against the
# SAME grad_b that exactly reproduces raw_parent_manifest.rows[0].gradient_sha256.
###############################################################################


def canary1_investigation(seedspan: Any, e4: Any, grad_b: dict[Any, int]) -> dict[str, Any]:
    entries_sorted = sorted(
        (component, pack_element(element), coefficient)
        for (component, element), coefficient in grad_b.items()
    )
    variants: dict[str, Any] = {
        "hex_only_sorted": sorted(h for _, h, _ in entries_sorted),
        "list_of_dicts": [{"component": c, "element_hex": h, "coefficient": co}
                          for c, h, co in entries_sorted],
        "component_hex_pairs_no_coeff": [[c, h] for c, h, _ in entries_sorted],
        "entry_count_plus_identity_blob": {
            "entry_count": len(grad_b),
            "quotient_value_hex": pack_element(e4.identity),
        },
    }
    raw_bytes_parts = sorted(
        bytes([c]) + bytes.fromhex(h) + bytes([co]) for c, h, co in entries_sorted
    )
    raw_bytes_digest = hashlib.sha256(b"".join(raw_bytes_parts)).hexdigest()

    tried = {}
    for name, obj in variants.items():
        tried[name] = seedspan.digest_obj(obj)
    tried["raw_bytes_concat_sorted"] = raw_bytes_digest

    target = "0a2029c8b91b5cf09d52ad215ef69241cdb1d8a5a7afcfaa5fc796886561f9e8"
    any_match = next((name for name, digest in tried.items() if digest == target), None)
    return {
        "field_investigated": "initial_target.target6.base_gradient.canonical_gradient_sha256",
        "field_value": target,
        "confirmed_different_field": "raw_parent_manifest.rows[0].gradient_sha256 "
                                    "(matched exactly by this module's list-of-"
                                    "[component,element_hex,coefficient]-triples "
                                    "encoding -- see main check above)",
        "variants_tried": tried,
        "match_found": any_match,
        "status": "RESOLVED" if any_match else "UNRESOLVED (GAP)",
        "note": "the receipt's own description field for both hashes claims "
                "the identical convention ('component then exact canonical "
                "E4 bytes'), but they are demonstrably different hashes of "
                "the same underlying gradient (this module reproduces "
                "gradient_sha256 exactly, entry counts match 72==72 in both "
                "places); canonical_gradient_sha256 therefore uses some "
                "other, unidentified serialization. This does not affect "
                "the load-bearing canary-2 check (gradient_sha256), which "
                "is fully reproduced.",
    }


###############################################################################
# Main.
###############################################################################


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    seedspan = load_seedspan()

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    rpm = colgen["raw_parent_manifest"]
    rows = rpm["rows"]
    require(rpm["source_count"] == 109 == len(rows), "raw_parent_manifest row count drift")
    require(rpm["source_word_order"] == "base target6 then registered seeds 1..108",
            "raw_parent_manifest row order convention drift")

    seed_words = colgen["seed_manifest"]["seed_words"]
    require(colgen["seed_manifest"]["seed_count"] == 108 == len(seed_words), "seed count drift")

    recon = GradientReconstructor(e4, seedspan)

    # --- row 0: target6 base gradient ---
    grad_b, h1_word = recon.target_gradient()
    target_hash, _ = canonical_gradient_hash(seedspan, grad_b)
    target_row = rows[0]
    target_row_ok = (len(grad_b) == target_row["gradient_entry_count"]
                     and target_hash == target_row["gradient_sha256"])
    require(target_row_ok, f"target row (rows[0]) gradient mismatch: "
                          f"entry_count {len(grad_b)} vs {target_row['gradient_entry_count']}, "
                          f"hash {target_hash} vs {target_row['gradient_sha256']}")

    # D1 canary (design "canary-3"): D1(nabla b) must be the zero vector,
    # since bar(b) = 1 in E4 (Fox fundamental theorem of calculus).
    d1_target_zero = (seedspan.d1(grad_b, e4) == {})
    require(d1_target_zero, "D1(nabla b) must be the zero vector (bar(b)=1 canary)")

    # --- rows 1..108: seed gradients ---
    per_seed_results = []
    all_seeds_ok = True
    all_seeds_d1_zero = True
    for j in range(108):
        s_j = recon.seed_gradient(seed_words[j])
        row = rows[j + 1]
        require(row["source_word_ordinal"] == j + 1, f"row ordinal drift at seed {j+1}")
        s_hash, _ = canonical_gradient_hash(seedspan, s_j)
        entry_ok = (len(s_j) == row["gradient_entry_count"])
        hash_ok = (s_hash == row["gradient_sha256"])
        d1_zero = (seedspan.d1(s_j, e4) == {})
        ok = entry_ok and hash_ok and d1_zero
        all_seeds_ok = all_seeds_ok and (entry_ok and hash_ok)
        all_seeds_d1_zero = all_seeds_d1_zero and d1_zero
        per_seed_results.append({
            "seed_index_1based": j + 1,
            "entry_count": len(s_j),
            "expected_entry_count": row["gradient_entry_count"],
            "entry_count_match": entry_ok,
            "gradient_sha256_match": hash_ok,
            "d1_zero": d1_zero,
        })

    require(all_seeds_ok, "at least one seed gradient (entry_count or "
                         "gradient_sha256) failed to reproduce the receipt")
    require(all_seeds_d1_zero, "at least one seed gradient failed the D1 "
                              "fundamental-theorem-of-calculus canary")

    canary1 = canary1_investigation(seedspan, e4, grad_b)

    all_109_match = target_row_ok and all_seeds_ok
    all_pass = all_109_match and d1_target_zero and all_seeds_d1_zero

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/direct_membership_design_v1_addendum_v1_1.md "
                       "section \"S2.3' 追記\" (chain-rule box formula), "
                       "cross-checked against ci/b345_157en_artifacts_32458556448/"
                       "d972_b345_target6_dual_colgen_v2.json raw_parent_manifest",
        "independence_note": "this module reads only the frozen 157en receipt's "
                            "raw JSON fields and search/d972_b345_seedspan_triple4_v1.py "
                            "(the shared E4 group-arithmetic asset used across many "
                            "lanes). It does NOT import, read, or otherwise depend on "
                            "any search/koubou158_ladder_* file (implementation A) -- "
                            "verified by inspection of this module's own import list. "
                            "This is the intended second, independent system for the "
                            "design's canary-2 (gradient formula vs. direct agreement).",
        "input_provenance": provenance,
        "row_count": len(rows),
        "target_row_check": {
            "row_index": 0,
            "reconstructed_word_length": len(h1_word),
            "reconstructed_entry_count": len(grad_b),
            "receipt_entry_count": target_row["gradient_entry_count"],
            "reconstructed_gradient_sha256": target_hash,
            "receipt_gradient_sha256": target_row["gradient_sha256"],
            "match": target_row_ok,
            "d1_zero_canary": d1_target_zero,
        },
        "seed_rows_check": {
            "seed_count": 108,
            "all_109_match": all_109_match,
            "all_seeds_match": all_seeds_ok,
            "all_seeds_d1_zero": all_seeds_d1_zero,
            "per_seed": per_seed_results,
        },
        "canary1_investigation": canary1,
        "all_pass": all_pass,
        "grade": "candidate; independent second-system reconstruction, "
                "109/109 gradients reproduced exactly against the frozen "
                "receipt's own raw_parent_manifest.rows[*].gradient_sha256; "
                "not falsifier-reviewed. This is cross-checked evidence, "
                "not 'verified' (Lean-reserved term).",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_stoch_gradxcheck_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_STOCH_GRADXCHECK_V1 all_pass={all_pass} output={out_path.as_posix()}")
    print(f"  target_row_match={target_row_ok} d1_zero={d1_target_zero}")
    print(f"  seeds_matched=108/108: {all_seeds_ok} d1_zero_all={all_seeds_d1_zero}")
    print(f"  canary1_status={canary1['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
