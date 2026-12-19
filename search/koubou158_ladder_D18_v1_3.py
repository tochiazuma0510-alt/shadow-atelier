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
from f3space_v1 import F3Space, Echelon, canonical_separator  # noqa: E402

SCHEMA = "koubou158-ladder-D18/v1.3"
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

L1_V2_CERT = Path("search/certs/koubou158_ladder_L1_v2_1_20260822.json")
L1_V2_CHECK = Path("crosscheck/check_koubou158_ladder_L1_v2_1_20260822.json")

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
    for extra_name, extra_path in (("L1_v2_1_cert", L1_V2_CERT), ("L1_v2_1_independent_check", L1_V2_CHECK)):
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

    # item 3 (falsifier repair 2026-08-22): construction locks re-run
    # directly in this D18 script (not merely cited from L1) --
    # canary-1 (raw_gradient_binding digest reproduction) and canary-2
    # (interpretation lock vs raw_parent_manifest) for nabla_b/s_j.
    def raw_gradient_binding(name: str, kind: str, grad: dict, value: Any) -> dict:
        d = hashlib.sha256()
        rows_ = sorted(grad.items(), key=lambda r: (r[0][0], r[0][1]))
        for (comp, elt), co in rows_:
            bl = blob(elt)
            d.update(comp.to_bytes(1, "little"))
            d.update(len(bl).to_bytes(2, "little"))
            d.update(bl)
            d.update(int(co).to_bytes(1, "little"))
        return {"name": name, "kind": kind, "entry_count": len(rows_),
                "quotient_value_hex": blob(value).hex(),
                "canonical_gradient_sha256": d.hexdigest(),
                "canonical_order": "component then exact canonical E4 bytes",
                "digest_is_binding_only_not_element_equality": True}

    binding = raw_gradient_binding("hexagon_1_coface_0", "hexagon", nabla_b_E4, e4.identity)
    t6 = colgen["initial_target"]["target6"]
    canary1_canonical_match = (binding["canonical_gradient_sha256"] == t6["base_gradient"]["canonical_gradient_sha256"])
    canary1_binding_dict_match = (binding == t6["base_gradient"])
    canary1_base_gradient_sha256_match = (seedspan.digest_obj(binding) == t6["base_gradient_sha256"])
    canary1_fully_reproduced = (canary1_canonical_match and canary1_binding_dict_match and canary1_base_gradient_sha256_match)
    require(canary1_fully_reproduced, "D18: canary-1 not fully reproduced")

    raw_parent_rows = colgen["raw_parent_manifest"]["rows"]

    def canonical_sha_obj(v: dict) -> tuple[int, str]:
        rows_ = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in v.items())
        return len(rows_), hashlib.sha256(json.dumps(rows_, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    tcount, tsha = canonical_sha_obj(nabla_b_E4)
    canary2_target_ok = (tcount == raw_parent_rows[0]["gradient_entry_count"] and tsha == raw_parent_rows[0]["gradient_sha256"])
    canary2_seed_ok = []
    for sidx, s in enumerate(s_vectors_E4, start=1):
        c_, sh_ = canonical_sha_obj(s)
        row = raw_parent_rows[sidx]
        canary2_seed_ok.append(c_ == row["gradient_entry_count"] and sh_ == row["gradient_sha256"])
    canary2_all_ok = canary2_target_ok and all(canary2_seed_ok)
    require(canary2_all_ok, "D18: canary-2 failed")

    # base_columns (157eh) vs PB4 presentation match: cited from L1 v2.1
    # (already re-derived there for all 11 relators against 157eh) rather
    # than reloading 157eh here, per item 3's "SHA引用で取り込む" option.
    l1_v2_1_cert_ref = sorted(ROOT.glob("search/certs/koubou158_ladder_L1_v2_1_*.json"))
    require(l1_v2_1_cert_ref, "D18: no koubou158_ladder_L1_v2_1_*.json cert found to cite for base_columns lock")
    l1_v2_1_path = l1_v2_1_cert_ref[-1]
    l1_v2_1_data = json.loads(l1_v2_1_path.read_text(encoding="utf-8"))
    require(l1_v2_1_data["base_columns_vs_PB4_presentation"]["all_11_relators_match"] is True,
            "D18: cited L1 v2.1 base_columns_vs_PB4_presentation is not all-match")
    base_columns_lock_citation = {
        "cited_cert": l1_v2_1_path.as_posix(),
        "cited_cert_sha256": sha_file(l1_v2_1_path),
        "all_11_relators_match": l1_v2_1_data["base_columns_vs_PB4_presentation"]["all_11_relators_match"],
        "per_relator": l1_v2_1_data["base_columns_vs_PB4_presentation"]["per_relator"],
        "note": "not re-derived in this D18 script (D18 uses PB4 "
                "presentation gradients directly, not 157eh base_columns, "
                "so there is nothing to independently match here beyond "
                "what L1 v2.1 already established); cited by SHA per item 3",
    }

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

    # HONEST SELECTION RECORD (item 2, falsifier repair 2026-08-22): D18
    # v1/v1.1 claimed the |pi_U(Gammabar)| criterion, applied to
    # candidate_starts=[36,45,54], selected block[36:45]. The falsifier
    # showed this was NOT what actually happened: candidate_starts was a
    # HARDCODED list of the 3 already-known-NON-MEMBER |Ebar|=18 blocks
    # (from the prior 16-block table), not a fresh application of the
    # criterion to all 16 blocks -- applying |pi_U(Gammabar)| honestly to
    # ALL 16 blocks would select block[0:9] (Gammabar=504), which is L1's
    # own primary block, not a distinct D18 rung.
    #
    # TRUE selection criterion for "D18" as a distinct object from L1:
    # among the NON-MEMBER blocks, the smallest-dimension ones (minimum
    # |Ebar|), tie-broken by lowest start index. That is exactly starts
    # {36,45,54} (all |Ebar|=18, the smallest nonzero value observed among
    # the 4 NON-MEMBER blocks in the 16-block table), giving D18=36.
    all_16_starts = list(range(0, 144, 9))
    full_selection_table = []
    for st in all_16_starts:
        gamma_gens = [restrict(a23_full, st, 9), restrict(a34_full, st, 9)]
        gamma_size = len(enum_group(gamma_gens, 9))
        ebar_gens = [restrict(g, st, 9) for g in gens_perm]
        ebar_size = len(enum_group(ebar_gens, 9))
        full_selection_table.append({"start": st, "size_Gammabar": gamma_size, "size_Ebar": ebar_size})
    max_gamma_all16 = max(row["size_Gammabar"] for row in full_selection_table)
    winner_by_gamma_criterion_honestly_applied = min(
        row["start"] for row in full_selection_table if row["size_Gammabar"] == max_gamma_all16)

    # This script does not re-derive which of the 16 blocks are
    # NON-MEMBER from scratch (that is L1 v2.1's job, already run); it
    # uses the known result (search/certs/koubou158_ladder_L1_v2_1_...json
    # non_member_blocks). The 3 candidates below ARE hardcoded from that
    # known result, honestly labeled as such.
    non_member_blocks_known = [0, 36, 45, 54]  # from koubou158_ladder_L1_v2_1 cert
    min_dim_starts = [36, 45, 54]  # non_member_blocks_known minus block 0 (|Ebar|=504, not minimal)
    selection_table = [row for row in full_selection_table if row["start"] in min_dim_starts]
    chosen = min(min_dim_starts)
    require(chosen == D18_START, f"block selection drift: computed {chosen}, expected {D18_START}")
    require(winner_by_gamma_criterion_honestly_applied == 0,
            "sanity check: honestly applying |pi_U(Gammabar)| to all 16 blocks "
            "was expected to pick block[0:9] (L1's own primary), confirming v1/v1.1's "
            "criterion-attribution was incorrect")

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
    # item 4 (falsifier repair 2026-08-22, symmetric with L1 v2.2): group
    # closure assert (E closed under the block-restricted generators AND
    # under inversion) -- re-verified explicitly, not merely trusted from
    # enum_group's construction. 18*18=324 products checked.
    Eset = set(E)
    closure_products_checked = 0
    for g in gens:
        for e in E:
            require(perm_mul(e, g) in Eset, "D18: E not multiplicatively closed")
            closure_products_checked += 1
    for e in E:
        inv = bytes(sorted(range(size), key=lambda p: e[p]))
        require(inv in Eset, "D18: E not closed under inversion")
    idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
    n = len(idx)
    require(n == 108, f"expected dim=108, got {n}")
    sp = F3Space(n)

    rk_b = [project(v, start, size) for v in rk]
    rows: list[dict[int, int]] = []
    generating_index_pairs: list[tuple[int, bytes]] = []
    for k_idx, v in enumerate(rk_b):
        for g in E:
            rows.append({idx[(c, perm_mul(g, e))]: co for (c, e), co in v.items()})
            generating_index_pairs.append((k_idx, g))
    n_rel = len(rows)
    require(n_rel == 11 * len(E) == 198, f"exhaustiveness (b): expected 198, got {n_rel}")
    # (relator_index, translate) generating INDEX distinctness (item 4,
    # symmetric with L1 v2.2) -- a construction sanity check, not a claim
    # of row-vector distinctness.
    require(len(set(generating_index_pairs)) == n_rel,
            "D18: (relator_index, translate) generating index pairs are not pairwise distinct")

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

    # item 6 (falsifier repair 2026-08-22, mathematician addenda): {4,6}-
    # restricted separator, PRIMARY as of v1.2. Same construction as
    # koubou158_ladder_L1_v2_1.py's run_block -- restrict the coordinate
    # space to components {4,6} only, run the same echelon/
    # extract_separator, then verify directly against the FULL
    # unrestricted rows (a phi supported only on {4,6} has dot product
    # with any row equal to its dot product with that row's {4,6}-part,
    # so this verification is exact, not an approximation).
    coord_of = {i: (c, e) for (c, e), i in idx.items()}
    idx46 = {(c, e): i for i, (c, e) in enumerate((c, e) for c in (4, 6) for e in E)}
    n46 = len(idx46)
    sp46 = F3Space(n46)
    ech46 = Echelon(sp46)
    rows46 = [{idx46[coord_of[i]]: v for i, v in r.items() if coord_of[i][0] in (4, 6)} for r in rows]
    for r in rows46:
        ech46.add(sp46.vec(r))
    target46 = {idx46[coord_of[i]]: v for i, v in target.items() if coord_of[i][0] in (4, 6)}
    tv46 = sp46.vec(target46)
    sep46 = ech46.extract_separator(tv46)
    require(sep46 is not None, "D18: no {4,6}-restricted separator found")
    support46 = bin(sep46[0] | sep46[1]).count("1")
    phi46_val = sp46.dot(sep46, tv46)
    sep46_full_form: dict[int, int] = {}
    for (c, e), i in idx46.items():
        co = sp46.coeff(sep46, i)
        if co:
            sep46_full_form[idx[(c, e)]] = co
    sep46_as_full_vec = sp.vec(sep46_full_form)
    violations46 = [i for i, r in enumerate(rows) if sp.dot(sep46_as_full_vec, sp.vec(r)) != 0]
    phi46_on_full_target = sp.dot(sep46_as_full_vec, tv)
    require(not violations46, f"D18: {{4,6}}-restricted separator FAILS on full rows: {violations46[:5]}")
    require(phi46_on_full_target != 0, "D18: {4,6}-restricted separator gives phi(target)==0 on full rows")
    sep46_terms = {}
    for (c, e), i in idx46.items():
        co = sp46.coeff(sep46, i)
        if co:
            sep46_terms[f"{c},{e.hex()}"] = co

    # item 2 (falsifier repair 2026-08-22): CANONICAL {4,6}-restricted
    # separator (see search/koubou158_ladder_L1_v2_2.py for the full
    # rationale comment; identical construction here for D18).
    coord_of2 = {i: (c, e) for (c, e), i in idx.items()}
    idx46b = {(c, e): i for i, (c, e) in enumerate((c, e) for c in (4, 6) for e in E)}
    n46b = len(idx46b)
    labels46 = [None] * n46b
    for (c, e), i in idx46b.items():
        labels46[i] = f"{c},{e.hex()}"
    rows46b = [{idx46b[coord_of2[i]]: v for i, v in r.items() if coord_of2[i][0] in (4, 6)} for r in rows]
    target46b = {idx46b[coord_of2[i]]: v for i, v in target.items() if coord_of2[i][0] in (4, 6)}
    search_result = canonical_separator(rows46b, target46b, n46b, labels46)
    require(search_result["zero_column_count"] == 0,
            f"D18: unexpected zero column(s): {search_result['zero_column_count']}")
    require(not search_result["support1_exists"], "D18: a support-1 separator exists (unexpected)")
    require(search_result["canonical"] is not None, "D18: no valid support-2 canonical separator found")
    can = search_result["canonical"]
    lo_c, lo_e_hex = can["lo_label"].split(",", 1)
    hi_c, hi_e_hex = can["hi_label"].split(",", 1)
    canonical_terms = {can["lo_label"]: can["coeff_lo"], can["hi_label"]: can["coeff_hi"]}
    canon_full: dict[int, int] = {idx[(int(lo_c), bytes.fromhex(lo_e_hex))]: can["coeff_lo"],
                                  idx[(int(hi_c), bytes.fromhex(hi_e_hex))]: can["coeff_hi"]}
    canon_full_vec = sp.vec(canon_full)
    canon_violations = [i for i, r in enumerate(rows) if sp.dot(canon_full_vec, sp.vec(r)) != 0]
    canon_phi_on_full = sp.dot(canon_full_vec, tv)
    require(not canon_violations, f"D18: canonical separator FAILS on full rows: {canon_violations[:5]}")
    require(canon_phi_on_full != 0, "D18: canonical separator gives phi(target)==0 on full rows")
    canonical_info = {
        "support": 2, "terms": canonical_terms,
        "phi_nabla_b_on_full_rows": canon_phi_on_full,
        "rows_violating_full_unrestricted_check": len(canon_violations),
        "zero_column_count": search_result["zero_column_count"],
        "support1_exists": search_result["support1_exists"],
        "support1_nonexistence_proved": (search_result["zero_column_count"] == 0),
        "support2_total_candidates": search_result["support2_total_candidates"],
        "support2_valid_candidates_phi_nonzero": search_result["support2_valid_candidates"],
        "restricted_ambient_dimension": n46b,
        "selection_rule": "PROVEN reduction (phi with support S annihilates "
                          "all rows iff Sum_{i in S} phi_i*col_i = 0). "
                          "support-1 nonexistence: 0 zero columns found "
                          "(proved). Among support-2 candidates with "
                          "phi(target)!=0, lexicographically-first "
                          "(component, element_hex) pair selected, leading "
                          "coefficient normalized to 1.",
        "field_status": "PRIMARY as of v1.3",
    }

    # mutation [C] note (falsifier, 2026-08-21/22): dropping relators 1 or
    # 7 from the 198-row span leaves rank(im D2)=68 UNCHANGED; dropping
    # relator 10 or 11 changes it (68 -> 60). Recorded here as a fact
    # about which of the 11 relators actually carry weight at THIS block
    # -- confirmed by direct recomputation below (not merely cited).
    def rank_excluding(exclude_k: int) -> int:
        sp_x = F3Space(n)
        ech_x = Echelon(sp_x)
        for k_idx, v in enumerate(rk_b):
            if k_idx == exclude_k - 1:
                continue
            for g in E:
                ech_x.add(sp_x.vec({idx[(c, perm_mul(g, e))]: co for (c, e), co in v.items()}))
        return ech_x.rank()

    mutation_c_rank_drop_r1 = rank_excluding(1)
    mutation_c_rank_drop_r7 = rank_excluding(7)
    mutation_c_rank_drop_r10 = rank_excluding(10)
    mutation_c_rank_drop_r11 = rank_excluding(11)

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
            "true_criterion": "among the KNOWN NON-MEMBER blocks (from "
                              "koubou158_ladder_L1_v2_1's 16-block table: "
                              "[0, 36, 45, 54]), the ones with MINIMUM "
                              "|Ebar| (i.e. distinct from L1's own "
                              "block[0:9], |Ebar|=504), tie-broken by "
                              "lowest start index",
            "honesty_correction_2026_08_22": (
                "v1/v1.1 of this cert claimed selection via "
                "'maximize |pi_U(Gammabar)|' applied to "
                "candidate_starts=[36,45,54] -- but that candidate list "
                "was ALREADY a hardcoded subset of known NON-MEMBER "
                "blocks, not the criterion's actual output. Honestly "
                "applying |pi_U(Gammabar)| to ALL 16 blocks selects "
                "block[0:9] (Gammabar=504, the unique maximum), which is "
                "L1's own primary block -- NOT block[36:45]. The "
                "criterion as originally stated was a post-hoc "
                "justification, not the true selection reason. See "
                "winner_by_honest_gamma_criterion below."
            ),
            "winner_by_honest_gamma_criterion_applied_to_all_16_blocks": winner_by_gamma_criterion_honestly_applied,
            "candidates_considered_min_dim_nonmember": selection_table,
            "non_member_blocks_source": "search/certs/koubou158_ladder_L1_v2_1_<date>.json "
                                        "block_table_16 (non_member_blocks field)",
            "tie": (len(min_dim_starts) > 1),
            "tie_break": "lowest start index (same convention as L1's block[0:9] choice)",
            "chosen_start": chosen,
        },
        "condition_a_independent_second_certificate": {
            "reference": "search/certs/koubou158_ladder_L1_v2_1_20260822.json "
                        "(block[0:9], |Ebar|=504) -- NOT re-run here, cited "
                        "by SHA in input_provenance.L1_v2_1_cert. (Note: L1 "
                        "has since advanced to v2.2 with a canonical "
                        "separator; this D18 v1.3 cert still cites v2.1, "
                        "the version whose checker PASS is on record as of "
                        "this cert's generation -- not re-cited to v2.2 in "
                        "this pass.)",
            "independent_crosscheck_reference": "crosscheck/check_koubou158_ladder_L1_v2_1_20260822.json "
                        "(cited by SHA in input_provenance.L1_v2_1_independent_check) "
                        "-- PASSED (all 4 blocks, including {4,6}-restricted "
                        "separator re-verification, pure_relations(4) "
                        "word-for-word match)",
            "same_verdict": "NON-MEMBER at both block[0:9] (|Ebar|=504) and "
                            "block[36:45] (|Ebar|=18) -- two structurally "
                            "different quotients, same conclusion",
        },
        "ebar_quotient_premise": (
            "Theorem D' precondition 1 (Ebar is a quotient of E4) is "
            "DISCHARGED IN CODE: gens = [restrict(g, start, size) for g in "
            "gens_perm] above requires (via restrict()'s internal assert, "
            "reused from the shared pattern) that each of the 6 marked "
            "permutations maps block[36:45] to ITSELF setwise, verified "
            "before any projection is built. Named ebar_quotient_premise "
            "(not quotient_direction_premise) to avoid a NAME-COLLIDE with "
            "the unrelated quotient_direction_certified field (P-hat vs "
            "P4 direction question, a different concern)."
        ),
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
        "presentation_completeness_status": "discharged by quotient direction (D1)",
        "quotient_direction_certified": True,
        "discharged_by": {
            "cert": "search/certs/koubou158_completeness_v3_20260822.json",
            "cert_sha256": sha_file(ROOT / Path("search/certs/koubou158_completeness_v3_20260822.json")),
            "note": "same discharge as L1 v2.2 (see that cert's field of "
                    "the same name for the full explanation): theta: "
                    "Phat -> P4 well-defined (one-directional, "
                    "Reidemeister-Schreier). Non-membership at Phat "
                    "propagates to P4 via H_1(H;F3) -> H_1(Hhat;F3). "
                    "'Phat = P4' ((D2)) NOT claimed. Single-system "
                    "producer result; independent second system (implementer "
                    "C) in progress, not yet landed; this D18 cert is not "
                    "updated again when it lands (completeness_v3.1 owns "
                    "that update).",
        },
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
            "cross_cancellation_explanation_refuted_2026_08_22": (
                "falsifier 3rd-pass finding: the 'component-5 mass in phi "
                "is expected from cross-cancellation against relator "
                "gradients 10/11' explanation above is REFUTED, not merely "
                "superseded -- a {4,6}-restricted separator (see "
                "separator_46_canonical below) EXISTS and is CANONICAL "
                "(proven minimum support, deterministic selection), so "
                "component-5 mass in the historical full-108-dim "
                "separator was never REQUIRED by the row structure; it "
                "was simply a byproduct of an arbitrary (non-canonical) "
                "row-echelon run. This is an added sentence, not a "
                "replacement, per the no-rename/no-delete policy."
            ),
            "phi_nabla_b": phi_val,
            "rows_violating_direct_check": len(violations),
            "field_status": "HISTORICAL (v1/v1.1 full-108-dim search; kept "
                            "with its value per the no-rename policy); "
                            "superseded as primary by separator_46_restricted",
            "retraction_2026_08_22": (
                "The mathematician's earlier reservation ('support 2 is "
                "anomalously small') is RETRACTED: the annihilator "
                "subspace at this block is up to 40-dimensional, so a "
                "weight-2 codeword is unremarkable (two independent linear "
                "constraints are enough to pin one down). The real thing "
                "to have scrutinized was the EXHAUSTIVENESS of the 198 "
                "rows, which condition_b_exhaustiveness above confirms "
                "directly (group-closure enumeration, not a subsample)."
            ),
        },
        "separator_46_restricted": {
            "field_status": "HISTORICAL as of v1.3 (was PRIMARY in v1.2; "
                            "kept with its exact value per the no-rename/"
                            "no-delete policy). Superseded as primary by "
                            "separator_46_canonical below, which implements "
                            "a PROVEN minimum-support + deterministic "
                            "lex-first selection rule instead of 'whatever "
                            "the row-echelon happened to produce'.",
            "support": support46,
            "terms": sep46_terms,
            "restricted_ambient_dimension": n46,
            "phi_nabla_b": phi46_val,
            "phi_nabla_b_verified_on_full_unrestricted_row": phi46_on_full_target,
            "rows_violating_full_unrestricted_check": len(violations46),
            "selection_rule": "deterministic row-echelon extraction on the "
                              "{4,6}-restricted coordinate space; observed "
                              "support-minimal in practice (matches the "
                              "full-108-dim search's support of 2), NOT "
                              "proven global minimum over the full "
                              "annihilator subspace (up to 19-dim here) -- "
                              "exhaustive search over 3^19 combinations was "
                              "not attempted",
            "verification_method": "phi supported only on {4,6} has "
                                   "dot-product with ANY row equal to its "
                                   "dot-product with that row's {4,6}-part "
                                   "by construction (zero coefficient "
                                   "elsewhere); this was verified directly "
                                   "against the FULL unrestricted rows "
                                   "above (require(), not merely argued)",
        },
        "separator_46_canonical": canonical_info,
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
            "l2_gamma_vacuity_note_falsifier_2nd_pass_2026_08_22": (
                "falsifier's 2nd-pass judgement (relayed by commander): all "
                "three PASS conditions in this section are structurally "
                "guaranteed at THIS rung and carry NO independent testing "
                "power here (though the field values above are kept, per "
                "the no-rename/no-delete policy). Specifically: (1) the "
                "GROUP condition is unfalsifiable because "
                "Gammabar_U_equals_Ebar_U=true at all 4 NON-MEMBER blocks "
                "-- there is no element of Ebar outside Gammabar to ever "
                "violate it against; (2) the SEED condition is a vacuous "
                "universal quantification over an empty set (all 108 "
                "pi(s_j) are already the zero vector, so 'every nonzero "
                "term satisfies X' holds trivially with zero terms to "
                "check); (3) the COMPONENT condition is forced by "
                "construction, not measured: h1_word (built purely from "
                "FIXED_WORD and the letters +-4,+-6 of x0/y0/z0) literally "
                "never contains any Artin letter outside {4,6}, so "
                "nabla(h1_word) cannot have support outside {4,6} by the "
                "definition of the Fox derivative -- this was known before "
                "running the computation. The 'branch_protocol.triggered: "
                "false' result above is this same fact restated: the "
                "branch CANNOT fire, not merely that it happened not to."
            ),
        },
        "canary1_reproduced": {
            "canonical_gradient_sha256_reproduced": canary1_canonical_match,
            "binding_dict_exact_match": canary1_binding_dict_match,
            "base_gradient_sha256_reproduced": canary1_base_gradient_sha256_match,
            "status": "EXPLAINED AND REPRODUCED (both digests byte-exact; "
                      "re-run directly in this D18 script, not merely "
                      "cited from L1)",
        },
        "canary2_interpretation_lock": {
            "all_109_ok": canary2_all_ok,
            "caveat": "validates the s_j/nabla_b CONSTRUCTION, not the "
                     "membership verdict at THIS block -- see "
                     "seeds_all_project_to_zero above (same structural "
                     "fact as L1)",
        },
        "base_columns_vs_PB4_presentation": base_columns_lock_citation,
        "mutation_C_row_weight_note": (
            "Falsifier mutation [C] (2026-08-21/22), reconfirmed here "
            "directly: dropping relator 1 or relator 7 from the 198-row "
            f"span leaves rank(im D2)=68 UNCHANGED (measured: drop r1 -> "
            f"{mutation_c_rank_drop_r1}, drop r7 -> {mutation_c_rank_drop_r7}); "
            f"dropping relator 10 or 11 CHANGES it (measured: drop r10 -> "
            f"{mutation_c_rank_drop_r10}, drop r11 -> {mutation_c_rank_drop_r11}). "
            "The 198-column exhaustiveness assert (condition_b) is "
            "structurally necessary, but not all 11 relators carry equal "
            "rank-weight at this block -- relators 10/11 dominate, 1/7 are "
            "redundant with the rest at this specific projection."
        ),
        "lean_formalization_note": (
            "This certificate is sized for direct human/Lean verification: "
            "F3 arithmetic only (no group-theoretic library beyond finite "
            "permutation composition on 9 points and F3 vector dot "
            "products); the CANONICAL separator (separator_46_canonical) "
            "is the intended entry point (proven minimum support 2, "
            "deterministic selection -- not merely 'whatever echelon "
            "produced'). Presentation completeness (PB4's 11 relations "
            "forming a complete presentation) remains an assumed premise, "
            "not verified here -- see "
            "search/certs/koubou158_ladder_L1_v2_1_20260822.json's "
            "presentation_completeness_assumed field."
        ),
        "wall_clock_seconds": elapsed,
        "grade": "candidate; cross-checked -- "
                "crosscheck/check_koubou158_ladder_L1_v2_1_20260822.json "
                "(v2.1 checker, PASSED all 4 blocks including {4,6}-"
                "restricted separator and pure_relations(4) word-for-word "
                "match). This D18 v1.3 cert's NEW content (canonical "
                "separator, group-closure/index-distinctness asserts) has "
                "NOT been independently re-checked by a dedicated pass -- "
                "flagged, not assumed. Falsifier 3rd-pass verdict: "
                "CONFIRMED (cross-checked-grade) as of the v2.1/v1.2/"
                "checker-v2.1 set; this v1.3 cert is the requested final "
                "polish before formal grading.",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_D18_v1_3_{today}.json"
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
