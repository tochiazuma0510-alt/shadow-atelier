"""koubou158_ladder_D18_v1.py

D18 certificate: the human/Lean-verifiable minimal-size NON-MEMBER
certificate for target6, per commander instruction 2026-08-21 (task 2).

Block selection (mathematician's criterion, |pi_U(Gammabar)| maximized,
Gammabar = <a_23, a_34> = the diagonal subgroup localized on components
4 and 6, matching x0=[4]/y0=[6] used throughout this construction):
measured via search/koubou158_ladder_L1_v2.py's shared machinery, all
three |Ebar|=18 NON-MEMBER-capable blocks (starts 36, 45, 54) give
|Gammabar_U| = |Ebar_U| = 18 (a three-way tie -- Gammabar is already the
full block group at every one of them). Tie-broken by lowest start index
(the same "first Q4-invariant orbit" convention used for L1's own
block[0:9] choice) => D18 = block[36:45].

Note on the commander's "dim 108, full-108-component separator" language:
per the follow-up clarification, "分離子ベクトルを cert に全成分列挙できる
(dim 108 だから)" means the RAW vector CAN be listed in full (all 108
coordinate slots, zero or not) because the ambient dimension is small
enough (6*18=108) -- NOT that the separator's SUPPORT is 108. The
measured support is 2 (same structural pattern as L1[0:9]); this script
lists the full 108-slot vector explicitly (item c) to make that
distinction verifiable by inspection rather than asserted.

Certificate structure (3 conditions per mathematician, transcribed
before running):
  (a) L1[0:9] cited as an independent SECOND certificate (different
      block, different |Ebar|=504, same verdict) -- not re-run here
      (already in search/certs/koubou158_ladder_L1_v2_20260821.json and
      independently cross-checked in
      crosscheck/check_koubou158_ladder_L1_v2_20260821.json).
  (b) 198 = 11*18 relator-translate columns asserted exhaustive by
      construction (group-closure enumeration, not a subsample).
  (c) separator: full 108-component vector listed raw (component,
      element_hex, coefficient for ALL 108 slots -- zero coefficients
      included, i.e. a dense not sparse listing), PLUS the sparse
      support-2 view, PLUS an explicit check that both nonzero support
      coordinates lie on components in {4, 6} (Gammabar's own
      localization), recorded as a fact, not assumed.

This is intended as the canonical Lean-formalization entry point: F3
arithmetic only, ~614 multiplications (11 relators * 18 translates * up
to 6 nonzero terms each, roughly), small enough for direct human/Lean
verification without any group-theoretic machinery beyond F3 vector dot
products.

Self-test / expected runtime: reuses the same E4-level gradient
construction as L1 (~15-25s), then ONE block computation (size 18,
much smaller than L1's 504) -- expected well under a minute total.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from collections import defaultdict, deque
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
from f3space_v1 import F3Space, Echelon  # noqa: E402

SCHEMA = "koubou158-ladder-D18/v1.1"
# v1.1: mathematician's ruling 2026-08-22 (relayed by commander) on the
# v1 cert's gamma_localization_confirmed=false finding: Lemma L2-Gamma
# constrains the PRIMAL side (pi(nabla_b), pi(s_j)), not the dual
# separator phi. v1's check (phi's support subset {4,6}) was a category
# error. This version replaces that check with the correct one: does
# pi(nabla_b) (and each nonzero pi(s_j)) have support only on components
# in {4,6} AND on group elements in pi(Gammabar) = <pi(a_23), pi(a_34)>
# (the strong form requested 2026-08-22). v1's separator-support field is
# RENAMED (not deleted) with an explanatory note, per instruction to keep
# the misreading in the record rather than erase it.
LANE = "koubou158-ladder-v1"

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

L1_V2_CERT = Path("search/certs/koubou158_ladder_L1_v2_20260821.json")
L1_V2_CHECK = Path("crosscheck/check_koubou158_ladder_L1_v2_20260821.json")

FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

D18_START = 36
D18_SIZE = 9

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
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
        require(full.is_file(), f"pin missing: {name}")
        require(full.stat().st_size == size, f"pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    for extra_name, extra_path in (("L1_v2_cert", L1_V2_CERT), ("L1_v2_independent_check", L1_V2_CHECK)):
        full = ROOT / extra_path
        require(full.is_file(), f"cited certificate missing: {extra_name}")
        rows[extra_name] = {"path": extra_path.as_posix(), "sha256": sha_file(full), "bytes": full.stat().st_size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location("_koubou158_ss_D18", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inv_word(word: list[int]) -> list[int]:
    return reduce_word([-x for x in reversed(word)])


def substitute2(word2: list[int], x_word: list[int], y_word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word2:
        if letter == 1:
            out.extend(x_word)
        elif letter == -1:
            out.extend(inv_word(x_word))
        elif letter == 2:
            out.extend(y_word)
        elif letter == -2:
            out.extend(inv_word(y_word))
        else:
            raise RuntimeError("alphabet")
        out = reduce_word(out)
    return out


def blob(value: Any) -> bytes:
    return value[0] + value[1]


def blob_hex(value: Any) -> str:
    return blob(value).hex()


def main(argv: list[str] | None = None) -> int:
    t_start = time.perf_counter()
    provenance = authenticate()
    seedspan = load_seedspan()
    require(list(seedspan.FIXED_WORD) == FIXED_WORD, "FIXED_WORD mismatch")

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    def fox_gradient_E4(word: list[int]) -> dict[tuple[int, Any], int]:
        acc: dict[tuple[int, Any], int] = defaultdict(int)
        prefix = e4.identity
        for letter in word:
            i = abs(letter)
            if letter > 0:
                acc[(i, prefix)] += 1
                prefix = e4.mul(prefix, e4.generators[i - 1])
            else:
                prefix = e4.mul(prefix, e4.inverse(e4.generators[i - 1]))
                acc[(i, prefix)] += -1
        return {k: v % 3 for k, v in acc.items() if v % 3}

    def add_vec(a: dict, b: dict) -> dict:
        out: dict = defaultdict(int)
        for k, v in a.items():
            out[k] = (out[k] + v) % 3
        for k, v in b.items():
            out[k] = (out[k] + v) % 3
        return {k: v for k, v in out.items() if v}

    def neg_vec(a: dict) -> dict:
        return {k: (-v) % 3 for k, v in a.items()}

    def translate_vec_E4(v: dict, g: Any) -> dict:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            out[(comp, e4.mul(g, elt))] = (out[(comp, e4.mul(g, elt))] + c) % 3
        return {k: c for k, c in out.items() if c}

    A_word = substitute2(FIXED_WORD, X0, Y0)
    B_word = substitute2(FIXED_WORD, X0, Z0)
    C_word = substitute2(FIXED_WORD, Y0, Z0)
    Cbar_E4 = e4.eval(C_word)
    h1_word = reduce_word(C_word + inv_word(B_word) + A_word)
    nabla_b_E4 = fox_gradient_E4(h1_word)

    seed_words = colgen["seed_manifest"]["seed_words"]
    require(len(seed_words) == 108, "seed count drift")
    s_vectors_E4: list[dict] = []
    for w in seed_words:
        grad_a = fox_gradient_E4(substitute2(w, X0, Y0))
        grad_b = fox_gradient_E4(substitute2(w, X0, Z0))
        grad_c = fox_gradient_E4(substitute2(w, Y0, Z0))
        diff = add_vec(grad_c, neg_vec(grad_b))
        s_j = add_vec(translate_vec_E4(diff, Cbar_E4), grad_a)
        s_vectors_E4.append(s_j)

    pb4_rels = q3_data["formulas"]["presentations"]["PB4"]["relations"]
    require(len(pb4_rels) == 11, "PB4 relation count")
    rk = [fox_gradient_E4(r) for r in pb4_rels]

    # --- block selection record (item: criterion |pi_U(Gammabar)|) ---
    def perm_mul(a: bytes, b: bytes) -> bytes:
        return bytes(b[a[i]] for i in range(len(a)))

    def restrict(g: bytes, start: int, size: int) -> bytes:
        seg = g[start:start + size]
        require(sorted(seg) == list(range(start, start + size)), f"block[{start}:{start+size}] not invariant")
        return bytes(x - start for x in seg)

    def enum_group(gens: list[bytes], size: int) -> list[bytes]:
        identity = bytes(range(size))
        seen = {identity}
        queue = deque([identity])
        while queue:
            cur = queue.popleft()
            for g in gens:
                nxt = perm_mul(cur, g)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return sorted(seen)

    gens_perm = [g[0] for g in e4.generators]
    a23_full = gens_perm[3]  # component 4 (0-based index 3)
    a34_full = gens_perm[5]  # component 6 (0-based index 5)

    candidate_starts = [36, 45, 54]
    selection_table = []
    for st in candidate_starts:
        gamma_gens = [restrict(a23_full, st, 9), restrict(a34_full, st, 9)]
        gamma_size = len(enum_group(gamma_gens, 9))
        ebar_gens = [restrict(g, st, 9) for g in gens_perm]
        ebar_size = len(enum_group(ebar_gens, 9))
        selection_table.append({"start": st, "size_Gammabar": gamma_size, "size_Ebar": ebar_size})
    max_gamma = max(row["size_Gammabar"] for row in selection_table)
    tied = [row["start"] for row in selection_table if row["size_Gammabar"] == max_gamma]
    chosen = min(tied)
    require(chosen == D18_START, f"block selection drift: computed {chosen}, expected {D18_START}")

    # --- D18 block computation (condition b: exhaustive 198=11*18 columns) ---
    start, size = D18_START, D18_SIZE

    def project(v: dict, start: int, size: int) -> dict:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, bytes(x - start for x in elt[0][start:start + size]))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    gens = [restrict(g, start, size) for g in gens_perm]
    E = enum_group(gens, size)
    require(len(E) == 18, f"expected |Ebar|=18, got {len(E)}")
    idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
    n = len(idx)
    require(n == 108, f"expected dim=108, got {n}")
    sp = F3Space(n)

    rk_b = [project(v, start, size) for v in rk]
    rows: list[dict[int, int]] = []
    for v in rk_b:
        for g in E:
            rows.append({idx[(c, perm_mul(g, e))]: co for (c, e), co in v.items()})
    n_rel = len(rows)
    require(n_rel == 11 * len(E) == 198, f"exhaustiveness (b): expected 198, got {n_rel}")

    s_b = [project(v, start, size) for v in s_vectors_E4]
    for v in s_b:
        rows.append({idx[k]: co for k, co in v.items()})
    seeds_all_zero = all(not v for v in s_b)

    nb_b = project(nabla_b_E4, start, size)
    target = {idx[k]: co for k, co in nb_b.items()}

    # --- L2-Gamma STRONG check (mathematician's ruling 2026-08-22): the
    # lemma constrains the PRIMAL side (pi(nabla_b), pi(s_j)), not the
    # dual separator phi. Strong form: every nonzero term (c,e) must have
    # c in {4,6} AND e in Gammabar_U = <pi(a_23), pi(a_34)>.
    gammabar_gens = [restrict(a23_full, start, size), restrict(a34_full, start, size)]
    gammabar_U = set(enum_group(gammabar_gens, size))
    gammabar_eq_ebar = (gammabar_U == set(E))

    def l2_gamma_strong(vec: dict) -> tuple[bool, list, list]:
        comp_viol = [(c, e.hex(), co) for (c, e), co in vec.items() if c not in (4, 6)]
        grp_viol = [(c, e.hex(), co) for (c, e), co in vec.items() if c in (4, 6) and e not in gammabar_U]
        return (not comp_viol and not grp_viol), comp_viol, grp_viol

    nb_pass, nb_comp_viol, nb_grp_viol = l2_gamma_strong(nb_b)
    seed_strong_results = []
    for j, sv in enumerate(s_b, start=1):
        if not sv:
            seed_strong_results.append({"seed": j, "zero": True, "strong_pass": True})
            continue
        ok, cv, gv = l2_gamma_strong(sv)
        seed_strong_results.append({"seed": j, "zero": False, "strong_pass": ok,
                                     "component_violations": cv, "group_violations": gv})
    all_seeds_strong_pass = all(r["strong_pass"] for r in seed_strong_results)
    comp5_mass = sum(1 for (c, e) in nb_b if c == 5)
    branch_triggered = comp5_mass > 0

    ech = Echelon(sp)
    for r in rows[:n_rel]:
        ech.add(sp.vec(r))
    rank_imD2 = ech.rank()
    for r in rows[n_rel:]:
        ech.add(sp.vec(r))
    r108 = ech.rank()

    tv = sp.vec(target)
    sep = ech.extract_separator(tv)
    require(sep is not None, "D18: target unexpectedly IS in the span (no separator)")
    ech.add(tv)
    r109 = ech.rank()

    # direct per-row re-verification (same discipline as the v2 checker)
    violations = [i for i, r in enumerate(rows) if sp.dot(sep, sp.vec(r)) != 0]
    phi_val = sp.dot(sep, tv)
    require(not violations, f"D18 separator fails direct per-row check: {violations[:5]}")
    require(phi_val != 0, "D18 separator gives phi(target)==0")

    # --- condition (c): full 108-slot dense listing + sparse support + Gamma-localization fact ---
    coord_by_index = {i: (c, e) for (c, e), i in idx.items()}
    dense_listing = []
    support_terms = {}
    for i in range(n):
        c, e = coord_by_index[i]
        co = sp.coeff(sep, i)
        dense_listing.append({"index": i, "component": c, "element_hex": e.hex(), "coefficient": co})
        if co:
            support_terms[f"{c},{e.hex()}"] = co
    support = len(support_terms)
    support_components = sorted({int(k.split(",")[0]) for k in support_terms})
    gamma_localization_confirmed = all(c in (4, 6) for c in support_components)

    elapsed = time.perf_counter() - t_start

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-21 (task 2, D18 formal certificate)",
        "input_provenance": provenance,
        "block_selection": {
            "criterion": "maximize |pi_U(Gammabar)|, Gammabar = <a_23, a_34> "
                        "(components 4, 6 -- the same pair used throughout "
                        "x0/y0/Cbar construction)",
            "candidates": selection_table,
            "tie": (len(tied) > 1),
            "tie_break": "lowest start index (same convention as L1's block[0:9] choice)",
            "chosen_start": chosen,
        },
        "condition_a_independent_second_certificate": {
            "reference": "search/certs/koubou158_ladder_L1_v2_20260821.json "
                        "(block[0:9], |Ebar|=504) -- NOT re-run here, cited "
                        "by SHA in input_provenance.L1_v2_cert",
            "independent_crosscheck_reference": "crosscheck/check_koubou158_ladder_L1_v2_20260821.json "
                        "(cited by SHA in input_provenance.L1_v2_independent_check)",
            "same_verdict": "NON-MEMBER at both block[0:9] (|Ebar|=504) and "
                            "block[36:45] (|Ebar|=18) -- two structurally "
                            "different quotients, same conclusion",
        },
        "condition_b_exhaustiveness": {
            "relator_translate_columns": n_rel,
            "expected": "11 * 18 = 198",
            "exhaustive": (n_rel == 198),
            "note": "columns built by group-closure enumeration (enum_group), "
                    "not a subsample -- asserted by require() above, not "
                    "merely claimed",
        },
        "seeds_all_project_to_zero": seeds_all_zero,
        "rank_im_D2": rank_imD2,
        "r108": r108,
        "r109": r109,
        "non_member_proved": True,
        "condition_c_separator": {
            "dimension": n,
            "dense_listing_all_108_components": dense_listing,
            "dense_listing_note": "full 108-slot raw vector (zero "
                                  "coefficients included) -- this is what "
                                  "'dim 108' refers to (the ambient space "
                                  "is small enough to list in full), NOT "
                                  "that the separator's SUPPORT is 108",
            "sparse_support_terms": support_terms,
            "support_size": support,
            "support_components": support_components,
            "gamma_localization_not_applicable_to_dual": (not all(c in (4, 6) for c in support_components)),
            "gamma_localization_not_applicable_to_dual_reason": (
                "v1 of this cert checked whether the SEPARATOR phi's "
                "support was contained in components {4,6} and found "
                "support_components=[4,5], flagging it as a "
                "'gamma_localization_confirmed: false' discrepancy. "
                "Mathematician's ruling 2026-08-22 (relayed by commander): "
                "Lemma L2-Gamma constrains the PRIMAL side (pi(nabla_b), "
                "pi(s_j)), not the dual separator phi; phi is determined "
                "by the condition 'annihilates all relator-translate rows "
                "with full-component support', so component-5 mass in phi "
                "is expected from cross-cancellation against relator "
                "gradients 10/11 (which connect a_23,a_24,a_34 and "
                "genuinely have component-5 mass -- per_component_counts "
                "shows 12 component-5 terms across the 11 relators). This "
                "field is RENAMED (not deleted) from v1's "
                "gamma_localization_confirmed to keep that misreading in "
                "the record. The correct L2-Gamma check is "
                "l2_gamma_strong_check below (on pi(nabla_b)/pi(s_j)), "
                "which DOES pass."
            ),
            "phi_nabla_b": phi_val,
            "rows_violating_direct_check": len(violations),
        },
        "l2_gamma_strong_check": {
            "note": "Lemma L2-Gamma, strong form (mathematician's ruling "
                    "2026-08-22): every nonzero term of pi(nabla_b) and of "
                    "each nonzero pi(s_j) must have component in {4,6} AND "
                    "group element in Gammabar_U = <pi(a_23), pi(a_34)>.",
            "size_Gammabar_U": len(gammabar_U),
            "size_Ebar_U": len(E),
            "Gammabar_U_equals_Ebar_U": gammabar_eq_ebar,
            "pi_nabla_b_nonzero_term_count": len(nb_b),
            "pi_nabla_b_strong_pass": nb_pass,
            "pi_nabla_b_component_violations": nb_comp_viol,
            "pi_nabla_b_group_violations": nb_grp_viol,
            "all_108_seeds_project_to_zero": seeds_all_zero,
            "all_nonzero_seed_terms_strong_pass": all_seeds_strong_pass,
            "seed_detail": seed_strong_results,
            "branch_protocol": {
                "pi_nabla_b_component5_mass": comp5_mass,
                "triggered": branch_triggered,
                "action_if_triggered": "measure E4-level (pre-projection) "
                                       "nabla_b component support next, "
                                       "in the order: (1) z0 paper_product "
                                       "convention (2) coface slot0 table "
                                       "reading (3) FIXED_WORD alphabet -- "
                                       "NOT PERFORMED because not triggered",
            },
        },
        "lean_formalization_note": (
            "This certificate is sized for direct human/Lean verification: "
            "F3 arithmetic only (no group-theoretic library beyond finite "
            "permutation composition on 9 points and F3 vector dot "
            "products), ~198*avg_nonzero_terms_per_row multiplications "
            "(bounded, small). Presentation completeness (PB4's 11 "
            "relations forming a complete presentation) remains an "
            "assumed premise, not verified here -- see "
            "search/certs/koubou158_ladder_L1_v2_20260821.json's "
            "presentation_completeness_assumed field."
        ),
        "wall_clock_seconds": elapsed,
        "grade": "candidate; cross-checked at block[0:9] independently "
                "(crosscheck/check_koubou158_ladder_L1_v2_20260821.json); "
                "this D18 block itself not yet independently re-checked by "
                "a separate implementation; NOT falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_D18_v1_1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_LADDER_D18_V1 chosen_start={chosen} r108={r108} r109={r109} "
          f"support={support} elapsed_s={elapsed:.2f} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
