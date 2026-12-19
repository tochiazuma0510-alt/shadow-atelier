"""koubou158_L3_acc32_v1.py

L3 lateral extension to the 32 non-target6 acceptance rows (commander
instruction 2026-08-22, "研究者「先へ進もう」" follow-on): the 636-
dimensional Lambda/I^4 Lambda quotient and its V+im(D2bar) combined span
are TARGET-INDEPENDENT for the same reason they are BRANCH-INDEPENDENT
(koubou158_L3_bulk162_v1_2.py) -- only pi_*(nabla b_row) changes per
acceptance row. This script throws all 33 acceptance rows' gradients
(the 32 others, plus target6 itself as a sanity re-check) at the SAME
shared V+im(D2bar) base built once via
search/koubou158_L3_core_v1_2.py's build_V_and_D2bar_from_q3.

THE 33-ROW ACCEPTANCE BATTERY (per search/d972_b345_relfrat3_wordexpr_
memo_v9.py's build_wordexpr_candidate, read this session): 5
charming_error_coface_{0..4} (TRIVIAL -- word=identity, gradient=ZERO
always, hence automatically MEMBER/vacuous, per this project's own
"T1-T5 vacuous" convention) + 5 hexagon_1_coface_{0..4} (target6 =
hexagon_1_coface_0) + 5 hexagon_2_coface_{0..4} + 1
ordered_A18_pentagon + 11 S_relation_{1..11} + 6 ST_generator_{1..6}
(needs the 6 "selected_inverse_words" from
ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json's
normalized_inverse_fibre -- now available, unlike the P5-sweep-era "out
of scope, needs inverse_words materialization" state).

Gradient construction: a small Expr hierarchy (Identity/Gen/F/Mul/Inv),
adapted from search/koubou158_sweep_v2.py's design (same Fox-calculus
chain rule: F.grad_base = fox_gradient of a WORD-level substitution;
Mul/Inv.grad_base = the Leibniz product/inverse rules via translate_vec)
but rebound to THIS lane's own E4 class API (e4.gen(i) method, not
koubou158_sweep_v2.py's e4.generators[i-1] list attribute -- the two E4
classes are not drop-in compatible, hence a fresh adaptation rather than
a direct import).

Per commander instruction: verdict at j=4 (the shared base) for all 33
rows; for rows that come out NON-MEMBER at j=4, additionally find their
own j* (re-running the branch/target-independent base construction at
j=2,3 too -- cheap, D18-scale cost) since a NO at j=4 doesn't by itself
say whether the row was ALREADY non-member at a lower j.

No prediction is made; both outcomes (member/non-member) are reported
as first-class per row.
"""
from __future__ import annotations

import json
import sys
import time
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_2 as core  # noqa: E402

SCHEMA = "koubou158-L3-acc32/v1"

Q3_CHIEF = core.Q3_CHIEF
Q3_CHIEF_SHA = core.Q3_CHIEF_SHA
Q3_CHIEF_BYTES = core.Q3_CHIEF_BYTES

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

FIXED_WORD = core.FIXED_WORD
J_FIXED = 4

EXPECTED_RANK_D2BAR_ALONE = 310
EXPECTED_RANK_V = 4
EXPECTED_RANK_COMBINED = 314


# --- small Expr hierarchy, adapted to THIS lane's E4 API (e4.gen(i)) ---
class Expr:
    def value(self, e4):
        raise NotImplementedError

    def grad_base(self, e4):
        raise NotImplementedError


@dataclass(frozen=True)
class Gen(Expr):
    i: int

    def value(self, e4):
        return e4.gen(self.i)

    def grad_base(self, e4):
        return {(self.i, e4.identity): 1}


@dataclass(frozen=True)
class F(Expr):
    ell: tuple
    rho: tuple
    fixed_word: tuple

    def _full_word(self):
        return core.substitute2(list(self.fixed_word), list(self.ell), list(self.rho))

    def value(self, e4):
        return e4.eval(self._full_word())

    def grad_base(self, e4):
        return core.fox_gradient(e4, self._full_word())


@dataclass(frozen=True)
class Mul(Expr):
    a: Expr
    b: Expr

    def value(self, e4):
        return e4.mul(self.a.value(e4), self.b.value(e4))

    def grad_base(self, e4):
        abar = self.a.value(e4)
        return core.add_vec(self.a.grad_base(e4), core.translate_vec(e4, self.b.grad_base(e4), abar))


@dataclass(frozen=True)
class Inv(Expr):
    a: Expr

    def value(self, e4):
        return e4.inverse(self.a.value(e4))

    def grad_base(self, e4):
        ainv = e4.inverse(self.a.value(e4))
        return core.neg_vec(core.translate_vec(e4, self.a.grad_base(e4), ainv))


def paper_product(items):
    chain = list(reversed(items))
    acc = chain[0]
    for item in chain[1:]:
        acc = Mul(acc, item)
    return acc


def product_many(items):
    acc = items[0]
    for item in items[1:]:
        acc = Mul(acc, item)
    return acc


def substitute_expr(word, roots):
    parts = [roots[abs(l) - 1] if l > 0 else Inv(roots[abs(l) - 1]) for l in word]
    return product_many(parts)


def build_33_acceptance_rows(cofaces_3_4, pure_relations_4, inverse_words, fixed_word):
    gens = [Gen(i) for i in range(1, 7)]
    rows = []

    def f_at(left, right):
        return F(tuple(left), tuple(right), tuple(fixed_word))

    identity_expr = None  # charming rows are literally the identity element; handled specially below

    for slot in range(5):
        rows.append((f"charming_error_coface_{slot}", "charming_TRIVIAL_zero_gradient", None))

    for slot in range(5):
        mapping = cofaces_3_4[slot]
        x = list(mapping[0])
        y = list(mapping[2])
        z = core.inv_word(y + x)
        u = core.inv_word(x + y)
        fxy, fxz, fyz = f_at(x, y), f_at(x, z), f_at(y, z)
        fux, fuy = f_at(u, x), f_at(u, y)
        h1 = paper_product([fxy, Inv(fxz), fyz])
        rows.append((f"hexagon_1_coface_{slot}", "hexagon", h1))
    for slot in range(5):
        mapping = cofaces_3_4[slot]
        x = list(mapping[0])
        y = list(mapping[2])
        z = core.inv_word(y + x)
        u = core.inv_word(x + y)
        fxy, fxz, fyz = f_at(x, y), f_at(x, z), f_at(y, z)
        fux, fuy = f_at(u, x), f_at(u, y)
        h2 = paper_product([Inv(fux), Inv(fxy), fuy])
        rows.append((f"hexagon_2_coface_{slot}", "hexagon", h2))

    pent_ctx_words = [([1], [4]), ([4], [6]), ([4, 2], [6]), ([2, 1], [6, 5]), ([1], [5, 4])]
    pent_parts = [f_at(l, r) for l, r in pent_ctx_words]
    pent = paper_product([Inv(paper_product([pent_parts[4], pent_parts[2]])),
                          pent_parts[1], pent_parts[3], pent_parts[0]])
    rows.append(("ordered_A18_pentagon", "pentagon", pent))

    ff = f_at([1], [4])
    gv = f_at([1], [2])
    gs = f_at([4], [5])
    f1234 = f_at([4, 2], [6])
    h_ = f_at([2, 1], [3])
    middle = f_at([2, 1], [6, 5])
    source = [
        gens[0],
        product_many([Inv(gv), gens[1], gv]),
        product_many([Inv(ff), Inv(h_), gens[2], h_, ff]),
        product_many([Inv(ff), gens[3], ff]),
        product_many([Inv(ff), Inv(middle), Inv(gs), gens[4], gs, middle, ff]),
        product_many([Inv(f1234), gens[5], f1234]),
    ]
    core.require(len(pure_relations_4) == 11, "expected 11 PB4 relations")
    for index, relator in enumerate(pure_relations_4, start=1):
        rows.append((f"S_relation_{index}", "endomorphism_relation", substitute_expr(relator, source)))

    core.require(len(inverse_words) == 6, "expected 6 selected_inverse_words")
    for index, inverse_word in enumerate(inverse_words, start=1):
        st = Mul(substitute_expr(list(inverse_word), source), Inv(gens[index - 1]))
        rows.append((f"ST_generator_{index}", "onto_two_sided_inverse", st))

    expected_names = (
        [f"charming_error_coface_{i}" for i in range(5)] +
        [f"hexagon_{j}_coface_{i}" for j in (1, 2) for i in range(5)] +
        ["ordered_A18_pentagon"] +
        [f"S_relation_{i}" for i in range(1, 12)] +
        [f"ST_generator_{i}" for i in range(1, 7)]
    )
    core.require([r[0] for r in rows] == expected_names and len(rows) == 33,
                 "acceptance row name/order/count drift vs the 33-row battery")
    return rows


def main() -> int:
    t_start = time.perf_counter()

    full = ROOT / Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    core.require(full.stat().st_size == Q3_CHIEF_BYTES, "q3_chief byte drift")
    got_sha = core.sha_file(full)
    core.require(got_sha == Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))

    colgen_full = ROOT / COLGEN_RECEIPT
    core.require(colgen_full.is_file(), "colgen receipt missing")
    core.require(colgen_full.stat().st_size == COLGEN_RECEIPT_BYTES, "colgen byte drift")
    colgen_sha = core.sha_file(colgen_full)
    core.require(colgen_sha == COLGEN_RECEIPT_SHA, f"colgen SHA drift: got {colgen_sha}")
    colgen = json.loads(colgen_full.read_text(encoding="utf-8"))

    e4 = core.E4(q3)

    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]
    core.require(len(cofaces_3_4) == 5, "expected 5 cofaces_3_4 slots")
    pure_relations_4 = core.pure_relations(4)
    inverse_words = colgen["normalized_inverse_fibre"]["selected_inverse_words"]

    rows = build_33_acceptance_rows(cofaces_3_4, pure_relations_4, inverse_words, FIXED_WORD)
    print(f"[{time.strftime('%H:%M:%S')}] E4 built, {len(rows)} acceptance rows constructed "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    ech_shared, idx4, sp4, info4 = core.build_V_and_D2bar_from_q3(e4, q3, J_FIXED)
    core.require(info4["rank_D2bar_alone"] == EXPECTED_RANK_D2BAR_ALONE, "rank_D2bar_alone drift at j=4")
    core.require(info4["rank_V"] == EXPECTED_RANK_V, "rank_V drift at j=4")
    core.require(info4["rank_V_plus_D2bar_combined"] == EXPECTED_RANK_COMBINED, "rank_combined drift at j=4")
    print(f"[{time.strftime('%H:%M:%S')}] shared base at j=4: rank_D2bar_alone={info4['rank_D2bar_alone']} "
          f"rank_V={info4['rank_V']} rank_combined={info4['rank_V_plus_D2bar_combined']} "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    # cache for lower-j bases (built lazily, only for rows that are non-member at j=4)
    lower_j_cache: dict[int, Any] = {}

    def get_base(j):
        if j not in lower_j_cache:
            ech, idx, sp, info = core.build_V_and_D2bar_from_q3(e4, q3, j)
            lower_j_cache[j] = (ech, idx, sp, info)
        return lower_j_cache[j]

    per_row = []
    n_non_member = 0
    n_member = 0
    n_trivial = 0
    for name, kind, expr in rows:
        if expr is None:
            # charming_error_coface_*: word is literally the identity ->
            # gradient is the ZERO vector -> trivially MEMBER (vacuous),
            # per this project's established "T1-T5 vacuous" convention.
            per_row.append({"name": name, "kind": kind, "trivial_zero_gradient": True,
                            "non_member_at_j4": False, "j_star": None, "separator": None})
            n_trivial += 1
            n_member += 1
            continue

        grad_E4 = expr.grad_base(e4)
        grad_pi = core.project_to_pi(grad_E4)

        target_proj4 = core.project_vec_to_Ij(grad_pi, J_FIXED)
        target_indexed4 = {idx4[k]: c for k, c in target_proj4.items() if k in idx4}
        tv4 = sp4.vec(target_indexed4)
        ech_row = ech_shared.clone()
        _, pivot4 = ech_row.reduce(tv4)
        non_member_j4 = pivot4 >= 0

        j_star = None
        separator_info = None
        if non_member_j4:
            n_non_member += 1
            # find the row's own j* by re-testing at j=2,3 too (cheap).
            for j in (2, 3, 4):
                if j == 4:
                    ech_j, idx_j, sp_j, info_j = ech_shared, idx4, sp4, info4
                else:
                    ech_j, idx_j, sp_j, info_j = get_base(j)
                tp = core.project_vec_to_Ij(grad_pi, j)
                ti = {idx_j[k]: c for k, c in tp.items() if k in idx_j}
                tv = sp_j.vec(ti)
                ech_clone = ech_j.clone()
                _, piv = ech_clone.reduce(tv)
                if piv >= 0:
                    j_star = j
                    sep = ech_clone.extract_separator(tv)
                    core.require(sep is not None, f"row {name}: separator extraction failed at j={j}")
                    support = bin(sep[0] | sep[1]).count("1")
                    phi_val = sp_j.dot(sep, tv)
                    separator_info = {"j": j, "support": support, "phi_val": phi_val}
                    break
            core.require(j_star is not None, f"row {name}: non-member at j=4 but no j* found in [2,4] -- inconsistent")
        else:
            n_member += 1

        per_row.append({
            "name": name, "kind": kind, "trivial_zero_gradient": False,
            "non_member_at_j4": non_member_j4, "j_star": j_star, "separator": separator_info,
        })
        print(f"[{time.strftime('%H:%M:%S')}] {name}: non_member_at_j4={non_member_j4} "
              f"j_star={j_star}", flush=True)

    elapsed = time.perf_counter() - t_start
    non_member_names = sorted(r["name"] for r in per_row if r["non_member_at_j4"])
    member_names = sorted(r["name"] for r in per_row if not r["non_member_at_j4"])

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (研究者「先へ進もう」follow-on): "
                       "L3 lateral extension to the 32 non-target6 acceptance rows, reusing "
                       "the branch/target-independent V+im(D2bar) base at j=4",
        "input_provenance": {
            "q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"), "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES},
            "colgen_receipt": {"path": str(COLGEN_RECEIPT).replace("\\", "/"), "sha256": COLGEN_RECEIPT_SHA, "bytes": COLGEN_RECEIPT_BYTES},
        },
        "j_fixed": J_FIXED,
        "shared_base_info_at_j4": info4,
        "n_rows_total": len(per_row),
        "n_rows_trivial_vacuous": n_trivial,
        "n_non_member_at_j4": n_non_member,
        "n_member_at_j4": n_member,
        "non_member_at_j4_names": non_member_names,
        "member_at_j4_names": member_names,
        "per_row": per_row,
        "meaning_note": (
            "per lemma BS-1, a single branch/row's death already suffices (this lateral "
            "extension is not required for T-56's own discharge, which target6 alone already "
            "achieved at j*=4) -- this is an INDEPENDENT REINFORCEMENT plus a map of 'which "
            "acceptance rows die at L3', intended as design material for the mathematician's "
            "parallel (iii)-universalization work. No prediction was made about which rows "
            "would die; both outcomes are reported as first-class per row."
        ),
        "k3_overapproximation_caveat": "same as the rest of the L3 lane: V is built from the "
                                       "FULL kernel K, not the true exponent-sum-mod-3-"
                                       "filtered legal-correction span.",
        "wall_clock_seconds": elapsed,
        "grade": "candidate, single-system producer measurement (reuses "
                "search/koubou158_L3_core_v1_2.py); no independent second-system cross-check "
                "has been run for this acc32 result yet",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_L3_acc32_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    core.require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_L3_ACC32_V1 n_non_member={n_non_member}/{len(per_row)} "
          f"n_trivial={n_trivial} elapsed_s={elapsed:.2f} output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
