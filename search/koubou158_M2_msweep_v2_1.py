"""koubou158_M2_msweep_v2_1.py

Re-run of m1=3 and m1=5 ONLY (m1=2,6,8 already settled_no with
depth_requirement_satisfied=True at j*=4 in search/certs/
koubou158_M2_msweep_v2_20260822.json -- not re-run here, that result
stands unchanged).

Commander instruction 2026-08-22 (v2.1 re-run order): the v2 sweep's NO
for m1=3,5 (both j*=7) came with depth_requirement_satisfied=False AT
THAT SAME j -- per search/koubou158_L3_core_v1_1.py's own docstring, "a
depth shortfall is the only failure mode that could produce a FALSE NO".
Fix: use a COMPLETE (non-pruned) BFS submodule closure (search/
koubou158_L3_core_completebfs_v1.py, new file, does not modify core_v1_1)
that expands every distinct nonzero raw vector up to depth j-1 regardless
of pivot status, so depth_requirement_satisfied becomes true by
construction whenever the frontier is genuinely exhausted (not an
artifact of pruning). Loop j upward (2..J_MAX=12) until EITHER:
  (a) non_member=True AND depth_requirement_satisfied=True at the same j
      -> settled_no, trustworthy, m-direction closes at this point, OR
  (b) J_MAX exhausted without a depth-trustworthy NO -> inconclusive
      (a NO seen earlier under the pruned BFS does NOT count; only a NO
      with depth satisfied counts here), OR
  (c) if a genuine MEMBER verdict emerges and persists to J_MAX -> also
      reported as inconclusive-toward-J_MAX (this lane never confirms
      genuine membership, only ever NO or inconclusive, per the shared
      core's own early-stop-soundness note: YES at any finite j proves
      nothing, only NO does).
Whichever outcome appears is recorded as-is -- no prediction, no
preference for NO over member (per commander: "member に反転したらそれ
も一級の結果").

nabla_b(m1) construction is UNCHANGED from v2 (same hexagon_1_coface_0(m1)
words, same GAP transcript, same canary -- already PASSED and not
re-litigated here); only the submodule-closure algorithm for the 11
PB4-relator span changes.

Two interpretive calls flagged in v2 (value-equality canary instead of
literal word-byte match; hexagon_1_coface_0-only generalization of
nabla_b) are UNCHANGED here and are pending mathematician sign-off in
parallel per commander instruction ("再走はそれを待たずに開始してよい").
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
import koubou158_L3_core_completebfs_v1 as cbfs  # noqa: E402

SCHEMA = "koubou158-M2-msweep/v2.1"
Q3_CHIEF = core.Q3_CHIEF
Q3_CHIEF_SHA = core.Q3_CHIEF_SHA
Q3_CHIEF_BYTES = core.Q3_CHIEF_BYTES
FIXED_WORD = core.FIXED_WORD
J_MAX = core.J_MAX

GAP_SCRIPT = Path("search/koubou158_m2_hexagon_gen_v1.g")
GAP_OUTPUT = Path("ci/out/koubou158_m2_hexagon_gen_v1_output.txt")

TARGETS = [3, 5]
V2_CERT = "search/certs/koubou158_M2_msweep_v2_20260822.json"


def word_substitute(word: list[int], images: list[list[int]]) -> list[int]:
    out: list[int] = []
    for letter in word:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else core.inv_word(img))
        out = core.reduce_word(out)
    return out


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

    gap_out_path = ROOT / GAP_OUTPUT
    core.require(gap_out_path.is_file(), "GAP hexagon-gen transcript missing")
    gap_sha = core.sha_file(ROOT / GAP_SCRIPT)
    words_by_tag = parse_gap_output(gap_out_path.read_text(encoding="utf-8"))

    nabla_b_pi_by_m1: dict[int, dict] = {}
    hex1_coface_0_word_by_m1: dict[int, list[int]] = {}
    images0 = [cofaces_3_4[0][0], cofaces_3_4[0][1], cofaces_3_4[0][2]]
    for m1 in TARGETS:
        core.require(f"H1_WORD_M{m1}" in words_by_tag, f"missing H1 word for m1={m1}")
        h1_word = word_substitute(words_by_tag[f"H1_WORD_M{m1}"], images0)
        hex1_coface_0_word_by_m1[m1] = h1_word
        nabla_b_E4 = core.fox_gradient(e4, h1_word)
        nabla_b_pi_by_m1[m1] = core.project_to_pi(nabla_b_E4)

    print(f"[{time.strftime('%H:%M:%S')}] E4 built, nabla_b(m1) constructed for m1={TARGETS} "
          f"(unchanged from v2) ({time.perf_counter() - t_start:.1f}s elapsed)", flush=True)

    per_m1_progression: dict[int, list[dict]] = {m1: [] for m1 in TARGETS}
    per_m1_outcome: dict[int, dict] = {m1: {"status": "PENDING"} for m1 in TARGETS}
    remaining = set(TARGETS)

    for j in range(2, J_MAX + 1):
        if not remaining:
            break
        t_j = time.perf_counter()
        try:
            ech_combined, idx, sp, info = cbfs.build_V_and_D2bar_from_q3_complete(e4, q3, j)
        except RuntimeError as exc:
            print(f"[{time.strftime('%H:%M:%S')}] j={j}: ABORTED -- {exc}", flush=True)
            for m1 in list(remaining):
                per_m1_outcome[m1] = {"status": "ABORTED_RESOURCE_CAP", "at_j": j, "error": str(exc)}
            remaining.clear()
            break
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
                "min_depth_reached_across_relators": info["min_depth_reached_across_relators"],
                "total_vectors_explored": info["total_vectors_explored"],
                "non_member": non_member,
            }
            per_m1_progression[m1].append(entry)
            if non_member and info["depth_requirement_satisfied"]:
                per_m1_outcome[m1] = {"status": "SETTLED_NO_DEPTH_TRUSTWORTHY", "j_star": j}
                remaining.discard(m1)
            elif non_member and not info["depth_requirement_satisfied"]:
                print(f"[{time.strftime('%H:%M:%S')}] j={j} m1={m1}: non_member=True but "
                      f"depth STILL not satisfied under complete BFS -- continuing to next j "
                      f"(not accepting this NO)", flush=True)

        elapsed_j = time.perf_counter() - t_j
        print(f"[{time.strftime('%H:%M:%S')}] j={j}: dim(Lambda/I^j)={info['dim_Lambda_over_Ij']} "
              f"build={elapsed_build:.1f}s total={elapsed_j:.1f}s remaining_m1={sorted(remaining)} "
              f"outcomes_so_far={ {k: v['status'] for k, v in per_m1_outcome.items()} }", flush=True)

    for m1 in TARGETS:
        if per_m1_outcome[m1]["status"] == "PENDING":
            per_m1_outcome[m1] = {"status": "J_MAX_EXHAUSTED_INCONCLUSIVE", "j_max": J_MAX}

    elapsed = time.perf_counter() - t_start

    verdicts = {}
    for m1 in TARGETS:
        verdicts[str(m1)] = {
            "outcome": per_m1_outcome[m1],
            "hexagon_1_coface_0_word_length": len(hex1_coface_0_word_by_m1[m1]),
            "j_progression": per_m1_progression[m1],
        }

    all_settled_trustworthy = all(v["outcome"]["status"] == "SETTLED_NO_DEPTH_TRUSTWORTHY"
                                  for v in verdicts.values())
    any_aborted = any(v["outcome"]["status"] == "ABORTED_RESOURCE_CAP" for v in verdicts.values())
    any_inconclusive = any(v["outcome"]["status"] == "J_MAX_EXHAUSTED_INCONCLUSIVE"
                           for v in verdicts.values())

    if all_settled_trustworthy:
        top_verdict = "M3_M5_SETTLED_NO_DEPTH_TRUSTWORTHY"
    elif any_aborted:
        top_verdict = "RESOURCE_CAP_ABORTED_SEE_PER_M1_OUTCOME"
    elif any_inconclusive:
        top_verdict = "J_MAX_EXHAUSTED_INCONCLUSIVE_SEE_PER_M1_OUTCOME"
    else:
        top_verdict = "MIXED_SEE_PER_M1_OUTCOME"

    result: dict[str, Any] = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "supersedes_note": f"re-runs ONLY m1 in {TARGETS} from {V2_CERT} (kept unchanged, "
                          "no-rename policy) -- that cert's m1=2,6,8 results "
                          "(settled_no, depth_requirement_satisfied=True at j*=4) are NOT "
                          "re-litigated and remain authoritative for those 3 points. This cert "
                          "supersedes v2's m1=3,5 verdicts ONLY, because those specific rows "
                          "had depth_requirement_satisfied=False at the j where non_member "
                          "first appeared -- an untrustworthy-by-construction NO per "
                          "search/koubou158_L3_core_v1_1.py's own documented soundness caveat.",
        "top_level_verdict": top_verdict,
        "top_level_depth_status_note": "EVERY j-progression row below carries its own "
                                       "depth_requirement_satisfied field (complete-BFS "
                                       "variant); a NO is only accepted as settled_no when "
                                       "depth_requirement_satisfied=True AT THE SAME j -- see "
                                       "per-m1 outcome.status for the accepted/rejected call.",
        "method": {
            "closure_variant": "complete (non-pruned) BFS, search/koubou158_L3_core_completebfs_v1.py",
            "difference_from_v2": "v2 used core.submodule_closure_with_depth, which only "
                                  "re-enqueues a raw vector for further expansion when its "
                                  "projection added a NEW PIVOT to the echelon -- this can "
                                  "prune away branches that are linearly-dependent-so-far but "
                                  "would still yield new pivots one step deeper. This module's "
                                  "submodule_closure_complete expands EVERY distinct nonzero "
                                  "raw vector (deduped by fingerprint) up to depth j-1 "
                                  "regardless of pivot status.",
            "resource_cap": cbfs.EXPAND_CAP_PER_RELATOR,
            "resource_cap_note": "per-relator raw-vector expansion cap; hitting it aborts "
                                 "honestly (ABORTED_RESOURCE_CAP) rather than silently "
                                 "truncating or crashing the 8GB machine.",
        },
        "interpretive_calls_pending_mathematician_signoff": [
            "canary comparison by EVALUATED VALUE in E4 rather than literal GAP "
            "Reidemeister-Schreier word-text (non-canonical word output)",
            "nabla_b(m1) generalizes ONLY hexagon_1_coface_0(m1), matching the existing "
            "koubou158_L3_radical_v1_1.py driver's own single-row convention -- not all 10 "
            "hexagon rows",
        ],
        "input_provenance": {
            "q3_chief_receipt": {"path": str(Q3_CHIEF).replace("\\", "/"),
                                 "sha256": Q3_CHIEF_SHA, "bytes": Q3_CHIEF_BYTES},
            "gap_hexagon_gen_script": {"path": str(GAP_SCRIPT).replace("\\", "/"), "sha256": gap_sha},
            "gap_hexagon_gen_output": {"path": str(GAP_OUTPUT).replace("\\", "/"),
                                       "sha256": core.sha_file(gap_out_path)},
            "v2_cert_reference": V2_CERT,
        },
        "m1_equals_2_6_8_reference": {
            "cert": V2_CERT,
            "status": "unchanged, not re-run -- settled_no with depth_requirement_satisfied=True "
                     "at j*=4 for all three",
        },
        "m1_verdicts": verdicts,
        "grade": "candidate, single-system producer measurement; complete-BFS closure fixes "
                "the specific pruning risk flagged for m1=3,5 in v2, but is still the SAME "
                "underlying producer system (own IndependentPc/E4/fox-gradient code) -- no "
                "independent second-system computational cross-check yet",
        "wall_clock_seconds": elapsed,
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_M2_msweep_v2_1_{today}.json"
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    core.require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_M2_MSWEEP_V2_1 top_verdict={top_verdict} "
          f"outcomes={ {k: v['status'] for k, v in per_m1_outcome.items()} } "
          f"elapsed_s={elapsed:.2f} output={out_path.as_posix()}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
