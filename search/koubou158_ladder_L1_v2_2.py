"""koubou158_ladder_L1_v2.py

v2 of koubou158_ladder_L1_v1.py (v1 + its cert search/certs/koubou158_ladder_L1_v1_20260821.json
remain frozen, unmodified). Falsifier repair, commander instruction
2026-08-21, 10 items:

  1  separator phi is now constructed and INCLUDED in the cert (design's
     required OUT field), via f3space_v1.Echelon.extract_separator().
  2  explicitly documents: after projection via block[0:9], ALL 108 seed
     vectors are the ZERO vector; r108 == rank(im D2bar) == 2012 exactly.
     r109 = r108+1 is therefore driven ENTIRELY by whether pi(nabla_b) is
     nonzero mod the relator-translate span -- NOT by any seed
     interaction. canary-2 (interpretation lock on the E4-level gradient
     formula) does not carry evidential weight for THIS verdict, since
     the seed vectors it validates all vanish under this projection; it
     is retained as a construction-correctness check, not a membership-
     verdict check. This corrects v1's cert wording, which conflated the
     two.
  3  theorem_boundary inherited verbatim from the 157en producer receipt
     (target6_only / registered_108_family_only / pinned_E4_roof_only /
     B4-A,B4-B not declared).
  4  full 16-block table (all Q4-invariant 9-point blocks of the 144
     points), preregistered choice of block[0:9] as the PRIMARY result,
     with the complete table recorded (4/16 blocks give NON-MEMBER: block
     0 among the |Ebar|=504 group, blocks 4,5,6 -- i.e. starts 36,45,54
     -- among the |Ebar|=18 group; all four NON-MEMBER blocks give a
     support-2 separator).
  5  canary-1 REPRODUCED (not just investigated): the receipt's
     target6.base_gradient.canonical_gradient_sha256 and
     target6.base_gradient_sha256 are both reproduced byte-for-byte via
     raw_gradient_binding() (component u8 || len u16LE || blob || coeff
     u8 streaming digest, then the WHOLE binding record run through the
     same digest_obj() convention used elsewhere in this codebase).
  6  base_columns (157eh) vs PB4 presentation (q3_chief formulas.PB4)
     cross-check: relator gradients independently rebuilt from the raw
     PB4 relation words and compared term-for-term against 157eh's
     base_columns.occurrences, for ALL 11 relators (v1's checker only
     did relator 1; this producer script now does all 11 and records the
     per-relator match).
  8  precise claim wording (see `mathematical_claim_precise` in the OUT
     record): what is proved is beta NOT IN span{s_j} + im(D2^full) over
     F3[E4], for target6 specifically, the registered-108 family, and the
     pinned E4 roof. Whether this settles the broader colgen lane is a
     commander-level interpretive call, not asserted here.
  9  D18: the "D18" construction referenced in the commander's repair
     order (dim 108, 199 rows, full-108-dimension separator support) was
     NOT independently reproduced in this pass -- the 16-block table
     computed here shows the |Ebar|=18 (dim-108) blocks ALSO give
     support-2 separators (36,45,54 -> NON-MEMBER; the rest -> MEMBER),
     not a full-108-support separator. This discrepancy is recorded
     honestly in `d18_note` below rather than silently reconciled; it may
     refer to a DIFFERENT construction (e.g. a union of several 18-point
     blocks, or a distinct projection) not identified in this pass.
  10 L2 held per commander instruction (27-point orbits do not exist;
     16 orbits are all size 9). L0 was already run (v1,
     search/certs/koubou158_ladder_L0_v1_20260821.json) but NOT yet
     checked for the same "seeds vanish" structural pattern found here --
     flagged, not silently assumed to carry over.

Reuses search/f3space_v1.py (independent bit-packed F3 linear algebra,
NOT AffineSystem) for all rank/separator computation. Reuses
search/d972_b345_seedspan_triple4_v1.py ONLY for E4 group arithmetic
(reconstruct_quotients) and digest_obj (the project's canonical hashing
convention) -- exactly as the L1 v1 producer did.

Self-test / expected runtime: seed/target gradient construction ~15s
(same as v1); the 16-block table with separator extraction on all 16
blocks (using the fast bit-packed F3Space) is expected under a minute
total (each individual block took ~2s in manual testing). Total expected
wall time a few minutes.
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

SCHEMA = "koubou158-ladder-L1/v2.2"
LANE = "koubou158-ladder-v1"

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

LEXBLOCK = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
LEXBLOCK_SHA = "746ca938a962f4d918c07ee270d4e03c3e4f75e40689f3a0507c8daff9d57053"
LEXBLOCK_BYTES = 1314365

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

F3SPACE_MODULE = Path("search/f3space_v1.py")

FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "157eh_lexfirst_block_target6_v2": (LEXBLOCK, LEXBLOCK_SHA, LEXBLOCK_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def _require_theorem_boundary(colgen: dict[str, Any]) -> dict[str, Any]:
    # item 7 (falsifier repair 2026-08-22): the upstream 157en receipt's
    # theorem_boundary MUST be present -- a silent null (via .get()) would
    # let this cert inherit "nothing" without any error if the upstream
    # receipt schema ever drops the field.
    tb = colgen.get("theorem_boundary")
    require(tb is not None and isinstance(tb, dict) and len(tb) > 0,
            "upstream 157en receipt is missing theorem_boundary -- refusing "
            "to silently inherit null (item 7, 2026-08-22 repair)")
    return tb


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
        require(full.is_file(), f"pin missing file: {name}")
        require(full.stat().st_size == size, f"pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    rows["f3space_v1_module"] = {"path": F3SPACE_MODULE.as_posix(),
                                  "sha256": sha_file(ROOT / F3SPACE_MODULE),
                                  "bytes": (ROOT / F3SPACE_MODULE).stat().st_size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location("_koubou158_ss_L1v2", ROOT / SEEDSPAN_MODULE)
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
            raise RuntimeError(f"non 2-letter alphabet letter: {letter}")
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
    lex = json.loads((ROOT / LEXBLOCK).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    # ---------------------------------------------------------------
    # E4-level gradient construction (identical to v1).
    # ---------------------------------------------------------------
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

    # ---------------------------------------------------------------
    # Item 5: canary-1 REPRODUCED via raw_gradient_binding().
    # ---------------------------------------------------------------
    def raw_gradient_binding(name: str, kind: str, grad: dict, value: Any) -> dict:
        d = hashlib.sha256()
        rows = sorted(grad.items(), key=lambda r: (r[0][0], r[0][1]))
        for (comp, elt), co in rows:
            bl = blob(elt)
            d.update(comp.to_bytes(1, "little"))
            d.update(len(bl).to_bytes(2, "little"))
            d.update(bl)
            d.update(int(co).to_bytes(1, "little"))
        return {"name": name, "kind": kind, "entry_count": len(rows),
                "quotient_value_hex": blob(value).hex(),
                "canonical_gradient_sha256": d.hexdigest(),
                "canonical_order": "component then exact canonical E4 bytes",
                "digest_is_binding_only_not_element_equality": True}

    binding = raw_gradient_binding("hexagon_1_coface_0", "hexagon", nabla_b_E4, e4.identity)
    t6 = colgen["initial_target"]["target6"]
    canary1_canonical_match = (binding["canonical_gradient_sha256"] ==
                                t6["base_gradient"]["canonical_gradient_sha256"])
    canary1_binding_dict_match = (binding == t6["base_gradient"])
    canary1_base_gradient_sha256_match = (seedspan.digest_obj(binding) == t6["base_gradient_sha256"])
    canary1_fully_reproduced = (canary1_canonical_match and canary1_binding_dict_match and
                                 canary1_base_gradient_sha256_match)
    require(canary1_fully_reproduced,
            f"canary-1 not fully reproduced: canonical_match={canary1_canonical_match} "
            f"dict_match={canary1_binding_dict_match} sha_match={canary1_base_gradient_sha256_match}")

    # word_sha256 (bonus, not previously checked in v1).
    raw_parent_rows = colgen["raw_parent_manifest"]["rows"]
    word_sha256_match = (seedspan.digest_obj(h1_word) == raw_parent_rows[0]["word_sha256"] and
                          len(h1_word) == raw_parent_rows[0]["word_length"])

    def canonical_sha_obj(v: dict) -> tuple[int, str]:
        rows = sorted([comp, blob_hex(elt), coeff] for (comp, elt), coeff in v.items())
        return len(rows), hashlib.sha256(json.dumps(rows, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    tcount, tsha = canonical_sha_obj(nabla_b_E4)
    canary2_target_ok = (tcount == raw_parent_rows[0]["gradient_entry_count"] and
                          tsha == raw_parent_rows[0]["gradient_sha256"])
    canary2_seed_ok = []
    for idx, s in enumerate(s_vectors_E4, start=1):
        count, sha = canonical_sha_obj(s)
        row = raw_parent_rows[idx]
        canary2_seed_ok.append(count == row["gradient_entry_count"] and sha == row["gradient_sha256"])
    canary2_all_ok = canary2_target_ok and all(canary2_seed_ok)
    require(canary2_all_ok, "canary-2 failed")

    # ---------------------------------------------------------------
    # Item 6: base_columns (157eh) vs PB4 presentation, all 11 relators.
    # ---------------------------------------------------------------
    pb4_rels = q3_data["formulas"]["presentations"]["PB4"]["relations"]
    require(len(pb4_rels) == 11, "PB4 relation count")
    rk_from_pb4 = [fox_gradient_E4(r) for r in pb4_rels]

    occurrences = lex["base_columns"]["occurrences"]
    require(len(occurrences) == 76, "occurrence count drift")
    rk_from_receipt: dict[int, dict] = defaultdict(dict)
    for row in occurrences:
        k = row["relator_index"]
        perm_bytes = bytes.fromhex(row["element_hex"][:288])
        pc_bytes = bytes.fromhex(row["element_hex"][288:])
        key = (row["component"], (perm_bytes, pc_bytes))
        rk_from_receipt[k][key] = (rk_from_receipt[k].get(key, 0) + row["coefficient"]) % 3
    rk_from_receipt = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in rk_from_receipt.items()}
    require(len(rk_from_receipt) == 11, "relator count from receipt")

    relator_match_per_k = [rk_from_pb4[k] == rk_from_receipt[k + 1] for k in range(11)]
    require(all(relator_match_per_k),
            f"base_columns (157eh) does not match PB4 presentation for relators: "
            f"{[k+1 for k, ok in enumerate(relator_match_per_k) if not ok]}")
    rk = rk_from_pb4  # use the PB4-presentation-derived version going forward

    # ---------------------------------------------------------------
    # Item 4: full 16-block table + item 1: separator extraction.
    # ---------------------------------------------------------------
    def perm_mul(a: bytes, b: bytes) -> bytes:
        return bytes(b[a[i]] for i in range(len(a)))

    def make_block(gens_perm: list[bytes], start: int, size: int) -> list[bytes]:
        out = []
        for g in gens_perm:
            seg = g[start:start + size]
            require(sorted(seg) == list(range(start, start + size)),
                    f"block[{start}:{start+size}] not Q4-invariant")
            out.append(bytes(x - start for x in seg))
        return out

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

    def project(v: dict, start: int, size: int) -> dict:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, bytes(x - start for x in elt[0][start:start + size]))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    gens_perm = [g[0] for g in e4.generators]
    require(gens_perm[0] and len(gens_perm[0]) == 144, "degree drift")

    # item 5 (falsifier repair 2026-08-22): preregistered |Ebar| per block,
    # measured once (search/koubou158_ladder_blocks_v1.g, GAP Orbits) and
    # asserted here rather than silently trusted per-run.
    EXPECTED_EBAR_SIZE = {0: 504, 9: 504, 18: 504, 27: 504}
    for st in (36, 45, 54, 63, 72, 81, 90, 99, 108, 117, 126, 135):
        EXPECTED_EBAR_SIZE[st] = 18

    def run_block(start: int, size: int) -> dict[str, Any]:
        gens = make_block(gens_perm, start, size)
        E = enum_group(gens, size)
        require(len(E) == EXPECTED_EBAR_SIZE[start],
                f"|Ebar| drift at block[{start}:{start+size}]: got {len(E)}, "
                f"expected {EXPECTED_EBAR_SIZE[start]} (preregistered)")
        # group closure assert: E must be closed under the block-restricted
        # generators (already true by enum_group's construction, but
        # re-verified here explicitly) AND under inversion.
        Eset = set(E)
        for g in gens:
            for e in E:
                require(perm_mul(e, g) in Eset, f"block[{start}] E not multiplicatively closed")
        for e in E:
            inv = bytes(sorted(range(size), key=lambda p: e[p]))
            require(inv in Eset, f"block[{start}] E not closed under inversion")
        idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
        n = len(idx)
        sp = F3Space(n)

        rk_b = [project(v, start, size) for v in rk]
        rows: list[dict[int, int]] = []
        generating_index_pairs: list[tuple[int, bytes]] = []
        for k_idx, v in enumerate(rk_b):
            for g in E:
                rows.append({idx[(c, perm_mul(g, e))]: co for (c, e), co in v.items()})
                generating_index_pairs.append((k_idx, g))
        n_rel = len(rows)
        # exhaustiveness: E was built by group closure (enum_group), so
        # these are ALL |E| group elements, and n_rel == 11*|E| exactly --
        # not a subsample. This matters because a support-2 separator can
        # otherwise be an artifact of a column subset that happens to miss
        # the relevant rows (mathematician's item ii, 2026-08-21 repair).
        require(n_rel == 11 * len(E), f"relator-translate columns are not exhaustive: {n_rel} != 11*{len(E)}")
        # (relator_index, translate g) INDEX distinctness assert (item 5,
        # falsifier repair 2026-08-22): the 11*|E| generating (k,g) pairs
        # must be pairwise distinct as indices -- this is a construction
        # sanity check, NOT a claim that the resulting ROW VECTORS are
        # pairwise distinct (they are not: rank(im D2) << row count, so
        # many rows are linearly dependent or even identical by
        # coincidence -- that is expected redundancy, not a bug).
        require(len(set(generating_index_pairs)) == n_rel,
                f"block[{start}]: (relator_index, translate) generating "
                f"index pairs are not pairwise distinct -- construction bug")
        s_b = [project(v, start, size) for v in s_vectors_E4]
        for v in s_b:
            rows.append({idx[k]: co for k, co in v.items()})
        nb_b = project(nabla_b_E4, start, size)
        target = {idx[k]: co for k, co in nb_b.items()}

        ech = Echelon(sp)
        for r in rows[:n_rel]:
            ech.add(sp.vec(r))
        rank_imD2 = ech.rank()
        for r in rows[n_rel:]:
            ech.add(sp.vec(r))
        r108 = ech.rank()
        seeds_all_zero = all(not s_b_row for s_b_row in s_b)

        tv = sp.vec(target)
        sep = ech.extract_separator(tv)
        non_member = sep is not None
        ech.add(tv)
        r109 = ech.rank()

        sep_info = None
        if sep is not None:
            support = bin(sep[0] | sep[1]).count("1")
            phi_val = sp.dot(sep, tv)
            rows_violating = sum(1 for r in rows if sp.dot(sep, sp.vec(r)) != 0)
            # extract explicit (component, element_hex): coeff support
            sep_terms = {}
            for (c, e), i in idx.items():
                co = sp.coeff(sep, i)
                if co:
                    sep_terms[f"{c},{e.hex()}"] = co
            sep_info = {"support": support, "phi_nabla_b": phi_val,
                        "rows_violating": rows_violating, "terms": sep_terms,
                        "field_status": "HISTORICAL (v1/v2 full-108-dim search; NOT deleted "
                                        "per the 2026-08-22 no-rename policy); superseded as "
                                        "primary by separator_46_restricted below"}

        # item 6 (falsifier repair 2026-08-22, +mathematician addenda): a
        # {4,6}-RESTRICTED separator, independently constructed by
        # restricting the coordinate space to ONLY components 4 and 6
        # (dropping 1,2,3,5 entirely) before running the SAME echelon/
        # extract_separator procedure. This is valid because phi(row) for
        # a phi supported only on {4,6} depends ONLY on row's {4,6}-part
        # (the dot product is zero on every other coordinate by
        # construction), so a separator found in the smaller {4,6}-only
        # space automatically annihilates the FULL rows too -- verified
        # directly below, not merely asserted by this argument.
        # Canonical selection rule (mathematician 2026-08-22): among the
        # {4,6}-restricted annihilator subspace, prefer MINIMUM SUPPORT,
        # tie-broken by canonical (component, element_hex) lex order.
        # This script does NOT brute-force the full annihilator subspace
        # (dimension up to 19 -- exhaustive search over 3^19 combinations
        # is not attempted here); it uses the deterministic row-echelon
        # extraction (same algorithm as the full-108-dim separator above,
        # restricted to the {4,6} coordinate subspace), which in every
        # case measured so far (this cert and the falsifier's D18
        # investigation) already lands on support 2 -- the smallest
        # nonzero support consistent with two independent linear
        # constraints. NOT proven to be the global minimum over the full
        # 19-dim code; reported honestly as "deterministic echelon choice,
        # observed minimal in practice" rather than "proven minimal".
        sep_restricted_info = None
        if sep is not None:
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
            require(sep46 is not None, f"block[{start}]: no {{4,6}}-restricted separator found "
                    "(unexpected: target has support only on {4,6} and full separator exists)")
            support46 = bin(sep46[0] | sep46[1]).count("1")
            phi46_val = sp46.dot(sep46, tv46)
            # direct verification against the FULL (unrestricted) rows and target.
            sep46_full_form: dict[int, int] = {}
            for (c, e), i in idx46.items():
                co = sp46.coeff(sep46, i)
                if co:
                    sep46_full_form[idx[(c, e)]] = co
            sep46_as_full_vec = sp.vec(sep46_full_form)
            violations46 = [i for i, r in enumerate(rows) if sp.dot(sep46_as_full_vec, sp.vec(r)) != 0]
            phi46_on_full_target = sp.dot(sep46_as_full_vec, tv)
            require(not violations46, f"block[{start}]: {{4,6}}-restricted separator FAILS on full rows: {violations46[:5]}")
            require(phi46_on_full_target != 0, f"block[{start}]: {{4,6}}-restricted separator gives phi(target)==0 on full rows")
            sep46_terms = {}
            for (c, e), i in idx46.items():
                co = sp46.coeff(sep46, i)
                if co:
                    sep46_terms[f"{c},{e.hex()}"] = co
            sep_restricted_info = {
                "support": support46, "phi_nabla_b": phi46_val,
                "phi_nabla_b_verified_on_full_unrestricted_row": phi46_on_full_target,
                "rows_violating_full_unrestricted_check": len(violations46),
                "terms": sep46_terms,
                "restricted_ambient_dimension": n46,
                "selection_rule": "deterministic row-echelon extraction on "
                                  "the {4,6}-restricted coordinate space "
                                  "(rref-order dependent, NOT a canonical "
                                  "rule)",
                "field_status": "HISTORICAL as of v2.2 (was PRIMARY in "
                                "v2.1; kept with its exact value per the "
                                "no-rename/no-delete policy). Superseded as "
                                "primary by separator_46_canonical below, "
                                "which implements an ACTUAL canonical "
                                "selection rule (minimum support, provably "
                                "so, then lex-first tie-break) instead of "
                                "'whatever the row-echelon happened to "
                                "produce'.",
            }

        # item 2 (falsifier repair 2026-08-22): CANONICAL {4,6}-restricted
        # separator. Unlike sep_restricted_info above (an arbitrary
        # row-echelon output), this is constructed via the proven
        # reduction (annihilation <=> column linear dependency) and a
        # DECLARED, IMPLEMENTED selection rule: among the support-2
        # separators with phi(target) != 0, pick the
        # lexicographically-first (component, element_hex) pair, leading
        # coefficient normalized to 1. Support-1 nonexistence is also
        # established here (zero-column count), not merely observed.
        canonical_info = None
        if sep is not None:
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
                    f"block[{start}]: unexpected zero column(s) in {{4,6}}-restricted "
                    f"coordinate space: {search_result['zero_column_count']}")
            require(not search_result["support1_exists"],
                    f"block[{start}]: a support-1 separator exists (unexpected)")
            require(search_result["canonical"] is not None,
                    f"block[{start}]: no valid support-2 canonical separator found")
            can = search_result["canonical"]
            lo_c, lo_e_hex = can["lo_label"].split(",", 1)
            hi_c, hi_e_hex = can["hi_label"].split(",", 1)
            canonical_terms = {can["lo_label"]: can["coeff_lo"], can["hi_label"]: can["coeff_hi"]}
            # direct verification against the FULL unrestricted rows.
            canon_full: dict[int, int] = {idx[(int(lo_c), bytes.fromhex(lo_e_hex))]: can["coeff_lo"],
                                          idx[(int(hi_c), bytes.fromhex(hi_e_hex))]: can["coeff_hi"]}
            canon_full_vec = sp.vec(canon_full)
            canon_violations = [i for i, r in enumerate(rows) if sp.dot(canon_full_vec, sp.vec(r)) != 0]
            canon_phi_on_full = sp.dot(canon_full_vec, tv)
            require(not canon_violations, f"block[{start}]: canonical separator FAILS on full rows: {canon_violations[:5]}")
            require(canon_phi_on_full != 0, f"block[{start}]: canonical separator gives phi(target)==0 on full rows")
            canonical_info = {
                "support": 2,
                "terms": canonical_terms,
                "phi_nabla_b_on_full_rows": canon_phi_on_full,
                "rows_violating_full_unrestricted_check": len(canon_violations),
                "zero_column_count": search_result["zero_column_count"],
                "support1_exists": search_result["support1_exists"],
                "support1_nonexistence_proved": (search_result["zero_column_count"] == 0),
                "support2_total_candidates": search_result["support2_total_candidates"],
                "support2_valid_candidates_phi_nonzero": search_result["support2_valid_candidates"],
                "restricted_ambient_dimension": n46b,
                "selection_rule": "PROVEN reduction (phi with support S "
                                  "annihilates all rows iff "
                                  "Sum_{i in S} phi_i*col_i = 0, col_i = "
                                  "i-th column of the row matrix). "
                                  "support-1 nonexistence: 0 zero columns "
                                  "found (proved, not assumed). Among all "
                                  "support-2 candidates (proportional "
                                  "column pairs) with phi(target)!=0, the "
                                  "lexicographically-first (component, "
                                  "element_hex) pair is selected, leading "
                                  "coefficient normalized to 1.",
                "field_status": "PRIMARY as of v2.2",
            }

        return {"start": start, "size": size, "size_Ebar": len(E), "dimension": n,
                "relator_translate_columns": n_rel,
                "relator_translate_columns_exhaustive": (n_rel == 11 * len(E)),
                "rank_im_D2": rank_imD2, "seeds_all_project_to_zero": seeds_all_zero,
                "r108": r108, "r109": r109, "non_member": non_member,
                "separator_full_108dim_historical": sep_info,
                "separator_46_restricted": sep_restricted_info,
                "separator_46_canonical": canonical_info}

    block_table = [run_block(st, 9) for st in range(0, 144, 9)]
    primary = block_table[0]  # preregistered choice: block[0:9]
    require(primary["start"] == 0, "primary block drift")

    non_member_blocks = [b["start"] for b in block_table if b["non_member"]]

    elapsed = time.perf_counter() - t_start

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/direct_membership_design_v1_addendum_v1_1.md; "
                        "falsifier repair 2026-08-21 (10-item order via commander)",
        "input_provenance": provenance,
        "v1_cert_frozen_unmodified": "search/certs/koubou158_ladder_L1_v1_20260821.json",
        "preregistered_block_choice": {
            "primary": "block[0:9]",
            "rationale": "first Q4-invariant 9-point orbit found by GAP "
                        "Orbits() (search/koubou158_ladder_blocks_v1.g); "
                        "chosen before the full 16-block table was computed",
        },
        "mathematical_claim_precise": (
            "PROVED (candidate, cross-checked, NOT falsifier-approved as of "
            "this cert): beta NOT IN span_F3{s_1,...,s_108} + im(D2^full) "
            "over F3[E4], for target6 (hexagon_1_coface_0) specifically, "
            "restricted to the registered-108 seed family and the pinned "
            "E4 roof (q3_chief receipt sha256 "
            "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72). "
            "This does NOT by itself constitute a claim about targets "
            "1-5/7-33, about B4-A, or about B4-B (none declared). Whether "
            "this settles the 157e/157en colgen lane's practical relevance "
            "is a commander-level interpretive call, not asserted here."
        ),
        "mathematical_claim_precise_update_2026_08_22_D1": (
            "UPDATED caveat (D1 landed 2026-08-22, "
            "search/certs/koubou158_completeness_v3_20260822.json): the "
            "earlier framing 'non-member on Phat (conditional on "
            "presentation completeness)' is superseded by a machine-proven "
            "fact -- Phat IS a quotient of P4 (theta: Phat -> P4 "
            "well-defined, established one-directionally via "
            "Reidemeister-Schreier coset-table rewriting, "
            "quotient_direction_certified: true). Non-membership at Phat "
            "therefore PROPAGATES UPWARD to P4 via the induced surjection "
            "H_1(H;F3) -> H_1(Hhat;F3) (theta's direction), closing the "
            "false-positive path the falsifier flagged (kernel of theta "
            "nontrivial could otherwise make [b] nonzero upstairs without "
            "descending). NOT claimed: 'Phat = P4' ((D2), theta injective, "
            "presentation completeness in the STRONG sense) -- that "
            "remains open, for paper use only, and is not required for "
            "this death certificate's soundness."
        ),
        "theorem_boundary_inherited": _require_theorem_boundary(colgen),
        "ebar_quotient_premise": (
            "Theorem D' precondition 1 (Ebar is a quotient of E4) is "
            "DISCHARGED IN CODE, not merely assumed: make_block() above "
            "requires (via require()) that each of the 6 marked "
            "permutations maps the chosen 9-point block to ITSELF "
            "setwise, for every one of the 16 blocks -- i.e. the block is "
            "verified Q4-invariant before any projection is built from "
            "it, which is exactly the condition for 'restrict to this "
            "block' to be a well-defined group homomorphism E4 -> Sym(9) "
            "(and hence its image Ebar a genuine quotient of E4). Named "
            "ebar_quotient_premise (not quotient_direction_premise) to "
            "avoid a NAME-COLLIDE with the unrelated "
            "quotient_direction_certified field used elsewhere for the "
            "P-hat vs P4 direction question."
        ),
        "presentation_completeness_assumed": True,
        "presentation_completeness_note": (
            "This result assumes the PB4 presentation used throughout "
            "(6 generators a_ij, 11 relators, q3_chief formulas.presentations.PB4, "
            "the standard Fadell-Neuwirth pure-braid presentation) is a "
            "COMPLETE presentation of ker(P4 -> S4) -- i.e. that im(D2^full) "
            "as computed from these 11 relators is the TRUE second syzygy, "
            "not a proper subset of it missing undiscovered relations. "
            "This is standard/textbook for the pure braid group (Route A "
            "in the mathematician's addendum) but is NOT re-proven in this "
            "cert. Until that route is closed, this result must not be "
            "called a 'death certificate' (unconditional non-membership "
            "proof) -- it is conditional on presentation completeness."
        ),
        "presentation_completeness_status": "discharged by quotient direction (D1)",
        "quotient_direction_certified": True,
        "discharged_by": {
            "cert": "search/certs/koubou158_completeness_v3_20260822.json",
            "cert_sha256": sha_file(ROOT / Path("search/certs/koubou158_completeness_v3_20260822.json")),
            "note": "(D1) established via the mathematician-approved "
                    "17-word pipeline: theta: Phat -> P4 well-defined "
                    "(one-directional). This is a SINGLE-SYSTEM producer "
                    "result as of this cert -- an independent second "
                    "system (implementer C) is IN PROGRESS in parallel, "
                    "not yet landed. This cert does NOT get updated again "
                    "when that second system lands (per instruction: the "
                    "reference target completeness_v3.1 owns that "
                    "update, not this L1 cert).",
        },
        "seeds_all_project_to_zero_at_primary_block": primary["seeds_all_project_to_zero"],
        "structural_fact": (
            "At block[0:9] (Ebar=P=PSL(2,8), 504 elements), ALL 108 "
            "projected seed vectors s_j_bar are the ZERO vector. "
            f"r108 = rank(im D2bar) = {primary['rank_im_D2']} EXACTLY "
            "(seeds contribute nothing to r108). r109 = r108+1 is driven "
            "entirely by whether pi(nabla_b) lies outside the "
            "relator-translate span -- NOT by any seed/target "
            "interaction. canary-2 (the E4-level gradient interpretation "
            "lock) validates that the s_j/nabla_b CONSTRUCTION is correct "
            "(exact match against raw_parent_manifest), but since the "
            "s_j_bar all vanish at this block, canary-2 does not carry "
            "evidential weight for the MEMBERSHIP VERDICT itself -- only "
            "for confirming the construction is not silently broken. "
            "This corrects v1 cert's 'significance' text, which "
            "conflated construction-correctness with verdict-support."
        ),
        "canary1_reproduced": {
            "method": "raw_gradient_binding(name, kind, grad, value): "
                      "streaming SHA-256 of (component u8 || len u16LE || "
                      "blob || coeff u8) per sorted (component, element) "
                      "term, THEN the WHOLE binding record run through "
                      "digest_obj() (this codebase's canonical JSON hash)",
            "canonical_gradient_sha256_reproduced": canary1_canonical_match,
            "binding_dict_exact_match": canary1_binding_dict_match,
            "base_gradient_sha256_reproduced": canary1_base_gradient_sha256_match,
            "word_sha256_reproduced": word_sha256_match,
            "status": "EXPLAINED AND REPRODUCED (both digests byte-exact)",
        },
        "canary2_interpretation_lock": {"all_109_ok": canary2_all_ok,
                                         "caveat": "validates construction, not verdict -- see structural_fact"},
        "base_columns_vs_PB4_presentation": {
            "all_11_relators_match": all(relator_match_per_k),
            "per_relator": {str(k + 1): ok for k, ok in enumerate(relator_match_per_k)},
        },
        "block_table_16": block_table,
        "non_member_blocks": non_member_blocks,
        "non_member_block_count": len(non_member_blocks),
        "block_table_correlation_caveat": (
            "The pattern across the 16 blocks (4/16 give NON-MEMBER, all "
            "with support-2 separators) is an OBSERVED CORRELATION in this "
            "data, not a proven biconditional ('pi faithful on <a23,a34> "
            "iff NON-MEMBER' is NOT established as an if-and-only-if here "
            "-- only the necessary direction, NON-MEMBER at any one block "
            "implies NON-MEMBER at E4 via Theorem D', is proven; the "
            "sufficiency/converse direction is unexamined). Do not cite "
            "this table as an equivalence."
        ),
        "block_selection_criterion_note": (
            "For future rungs, the mathematician's recommended block-"
            "selection criterion is maximizing |pi_U(Gammabar)| (the size "
            "of the projected image of the diagonal subgroup Gammabar "
            "relevant to this construction), NOT |Ebar_U| (the raw "
            "quotient order) -- these can diverge. This producer's choice "
            "of block[0:9] as primary was made BEFORE this criterion was "
            "specified (chosen as 'first orbit found'); it was not "
            "selected by this criterion. Not retroactively re-justified "
            "in this pass."
        ),
        "d18_note": (
            "RESOLVED (was stale in v2, fixed here per item 7 2026-08-22): "
            "'D18' = block[36:45], now formally constructed in "
            "search/certs/koubou158_ladder_D18_v1_3_<date>.json (superseding "
            "D18 v1/v1.1/v1.2). The earlier 'support 108' reading was a "
            "misunderstanding, clarified by the mathematician: 'dim 108' "
            "refers to the AMBIENT space being small enough to list the "
            "separator's full 108 coordinate slots (zero included) in the "
            "cert, not that the separator's SUPPORT is 108. Measured "
            "support is 2, both for the historical full-108-dim separator "
            "and for the {4,6}-restricted one now primary at every "
            "NON-MEMBER block (see separator_46_restricted above)."
        ),
        "primary_result": {k: v for k, v in primary.items()},
        "l2_status": "HELD per commander instruction (27-point orbits do "
                     "not exist; GAP confirmed 16 orbits, all size 9; L2's "
                     "definition awaits mathematician correction)",
        "l0_status": "search/certs/koubou158_ladder_L0_v1_20260821.json "
                     "already produced (r108=3603, r109=3604, "
                     "non_member=True) but NOT yet checked for the same "
                     "'seeds vanish' structural pattern found here -- "
                     "flagged as unconfirmed, not assumed",
        "falsifier_byproducts_2026_08_22": {
            "block_0_9_not_a_universal_rejector": (
                "falsifier: block[0:9] does NOT reject every candidate "
                "target -- contrast targets built from x0=a_12, y0=a_13 "
                "(instead of a_23/a_34) come out MEMBER, not NON-MEMBER, "
                "at this same block. Verdicts here depend on Gammabar's "
                "faithfulness for the SPECIFIC generator pair in play, not "
                "on the block choice alone. Recorded as a design note, not "
                "independently re-derived in this pass."
            ),
            "sep46_none_abort_path_untested": (
                "the require(sep46 is not None, ...) abort path (this "
                "script would raise if the {4,6}-restricted code turned "
                "out empty) was probed by the falsifier with 3 attack "
                "variants and did not fire in any of them; this is an "
                "UNCONFIRMED-safe design note, not a proof the path is "
                "unreachable in general."
            ),
        },
        "regeneration_order_note": (
            "Operational note (item 5, 2026-08-22): regenerate in order "
            "L1 -> D18 -> checker only; a bulk/parallel re-run is NOT "
            "safe because D18 cites L1's cert by SHA pin and the checker "
            "cites L1's cert by SHA pin (both fail-closed on mismatch, by "
            "design -- not a bug to route around)."
        ),
        "wall_clock_seconds": elapsed,
        "grade": "candidate; CROSS-CHECKED -- search/check_koubou158_ladder_L1_v2_1.py "
                "(3-condition independent form: no AffineSystem, separate "
                "projection, direct per-row separator re-verification, "
                "PB4 relation word-for-word match, full FIXED_WORD "
                "transcription check) PASSED against this cert's "
                "predecessor (v2.1) for all 4 NON-MEMBER blocks including "
                "the {4,6}-restricted separator "
                "(crosscheck/check_koubou158_ladder_L1_v2_1_20260822.json). "
                "The canonical separator (separator_46_canonical, new in "
                "v2.2) has NOT yet been independently re-checked by a "
                "dedicated v2.2 checker pass -- flagged, not assumed. "
                "Falsifier 3rd-pass verdict: CONFIRMED "
                "(cross-checked-grade) as of the v2.1/v1.2/checker-v2.1 "
                "set; this v2.2 cert is the requested final polish before "
                "formal grading.",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_L1_v2_2_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_LADDER_L1_V2 primary_r108={primary['r108']} primary_r109={primary['r109']} "
          f"non_member_blocks={non_member_blocks} elapsed_s={elapsed:.2f} output={out_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
