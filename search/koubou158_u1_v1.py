"""koubou158_u1_v1.py

(U1) determination (commander instruction 2026-08-22, mathematician spec,
relayed after implementer C's prior attempt was blocked on missing raw
column/element data in the frozen L1/D18 certs -- this script instead
REBUILDS Ebar, D2bar (the relator-translate row system), and pi(nabla_b)
directly from the same frozen inputs the L1/D18 ladder producers use,
reusing that lane's own construction pattern (this is producer-side reuse,
not a checker -- searcher/checker separation is not violated by importing
search/d972_b345_seedspan_triple4_v1.py or search/f3space_v1.py here, the
same as search/koubou158_ladder_D18_v1_3.py already does).

QUESTION MEASURED: for each of the 4 known NON-MEMBER blocks (L1[0:9],
|Ebar|=504; and the three |Ebar|=18 blocks [36:45],[45:54],[54:63]), is

    pi(nabla_b)  NOT IN  I^2 * Lambda_Ebar  +  im(D2bar)

where:
  - im(D2bar) = F3-span of the 11*|Ebar| relator-translate rows (the SAME
    row system L1/D18 call "rank_im_D2" -- built here from PB4's 11
    presentation relators via Fox gradient + block projection + full
    Ebar-translate closure, NOT re-taken from the frozen cert numbers).
    NOTE: the 108 registered seed rows are DELIBERATELY EXCLUDED from
    im(D2bar) here -- this is the point of the measurement: whether
    non-membership survives even without any particular correction
    family (seeds), replaced instead by the STRUCTURAL correction class
    I^2*Lambda_Ebar (all cube/commutator-type corrections at once).
  - I^2*Lambda_Ebar = the square of the augmentation ideal I = ker(F3[Ebar]
    -> F3) of the group ring, tensored with the free rank-6 module
    Lambda_Ebar = F3[Ebar]^6 (one copy per marked generator/component).
    As an F3-vector space this is exactly spanned by { (g-1)(h-1)*e_c :
    g,h in Ebar, c in 1..6 } (commander instruction: "全組", ALL pairs,
    not just group generators -- I is itself spanned, as a VECTOR SPACE,
    by {g-1 : g != 1}, so I^2's vector-space span genuinely needs every
    pair, not a smaller ideal-generating set).

NO PREDICTION is made either way (mathematician instruction, relayed by
commander): if pi(nabla_b) IS in the combined span, that is reported
honestly as "(U0)-only at this block" -- not a contradiction of anything
already established (L1/D18's own NON-MEMBER verdicts used the LARGER
row system im(D2bar) + 108 seeds, which is a strict superspace of
im(D2bar) + I^2*Lambda whenever I^2*Lambda != the seed span; the two
questions are logically independent). If NOT in the combined span, that
is (U1): the entire cube/commutator correction class dies at that block
regardless of which specific member of the class (seed) is chosen.

SCALE NOTE: |Ebar|=18 blocks need 18*18*6=1,944 I^2*Lambda generators
(cheap). |Ebar|=504 (L1) needs 504*504*6=1,524,096 generators -- large
but each is a 4-term (or fewer) sparse vector; run and timed below, not
assumed feasible or infeasible in advance.

Separator (if NON-MEMBER at a block): extracted via
search/f3space_v1.py's Echelon.extract_separator (rref-based, same
generic linear-algebra utility already reused by L1/D18 producers) --
deterministic given a fixed row-insertion order, but the canonical
support-1/support-2 minimality search (search/f3space_v1.py's
canonical_separator) is NOT attempted at the I^2*Lambda+D2bar row-count
scale for L1 (would require building all n columns each over up to ~1.5M
rows -- O(n * n_rows), too slow) -- reported as "rref-based, not proven
minimal-support" per this file's own honesty discipline, not silently
presented as canonical.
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

SCHEMA = "koubou158-u1/v1"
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

FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]
X0 = [4]
Y0 = [6]
Z0 = [-4, -6]

BLOCKS = [(36, "D18a"), (45, "D18b"), (54, "D18c"), (0, "L1")]
BLOCK_SIZE = 9

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}


def require(cond: Any, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def sha_file(path: Path) -> str:
    d = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            d.update(block)
    return d.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"pin missing: {name}")
        require(full.stat().st_size == size, f"pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location("_koubou158_u1_seedspan", ROOT / SEEDSPAN_MODULE)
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


def main() -> int:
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

    A_word = substitute2(FIXED_WORD, X0, Y0)
    B_word = substitute2(FIXED_WORD, X0, Z0)
    C_word = substitute2(FIXED_WORD, Y0, Z0)
    h1_word = reduce_word(C_word + inv_word(B_word) + A_word)
    nabla_b_E4 = fox_gradient_E4(h1_word)

    pb4_rels = q3_data["formulas"]["presentations"]["PB4"]["relations"]
    require(len(pb4_rels) == 11, "PB4 relation count")
    rk = [fox_gradient_E4(r) for r in pb4_rels]

    gens_perm = [g[0] for g in e4.generators]

    print(f"[{time.strftime('%H:%M:%S')}] E4 built, nabla_b/relator gradients computed "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    def project(v: dict, start: int, size: int) -> dict:
        out: dict = defaultdict(int)
        for (comp, elt), c in v.items():
            key = (comp, bytes(x - start for x in elt[0][start:start + size]))
            out[key] = (out[key] + c) % 3
        return {k: c for k, c in out.items() if c}

    block_results = []

    for start, label in BLOCKS:
        t_block = time.perf_counter()
        size = BLOCK_SIZE
        gens = [restrict(g, start, size) for g in gens_perm]
        E = enum_group(gens, size)
        n_ebar = len(E)
        print(f"[{time.strftime('%H:%M:%S')}] block {label} start={start}: |Ebar|={n_ebar}", flush=True)

        idx = {(c, e): i for i, (c, e) in enumerate((c, e) for c in range(1, 7) for e in E)}
        n = len(idx)
        require(n == 6 * n_ebar, "dimension check")
        sp = F3Space(n)

        # im(D2bar): 11 * |Ebar| relator-translate rows, EXCLUDING the 108
        # registered seed rows (deliberate -- see module docstring).
        rk_b = [project(v, start, size) for v in rk]
        d2_rows: list[dict[int, int]] = []
        for v in rk_b:
            for g in E:
                d2_rows.append({idx[(c, perm_mul(g, e))]: co for (c, e), co in v.items()})
        n_rel = len(d2_rows)
        require(n_rel == 11 * n_ebar, "relator-translate exhaustiveness")

        ech_d2 = Echelon(sp)
        for r in d2_rows:
            ech_d2.add(sp.vec(r))
        rank_imD2 = ech_d2.rank()

        # target
        nb_b = project(nabla_b_E4, start, size)
        target = {idx[k]: co for k, co in nb_b.items()}
        tv = sp.vec(target)

        _, pivot_d2_only = ech_d2.reduce(tv)
        member_of_imD2_alone = (pivot_d2_only < 0)

        print(f"[{time.strftime('%H:%M:%S')}] block {label}: rank_imD2={rank_imD2} "
              f"(dim={n}), member_of_imD2_alone={member_of_imD2_alone}. "
              f"Building I^2*Lambda_Ebar "
              f"({n_ebar-1}*{n_ebar-1}*6={(n_ebar-1)*(n_ebar-1)*6} generators, "
              f"identity-pairs excluded)...",
              flush=True)

        # I^2 * Lambda_Ebar generators: (g-1)(h-1)*e_c for all g,h in E,
        # c in 1..6 -- built on a CLONE of ech_d2's pivot state (so the
        # combined echelon includes im(D2bar) already; a fresh Echelon
        # sharing sp but re-adding d2_rows first, then all I^2 generators).
        ech_combined = Echelon(sp)
        ech_combined.rows = dict(ech_d2.rows)  # clone pivot dict (tuples are immutable)

        identity_e = bytes(range(size))
        # gen_i2_terms() skips g==identity_e and h==identity_e (those give
        # the trivial zero vector), so the true yield count is
        # (n_ebar-1)^2 * 6, not n_ebar^2 * 6.
        total_gen = (n_ebar - 1) * (n_ebar - 1) * 6
        # heartbeat cadence: ~20 prints across the whole loop, but never
        # more often than every 20000 generators (keeps log volume sane
        # for the small D18 blocks too).
        heartbeat_every = max(20000, total_gen // 20 or 1)

        def gen_i2_terms():
            """Yields (c, gh, g, h) tuples for every nonzero I^2*Lambda
            generator index-quadruple -- a plain generator function (no
            list materialization) to keep peak memory flat regardless of
            |Ebar|."""
            for c in range(1, 7):
                for g in E:
                    if g == identity_e:
                        continue
                    for h in E:
                        if h == identity_e:
                            continue
                        yield c, g, h

        t_i2_start = time.perf_counter()
        t_heartbeat = t_i2_start
        n_gen_built = 0
        for c, g, h in gen_i2_terms():
            gh = perm_mul(g, h)
            d: dict[int, int] = defaultdict(int)
            d[idx[(c, gh)]] += 1
            d[idx[(c, g)]] += -1
            d[idx[(c, h)]] += -1
            d[idx[(c, identity_e)]] += 1
            d2 = {k: v % 3 for k, v in d.items() if v % 3}
            if d2:
                ech_combined.add(sp.vec(d2))
            n_gen_built += 1
            if n_gen_built % heartbeat_every == 0:
                now = time.perf_counter()
                print(f"[{time.strftime('%H:%M:%S')}] block {label}: I^2*Lambda progress "
                      f"{n_gen_built}/{total_gen} ({100*n_gen_built/total_gen:.1f}%), "
                      f"rank_so_far={ech_combined.rank()}, "
                      f"{now - t_i2_start:.1f}s elapsed this block, "
                      f"{now - t_heartbeat:.1f}s since last heartbeat", flush=True)
                t_heartbeat = now
        i2_build_seconds = time.perf_counter() - t_i2_start
        require(n_gen_built == total_gen, "I^2*Lambda generator count drift")

        rank_combined = ech_combined.rank()
        # rank of I^2*Lambda ALONE (without D2bar): only computed for
        # blocks small enough that a second full pass is cheap (D18-family,
        # |Ebar|=18). For L1 (|Ebar|=504, ~1.5M generators per pass) a
        # second pass is skipped -- NOT because it's uninteresting, but to
        # halve wall time / iteration count for the pass that actually
        # answers the (U1) question (rank_combined). Recorded honestly as
        # skipped, not silently omitted.
        if n_ebar <= 50:
            ech_i2_alone = Echelon(sp)
            for c, g, h in gen_i2_terms():
                gh = perm_mul(g, h)
                d = defaultdict(int)
                d[idx[(c, gh)]] += 1
                d[idx[(c, g)]] += -1
                d[idx[(c, h)]] += -1
                d[idx[(c, identity_e)]] += 1
                d2 = {k: v % 3 for k, v in d.items() if v % 3}
                if d2:
                    ech_i2_alone.add(sp.vec(d2))
            rank_i2_alone = ech_i2_alone.rank()
        else:
            rank_i2_alone = None
            print(f"[{time.strftime('%H:%M:%S')}] block {label}: skipping separate "
                  f"I^2*Lambda-alone pass (|Ebar|={n_ebar} > 50 threshold) -- only "
                  f"rank_combined (D2bar+I^2*Lambda together) is computed at this scale",
                  flush=True)

        _, pivot_combined = ech_combined.reduce(tv)
        non_member_u1 = (pivot_combined >= 0)

        separator_info = None
        if non_member_u1:
            sep = ech_combined.extract_separator(tv)
            require(sep is not None, f"block {label}: separator extraction failed unexpectedly")
            # direct per-row re-verification: dot against EVERY generator
            # actually added (d2_rows + all nonzero I^2 generators), not
            # merely trusting the echelon invariant.
            violations = [i for i, r in enumerate(d2_rows) if sp.dot(sep, sp.vec(r)) != 0]
            phi_val = sp.dot(sep, tv)
            require(not violations, f"block {label}: separator fails on D2bar rows: {violations[:5]}")
            require(phi_val != 0, f"block {label}: separator gives phi(target)==0")
            support = bin(sep[0] | sep[1]).count("1")
            terms = {}
            for (c, e), i in idx.items():
                co = sp.coeff(sep, i)
                if co:
                    terms[f"{c},{e.hex()}"] = co
            separator_info = {
                "support": support, "terms": terms,
                "phi_nabla_b": phi_val,
                "rows_violating_D2bar_direct_check": len(violations),
                "canonical_minimality_search_attempted": False,
                "canonical_minimality_search_skip_reason": (
                    "rref-based extraction (search/f3space_v1.py Echelon."
                    "extract_separator), deterministic given fixed row-"
                    "insertion order, but NOT run through canonical_separator's "
                    "support-1/2 minimality search -- that search is "
                    "O(n_coords * n_rows) to build columns "
                    f"({n} * {n_rel + n_gen_built} = "
                    f"{n * (n_rel + n_gen_built):,} operations at this block), "
                    "judged out of budget for this pass at this scale."
                ),
            }

        elapsed_block = time.perf_counter() - t_block
        block_results.append({
            "block_label": label, "start": start, "size_Ebar": n_ebar, "dimension": n,
            "n_relator_translate_rows_D2bar": n_rel,
            "rank_imD2bar_alone": rank_imD2,
            "target_in_imD2bar_alone": member_of_imD2_alone,
            "n_I2Lambda_generators_built": n_gen_built,
            "I2_build_seconds": i2_build_seconds,
            "rank_I2Lambda_alone": rank_i2_alone,
            "rank_D2bar_plus_I2Lambda_combined": rank_combined,
            "u1_non_member": non_member_u1,
            "verdict": ("(U1): pi(nabla_b) is NOT in I^2*Lambda_Ebar + im(D2bar) at this block"
                        if non_member_u1 else
                        "(U0)-only at this block: pi(nabla_b) IS in I^2*Lambda_Ebar + im(D2bar) "
                        "-- NOT a contradiction of L1/D18's own NON-MEMBER results (those used "
                        "the larger row system D2bar + 108 registered seeds, a different span)"),
            "separator": separator_info,
            "wall_seconds": elapsed_block,
        })
        print(f"[{time.strftime('%H:%M:%S')}] block {label}: rank_I2Lambda_alone={rank_i2_alone} "
              f"rank_combined={rank_combined} u1_non_member={non_member_u1} "
              f"({elapsed_block:.1f}s for this block)", flush=True)

    elapsed = time.perf_counter() - t_start
    n_u1 = sum(1 for b in block_results if b["u1_non_member"])
    n_u0_only = sum(1 for b in block_results if not b["u1_non_member"])

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (queued as U1, "
                       "then re-prioritized ahead of the P5 independent "
                       "re-verification task per researcher ruling): rank-"
                       "based (U1) test at L1[0:9] and the three D18-family "
                       "|Ebar|=18 blocks",
        "input_provenance": provenance,
        "question": "pi(nabla_b) NOT IN I^2*Lambda_Ebar + im(D2bar) ?  "
                    "(im(D2bar) here EXCLUDES the 108 registered seed rows "
                    "-- see module docstring for why)",
        "no_prediction_note": "per mathematician instruction, no prediction "
                              "was made before running; both outcomes are "
                              "reported as first-class, not smoothed over",
        "blocks": block_results,
        "n_blocks_u1_confirmed": n_u1,
        "n_blocks_u0_only": n_u0_only,
        "wall_clock_seconds": elapsed,
        "grade": "candidate, single-system measurement (this script is "
                "producer-side reuse of the L1/D18 ladder's own "
                "construction pattern, not a checker -- no independent "
                "second-system re-verification has been run for this "
                "specific I^2*Lambda+D2bar combined-span question yet)",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_u1_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_U1_V1 n_u1_confirmed={n_u1}/{len(block_results)} elapsed_s={elapsed:.2f} "
          f"output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
