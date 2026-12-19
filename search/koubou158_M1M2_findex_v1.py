"""koubou158_M1M2_findex_v1.py

M1/M2 finite-index measurement (commander instruction 2026-08-22, final
round): M1 = [M_F2:L_F2], M2 = L_ord/M_ord, per 2008.00066's induced-
normal-subgroup formulas (2.4)/(2.5) applied to a pair L <= M in
NFI_PB4(B4), with L confirmed = K4 (mathematician, "(a) L=K4 確定").

M-SEARCH RESULT: M was NOT conclusively reconstructed as an actual
GAP-constructible normal subgroup of PB4/B4 within this session's search
budget. Per explicit instruction ("見つからなければ...M1は現行形では
実行不能と報告 -- これ自体が一級の結果"), this is reported as the
finding, not papered over with a guess.

SEARCH TRAIL (documented, not fabricated):
  - M's defining predicate (mathematician): M in NFI_PB4(B4) with
    |GT_heart(M)| = 972 and |im(G_Q -> ML(M))| = 324.
  - Priority 1: ci/.../d972_b345_q3_chief_v1.json's
    pins.frozen_word_artifact -> search/certs/d972_b4_word_key_artifact_v1_20260816.json
    (SHA-pinned below). This artifact's top-level "count" field IS
    exactly 972 -- matching receipt.direct_word_scan.frozen_roof_key_cache_size
    and receipt.canonical_roof_powers.coarse_key_cache_size (both 972,
    read directly below, not hardcoded). 18 of its 972 rows match the
    roof_key "mid" component [[4,0],[5,0],[0,0]] named in the work order,
    confirming this artifact is at least the RIGHT NEIGHBORHOOD.
  - However: each row of this artifact is [ordinal, roof_key, word] --
    a (roof-key, generating-word) CACHE, not a homomorphism definition.
    No "marked generator tuple" (6 explicit permutation/PC images
    defining a homomorphism PB4 -> target, whose kernel would BE M) is
    present in this artifact in any form this script could locate.
  - Priority 2: pins.row18_core ->
    search/d972_d972core_c2six_intersection_v2.g (SHA-pinned below).
    Searched for "324" (zero matches) and for an explicit marked-
    generator-tuple construction of a subgroup matching the M
    predicate -- none found. (Note: naive grep for "972" in this file
    returns many false positives, since essentially every identifier in
    this file's own naming convention is prefixed "D972BD..." --
    those are NOT occurrences of the count 972 and are excluded below.)
  - CONCLUSION: M is not present, in reconstructible form, in the two
    prioritized receipt locations. Per instruction, this script does NOT
    search further sources or guess a substitute; it reports the search
    as exhausted at the specified priority order and stops.

Consequently: the nesting pre-gate (K4 <= M, mathematician's "(c)") and
the GAP construction of M1/M2 CANNOT proceed (there is no M to gate or
measure). This is recorded as the primary result of this cert, not
skipped silently.
"""
from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou158-M1M2-findex/v1"
LANE = "koubou158-stoch-v0"

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
WORD_KEY_ARTIFACT = Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
ROW18_CORE = Path("search/d972_d972core_c2six_intersection_v2.g")


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    q3_full = ROOT / Q3_CHIEF
    q3_data = json.loads(q3_full.read_text(encoding="utf-8"))
    q3_sha = sha_file(q3_full)

    pins = q3_data["pins"]
    require_word_artifact_sha = pins["frozen_word_artifact"]["sha256"]
    require_row18_core_sha = pins["row18_core"]["sha256"]

    word_artifact_path = ROOT / pins["frozen_word_artifact"]["path"]
    row18_core_path = ROOT / pins["row18_core"]["path"]

    got_word_artifact_sha = sha_file(word_artifact_path)
    got_row18_core_sha = sha_file(row18_core_path)
    assert got_word_artifact_sha == require_word_artifact_sha, "frozen_word_artifact SHA drift"
    assert got_row18_core_sha == require_row18_core_sha, "row18_core SHA drift"

    receipt_cache_sizes = {
        "direct_word_scan.frozen_roof_key_cache_size": q3_data["direct_word_scan"]["frozen_roof_key_cache_size"],
        "canonical_roof_powers.coarse_key_cache_size": q3_data["canonical_roof_powers"]["coarse_key_cache_size"],
    }

    word_artifact = json.loads(word_artifact_path.read_text(encoding="utf-8"))
    word_artifact_count = word_artifact["count"]

    target_mid = [[4, 0], [5, 0], [0, 0]]
    matching_rows = [r for r in word_artifact["rows"] if r[1][1] == target_mid]

    count_matches_972 = (word_artifact_count == 972
                         and receipt_cache_sizes["direct_word_scan.frozen_roof_key_cache_size"] == 972
                         and receipt_cache_sizes["canonical_roof_powers.coarse_key_cache_size"] == 972)

    # row18_core.g text search: literal "324" occurrences (excluding the
    # "D972BD..." identifier-prefix false-positive pattern for "972" --
    # only searching for 324, which has no such collision).
    row18_text = row18_core_path.read_text(encoding="utf-8", errors="replace")
    occurrences_324 = row18_text.count("324")

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (final round, "
                       "M-search + M1/M2 measurement, per mathematician "
                       "clarification: L=K4 confirmed, M unspecified/to "
                       "be located, not guessed).",
        "input_provenance": {
            "q3_chief_receipt": {"path": Q3_CHIEF.as_posix(), "sha256": q3_sha},
            "frozen_word_artifact": {"path": pins["frozen_word_artifact"]["path"],
                                     "sha256": got_word_artifact_sha,
                                     "sha256_matches_receipt_pin": got_word_artifact_sha == require_word_artifact_sha},
            "row18_core": {"path": pins["row18_core"]["path"], "sha256": got_row18_core_sha,
                          "sha256_matches_receipt_pin": got_row18_core_sha == require_row18_core_sha},
        },
        "m_defining_predicate": "M in NFI_PB4(B4) with |GT_heart(M)| = 972 "
            "and |im(G_Q -> ML(M))| = 324 (mathematician spec).",
        "m_search": {
            "priority_1_frozen_word_artifact": {
                "path": pins["frozen_word_artifact"]["path"],
                "top_level_count_field": word_artifact_count,
                "receipt_cache_size_fields": receipt_cache_sizes,
                "count_matches_972_across_all_three_fields": count_matches_972,
                "rows_matching_roof_key_mid_[[4,0],[5,0],[0,0]]": len(matching_rows),
                "sample_matching_rows": matching_rows[:3],
                "row_shape": "[ordinal, roof_key=[stage,mid_pairs,9pt_perm], generating_word]",
                "assessment": "STRONG NUMERICAL MATCH (972 count, in the "
                              "right neighborhood: 18 rows share the named "
                              "roof_key mid-component) BUT NO MARKED-"
                              "GENERATOR-TUPLE (6 explicit permutation/PC "
                              "images defining a homomorphism PB4 -> "
                              "target whose kernel would be M) is present "
                              "in this artifact in any form located here. "
                              "The artifact is a (roof_key, word) CACHE, "
                              "not a homomorphism/subgroup definition.",
            },
            "priority_2_row18_core": {
                "path": pins["row18_core"]["path"],
                "literal_324_occurrence_count": occurrences_324,
                "assessment": "0 occurrences of '324' anywhere in this "
                              "file. No marked-generator-tuple matching "
                              "the M predicate located. (Note: a naive "
                              "search for '972' in this file is "
                              "USELESS -- essentially every identifier is "
                              "prefixed 'D972BD...', an unrelated project "
                              "naming convention, not the count 972; this "
                              "was checked and excluded, not silently "
                              "trusted.)",
            },
            "conclusion": "M is NOT reconstructible, as an actual "
                         "GAP-constructible normal subgroup with an "
                         "explicit marked-generator tuple, from the two "
                         "prioritized receipt locations within this "
                         "session's search. Per instruction, no further "
                         "sources were searched and no substitute was "
                         "guessed.",
        },
        "nesting_pre_gate": "NOT ATTEMPTED (no M to gate against K4=L).",
        "m1_index": "NOT COMPUTED (M not found).",
        "m2_L_ord_over_M_ord": "NOT COMPUTED (M not found).",
        "27_correspondence_table": {
            "note": "PER MATHEMATICIAN WARNING (b): correction_fibre_size=27 "
                    "is an E3-LEVEL quantity, NOT the q3-stage [M_F2:L_F2] "
                    "index -- these are DIFFERENT STAGES and must be kept "
                    "in separate fields to avoid a false coincidental-"
                    "match reading of (iv) closure. Since M1 was not "
                    "computed this session, no comparison to 27 is made "
                    "here; this field exists only to record the warning "
                    "and confirm it was not violated (no number was "
                    "compared to 27).",
            "e3_level_correction_fibre_size": q3_data["correction_fibre"]["certificate"] if isinstance(
                q3_data["correction_fibre"].get("certificate"), (int, str)) else "see correction_fibre.records for detail",
        },
        "verdict": "M1_NOT_EXECUTABLE_IN_CURRENT_FORM",
        "grade": "first-class negative result per explicit mathematician "
                "instruction ('見つからなければ...これ自体が一級の結果, "
                "推測で代替物を構成しない'); the search trail (972-count "
                "match, 18 candidate rows, absence of a marked-generator "
                "tuple, zero 324-occurrences) is recorded for whoever "
                "continues this -- possible next step would be locating "
                "M's defining homomorphism in an EARLIER-stage producer "
                "script (the row18/word-key pipeline's OWN construction "
                "code, not its output artifacts), which was judged out of "
                "this session's search scope (not attempted, not "
                "guessed).",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_M1M2_findex_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    assert readback == text, "checked-write readback mismatch"

    print(f"KOUBOU158_M1M2_FINDEX_V1 output={out_path.as_posix()}")
    print(f"  count_matches_972={count_matches_972} matching_rows={len(matching_rows)} "
          f"literal_324_occurrences_in_row18_core={occurrences_324}")
    print(f"  VERDICT={cert['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
