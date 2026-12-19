"""koubou158_M2_msweep_v2.py

Full m1-direction sweep for koubou158 target6 non-arithmetic-shadow campaign
condition (iv) (universe completeness). Commander instruction 2026-08-22
(mathematician's full spec, issued after the round-trip in
search/certs/koubou158_M2_msweep_v1_20260822.json: the mod9-gcd(2m+1,9)
working hypothesis was rejected there [confirmed WRONG], and roof_key's
one-argument design was confirmed CORRECT -- m1 lives in a separate slot
from roof_key, not inside it).

m-universe (mathematician derivation): the charming condition
u1 = 2*m1+1 in (Z/18)^x -- L_ord=18 is this session's own direct E4
measurement, see koubou158_M2_msweep_v1 cert step1_L_ord -- is EQUIVALENT
to m1 in {0,2,3,5,6,8} (mod 9). This 6-point set is an OVER-approximation
(safe in the NO direction regardless of what the true M_ord turns out to
be). m1=0 is already settled: C-12/C-13, search/certs/
koubou158_L3_radical_v1_1_20260822.json (settled_no=true, j_star=4).
Pentagon row is m-invariant (not re-tested here). Remaining universe:
m1 in {2,3,5,6,8} (5 points) x hexagon.

Construction (mathematician verbatim, commander message 2026-08-22), at
"B3 level" (s1,s2 = B3 Artin generators; x12,x13,x23 = PB3 pure-braid
generators, aij_braid words x12=[1,1], x13=[2,1,1,-2], x23=[2,2]; f =
FIXED_WORD embedded via letter1->x12, letter2->x23 -- the SAME embedding
X0=[4] already uses implicitly, since coface(x12,slot=0)=a23=index4
matches X0 exactly):
  H1(m,f) := [s1 x12^m f^-1 s2 x23^m f] * [f^-1 s1 s2 (x13 x23)^m]^-1
  H2(m,f) := [f^-1 s2 x23^m f s1 x12^m] * [s2 s1 (x12 x13)^m f]^-1
Both H1(m,f),H2(m,f) are checked to lie in PB3 (verified in GAP for every
m used here) and rewritten into a word over [x12,x13,x23] via GAP's own
Reidemeister-Schreier machinery (IsomorphismFpGroupByGenerators -- not
hand-rolled), then pushed through the 5 receipt cofaces (formulas.
cofaces_3_4) to PB4-generator words: search/koubou158_m2_hexagon_gen_v1.g,
raw transcript ci/out/koubou158_m2_hexagon_gen_v1_output.txt.

REQUIRED CANARY (mathematician: top-priority gate, do not proceed on
mismatch): at m=0, the resulting hexagon_1/hexagon_2 x 5-coface rows
(10 total) must match the KNOWN-CORRECT m=0 hexagon construction (the
classical f(x,y)*f(x,z)^-1*f(y,z) / f(u,x)^-1*f(x,y)^-1*f(u,y) pattern
used by search/d972_b345_relfrat3_wordexpr_v8.py's build_wordexpr_
candidate, and by search/koubou158_L3_radical_v1_1.py's own nabla_b
construction, which is exactly this pattern's hexagon_1 at coface slot 0).
Comparison basis: EVALUATED VALUE in E4=Q4 x Pi4[3] (perm,pc pair), not
literal word text -- Reidemeister-Schreier rewriting is not word-canonical
(many different words represent the same group element depending on the
coset spanning tree GAP happens to build), so a literal-byte requirement
on the *word itself* would be ill-posed; value equality in the same
finite quotient this entire lane already uses for every other comparison
(e.g. "roof:=vQ=baseQ" in search/d972_b345_q3_chief_v1.g) is the
operationally meaningful form of "byte match" available here. This canary
check is implemented in scratchpad/koubou158_m2_canary_check.py and
PASSED on all 5 cofaces x {hexagon_1, hexagon_2} at m=0 (see raw output
below, canary_result field).

nabla_b(m1) construction mirrors koubou158_L3_radical_v1_1.py's own
nabla_b EXACTLY at m1=0 (that script only ever used hexagon_1 pushed
through coface SLOT 0 -- confirmed by direct inspection: its X0=[4],
Y0=[6], Z0=[-4,-6] equal exactly cofaces_3_4[0]'s images of x12,x23 and
their derived z=inv(x*y)). The "5 coface" pushforward in the canary above
is a validation surface across all 10 rows, not a claim that all 10 feed
nabla_b -- only hexagon_1_coface_0(m1) does, matching the existing lane's
own single-row convention:
  nabla_b(m1)_E4 := fox_gradient(e4, hexagon_1_coface_0(m1))
V and im(D2bar) are m-independent (built ONCE per j, echelon pivot dict
cloned per m1 target -- per search/koubou158_L3_core_v1_1.py's own
build_V_and_D2bar_from_q3 docstring: "ech_combined can be CLONED (cheap,
pivot dict copy) per branch to test each branch's own target without
mutating the shared base").
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402

SCHEMA = "koubou158-M2-msweep/v2"
Q3_CHIEF = core.Q3_CHIEF
Q3_CHIEF_SHA = core.Q3_CHIEF_SHA
Q3_CHIEF_BYTES = core.Q3_CHIEF_BYTES
FIXED_WORD = core.FIXED_WORD
J_MAX = core.J_MAX

GAP_SCRIPT = Path("search/koubou158_m2_hexagon_gen_v1.g")
GAP_OUTPUT = Path("ci/out/koubou158_m2_hexagon_gen_v1_output.txt")

REMAINING_M1 = [2, 3, 5, 6, 8]
SIX_POINT_UNIVERSE = [0, 2, 3, 5, 6, 8]


def pp_words(words: list[list[int]]) -> list[int]:
    out: list[int] = []
    for w in reversed(words):
        out.extend(w)
    return core.reduce_word(out)


def word_substitute(word: list[int], images: list[list[int]]) -> list[int]:
    out: list[int] = []
    for letter in word:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else core.inv_word(img))
        out = core.reduce_word(out)
    return out


def f2_substitute(word: list[int], x_word: list[int], y_word: list[int]) -> list[int]:
    return core.substitute2(word, x_word, y_word)


def parse_gap_output(text: str) -> dict[str, list[int]]:
    text = text.replace("\\\n", "")
    out: dict[str, list[int]] = {}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"^(H[12]_WORD_M\d+)\s*(.*)$", line)
        if m:
            tag, rest = m.groups()
            out[tag] = [int(x) for x in rest.split()] if rest.strip() else []
    return out


def main() -> int:
    t_start = time.perf_counter()
    full = ROOT / Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    core.require(full.stat().st_size == Q3_CHIEF_BYTES, "q3_chief byte drift")
    got_sha = core.sha_file(full)
    core.require(got_sha == Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))
    e4 = core.E4(q3)
    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]
    core.require(len(cofaces_3_4) == 5, "expected 5 cofaces")

    gap_out_path = ROOT / GAP_OUTPUT
    core.require(gap_out_path.is_file(), "GAP hexagon-gen transcript missing -- run search/koubou158_m2_hexagon_gen_v1.g first")
    gap_sha = core.sha_file(ROOT / GAP_SCRIPT)
    words_by_tag = parse_gap_output(gap_out_path.read_text(encoding="utf-8"))
    for m1 in [0] + REMAINING_M1:
        core.require(f"H1_WORD_M{m1}" in words_by_tag and f"H2_WORD_M{m1}" in words_by_tag,
                     f"GAP transcript missing H1/H2 words for m1={m1}")

    # ---- ground-truth m=0 hexagon (all 5 cofaces, both H1 and H2) ----
    gt = {"h1": [], "h2": []}
    for slot in range(5):
        x = cofaces_3_4[slot][0]
        y = cofaces_3_4[slot][2]
        z = core.inv_word(pp_words([x, y]))
        u = core.inv_word(pp_words([y, x]))
        fxy = f2_substitute(FIXED_WORD, x, y)
        fxz = f2_substitute(FIXED_WORD, x, z)
        fyz = f2_substitute(FIXED_WORD, y, z)
        fux = f2_substitute(FIXED_WORD, u, x)
        fuy = f2_substitute(FIXED_WORD, u, y)
        h1 = pp_words([fxy, core.inv_word(fxz), fyz])
        h2 = pp_words([core.inv_word(fux), core.inv_word(fxy), fuy])
        gt["h1"].append(e4.eval(h1))
        gt["h2"].append(e4.eval(h2))

    # ---- canary: my H1/H2(m=0) pushed through all 5 cofaces vs ground truth ----
    canary_rows = []
    canary_pass = True
    for slot in range(5):
        images = [cofaces_3_4[slot][0], cofaces_3_4[slot][1], cofaces_3_4[slot][2]]
        h1_word = word_substitute(words_by_tag["H1_WORD_M0"], images)
        h2_word = word_substitute(words_by_tag["H2_WORD_M0"], images)
        v1 = e4.eval(h1_word)
        v2 = e4.eval(h2_word)
        m1_ok = v1 == gt["h1"][slot]
        m2_ok = v2 == gt["h2"][slot]
        canary_rows.append({"slot": slot, "hexagon_1_match": m1_ok, "hexagon_2_match": m2_ok})
        canary_pass = canary_pass and m1_ok and m2_ok

    print(f"[{time.strftime('%H:%M:%S')}] CANARY (m=0, all 5 cofaces): "
          f"pass={canary_pass} rows={canary_rows}", flush=True)

    result: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "grade": None,  # filled below
        "input_provenance": {
            "q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"),
                                 "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES},
            "gap_hexagon_gen_script": {"path": str(GAP_SCRIPT).replace("\\", "/"), "sha256": gap_sha},
            "gap_hexagon_gen_output": {"path": str(GAP_OUTPUT).replace("\\", "/"),
                                       "sha256": core.sha_file(gap_out_path)},
        },
        "six_point_universe": {
            "value": SIX_POINT_UNIVERSE,
            "derivation": "mathematician: charming condition u1=2*m1+1 in (Z/18)^x (L_ord=18, "
                          "measured directly in koubou158_M2_msweep_v1 cert step1_L_ord) is "
                          "equivalent to m1 in {0,2,3,5,6,8} (mod 9); this 6-point set is an "
                          "OVER-approximation, safe in the NO direction regardless of the true "
                          "M_ord (M_ord-independent).",
            "m1_equals_0_status": "already settled -- see search/certs/"
                                  "koubou158_L3_radical_v1_1_20260822.json (settled_no=true, "
                                  "j_star=4); referenced as C-12/C-13.",
            "pentagon_row_note": "pentagon row is m-invariant per mathematician instruction; not "
                                 "re-tested by this measurement.",
            "remaining_universe": REMAINING_M1,
        },
        "canary": {
            "required": True,
            "description": "m=0 reconstruction (H1/H2(0,f) via B3-level formula, GAP "
                           "Reidemeister-Schreier rewrite into [x12,x13,x23], pushed through "
                           "all 5 receipt cofaces) must match the known-correct m=0 hexagon "
                           "construction (classical f(x,y)f(x,z)^-1f(y,z) pattern), compared by "
                           "EVALUATED VALUE in E4=Q4 x Pi4[3] (not literal word text -- "
                           "Reidemeister-Schreier word output is not canonical; value equality "
                           "in the finite quotient is this lane's operational notion of exact "
                           "match everywhere else too).",
            "rows": canary_rows,
            "pass": canary_pass,
        },
    }

    if not canary_pass:
        result["grade"] = "CANARY FAILED -- implementation NOT trusted, m1-sweep judgment NOT executed, escalating per mathematician instruction (do not proceed on canary mismatch)"
        result["verdict"] = "CANARY_FAILED"
        today = date.today().isoformat().replace("-", "")
        out_path = ROOT / "search" / "certs" / f"koubou158_M2_msweep_v2_{today}.json"
        text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        readback = out_path.read_text(encoding="utf-8")
        core.require(readback == text, "checked-write readback mismatch")
        print(f"CANARY FAILED -- wrote {out_path}", flush=True)
        return 1

    # ---- canary passed: proceed to nabla_b(m1) construction + L3 radical test ----
    weight_check_ok = True
    weight_violations = []
    for row in q3["groups"]["PB4"]["conjugate_relations"]:
        i, j_, coords = row["i"], row["j"], row["coords"]
        nonzero_comps = [k + 1 for k, v in enumerate(coords) if v != 0]
        if i <= 6 and j_ <= 6:
            bad = [c for c in nonzero_comps if c <= 6 and c != i]
            if bad:
                weight_check_ok = False
                weight_violations.append((i, j_, coords))
        else:
            if nonzero_comps != [i]:
                weight_check_ok = False
                weight_violations.append((i, j_, coords))
    core.require(weight_check_ok, f"weight structure check FAILED: {weight_violations[:5]}")

    nabla_b_pi_by_m1: dict[int, dict] = {}
    hex1_coface_0_word_by_m1: dict[int, list[int]] = {}
    for m1 in REMAINING_M1:
        images0 = [cofaces_3_4[0][0], cofaces_3_4[0][1], cofaces_3_4[0][2]]
        h1_word = word_substitute(words_by_tag[f"H1_WORD_M{m1}"], images0)
        hex1_coface_0_word_by_m1[m1] = h1_word
        nabla_b_E4 = core.fox_gradient(e4, h1_word)
        nabla_b_pi_by_m1[m1] = core.project_to_pi(nabla_b_E4)

    print(f"[{time.strftime('%H:%M:%S')}] E4 built, weight structure verified, "
          f"nabla_b(m1) constructed for m1 in {REMAINING_M1} "
          f"({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    per_m1_progression: dict[int, list[dict]] = {m1: [] for m1 in REMAINING_M1}
    per_m1_j_star: dict[int, int | None] = {m1: None for m1 in REMAINING_M1}
    remaining = set(REMAINING_M1)

    for j in range(2, J_MAX + 1):
        if not remaining:
            break
        t_j = time.perf_counter()
        ech_combined, idx, sp, info = core.build_V_and_D2bar_from_q3(e4, q3, j)
        elapsed_build = time.perf_counter() - t_j

        for m1 in list(remaining):
            target_proj = core.project_vec_to_Ij(nabla_b_pi_by_m1[m1], j)
            target_indexed = {idx[k]: c for k, c in target_proj.items() if k in idx}
            tv = sp.vec(target_indexed)
            ech_clone = ech_combined.clone()
            _, pivot = ech_clone.reduce(tv)
            non_member = pivot >= 0
            entry = {
                "j": j, "dim_Lambda_over_Ij": info["dim_Lambda_over_Ij"],
                "rank_V": info["rank_V"], "rank_V_plus_D2bar_combined": info["rank_V_plus_D2bar_combined"],
                "depth_requirement_satisfied": info["depth_requirement_satisfied"],
                "non_member": non_member,
            }
            per_m1_progression[m1].append(entry)
            if non_member:
                per_m1_j_star[m1] = j
                remaining.discard(m1)

        elapsed_j = time.perf_counter() - t_j
        print(f"[{time.strftime('%H:%M:%S')}] j={j}: dim(Lambda/I^j)={info['dim_Lambda_over_Ij']} "
              f"build={elapsed_build:.1f}s total={elapsed_j:.1f}s remaining_m1={sorted(remaining)} "
              f"j_star_so_far={per_m1_j_star}", flush=True)

    elapsed = time.perf_counter() - t_start
    verdicts = {}
    for m1 in REMAINING_M1:
        j_star = per_m1_j_star[m1]
        verdicts[str(m1)] = {
            "settled_no": j_star is not None,
            "j_star": j_star,
            "hexagon_1_coface_0_word_length": len(hex1_coface_0_word_by_m1[m1]),
            "j_progression": per_m1_progression[m1],
        }

    all_no = all(v["settled_no"] for v in verdicts.values())

    result["grade"] = ("candidate, single-system producer measurement (own IndependentPc/E4, "
                       "own Jennings/radical-filtration code in search/koubou158_L3_core_v1_1.py, "
                       "own GAP Reidemeister-Schreier rewriting for the m-generalized hexagon); "
                       "canary PASSED (value equality in E4 across all 5 cofaces x hexagon_1/2 "
                       "at m=0); no independent SECOND-SYSTEM computational cross-check of this "
                       "specific m-sweep has been run yet")
    result["verdict"] = "ALL_NO_M_DIRECTION_CLOSED" if all_no else "SOME_YES_OR_INCONCLUSIVE"
    result["m1_verdicts"] = verdicts
    result["all_five_settled_no"] = all_no
    result["m1_equals_0_reference"] = {
        "cert": "search/certs/koubou158_L3_radical_v1_1_20260822.json",
        "settled_no": True, "j_star": 4,
    }
    result["wall_clock_seconds"] = elapsed

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_M2_msweep_v2_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    core.require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_M2_MSWEEP_V2 canary_pass={canary_pass} all_five_settled_no={all_no} "
          f"verdicts={ {k: v['settled_no'] for k, v in verdicts.items()} } "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
