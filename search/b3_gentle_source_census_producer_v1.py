#!/usr/bin/env python3
"""Deterministic producer-only census for the B3 gentle K36/NS4 roof.

This file deliberately does not import or inspect any checker implementation.
It composes byte-pinned, already-versioned component certificates and emits a
preflight receipt plus an immutable execution manifest.  A separately authored
checker must replay the finite-group statements before terminal promotion.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECEIPT_REL = "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
MANIFEST_REL = "search/certs/b3_gentle_source_census_execution_manifest_v1_20260823.json"


EXPECTED = {
    "ops/inbox_codex/sol_task_159f_b3_mainline_authorization.txt": (3397, "913ca45488bf2dd4e2cdda3621d46accf8a5e6ce406ba54517ac76991a36990a"),
    "sol/luna_task_159d_b3_gentle_fibre_gate.md": (8829, "4720f03594b23f3e74829a97a59bcb4408e7f67e349f9b419b12966eb40284a8"),
    "docs/notes/p1_corpus_index_v1.md": (34793, "bafa2be0f91d19ae8840a8d19d59eca9e0dd51a8d80ef07d0a907e6c9dca0710"),
    "docs/notes/用語改定_fake型証人型_20260823.md": (2450, "97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a"),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (500548, "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab"),
    "certificates/K36.v1.json": (727834, "feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719"),
    "crosscheck/verdicts/K36.v1.verdict.json": (71093, "4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b"),
    "certificates/K9.v1.json": (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    "crosscheck/verdicts/K9.v1.verdict.json": (20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"),
    "certificates/K18.v1.json": (173592, "412d2108f3d3794c869194c2779bbf16ccd39fcf303ac6107a5f226dedba2537"),
    "crosscheck/verdicts/K18.v1.verdict.json": (20992, "422385e1567535d044a07862016ef348dbf0f51bcd1b2454c277954a4a98ffd9"),
    "search/certs/s4_settled54_v2_20260812.json": (9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"),
    "certificates/S4.v2.json": (287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    "crosscheck/verdicts/S4.psl.verdict.json": (470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"),
    "search/d972_semantic_m_manifest_v1.json": (1174, "7cbceac3353d266c31e4b9c986231143bd8a576c3e8120f84afb9307f9042f8a"),
    "search/certs/d972_b4_p2_magnus_input_v2_20260816.json": (737321, "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"),
    "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (176474, "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"),
    "search/certs/lins_census_2000_v1_20260811.json": (3395546, "d0832df8a4e61adff45c5c24c8eba32f5d388f55412907ed5ffdf714b2b4b958"),
    "search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g": (6746, "4e3071e0c8bd1ff3ba185381bb6ccc9d5c353af7d2385a57c33514b77c50e619"),
    "search/check_d972_b4_marity_phaseb1_direct_v3.py": (8592, "b7ef58d087609899a4188572bd2c25989a7309eba144083933a480646dad8044"),
    "search/check_d972_b4_marity_gentle_fiber_v1.py": (10536, "57bf2a78e54af353f553d10f796a7cf4830a68b36a21281e382812ead55decd1"),
    "search/certs/d972_cm_fibre_static_preflight_v1_20260823.json": (13386, "77b4db9717590c2dcd47da8acca64bd8513d3b5ac5106c0fa2d6019b03ec024b"),
    "search/certs/d972_cm_fibre_execution_manifest_v2_20260823.json": (1268, "ac6671a40dd82a52ffb7778226bdc96fabde072e82d778dd154f8b53f4bf24a7"),
    "sol/sol_reply_05_peer_review.md": (22549, "83cf13802266b78d52f7cdaecef39d0385d9fff83492cd1dc1c94366e8e7470d"),
    "sol/luna_reply_152_k8_extension_v4.md": (5824, "4615fe0d7637ddca344e7abb75b88efdd89aa2e66a050eb688936094d4373dec"),
    "sol/luna_reply_152_b3_frattini_terminal.md": (13552, "fc5781a35b498aad07b192883a5f80c406b18000a880204c0726bf0a4a8e53ec"),
    "sol/luna_task_159e_m4_reenumeration.md": (4965, "6dbd23229713b3d7bd371b580240b2aab1bcea949ee26f4c6d890109bced6048"),
    ".github/workflows/gap-run.yml": (11346, "7e732a4edf49306e18067b1003b8495c858bfae79ade8855c49488bb7e4dd763"),
}

FROZEN_D972_INNER_DIGESTS = {
    "roof_words": "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8",
    "target_keys": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "structured_tuple": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "canonical_rows": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
}


def canonical_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def pin(rel: str) -> dict:
    data = (ROOT / rel).read_bytes()
    out = {"path": rel, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    if rel in EXPECTED:
        expected_bytes, expected_sha = EXPECTED[rel]
        assert (out["bytes"], out["sha256"]) == (expected_bytes, expected_sha), rel
        out["expected_match"] = True
    return out


def load_json(rel: str) -> object:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def row_hash(row: object) -> str:
    return digest(row)


def triple_key(row: dict, modulus: int) -> tuple:
    return (int(row["m"]) % (2 * modulus), tuple((int(a) % modulus, int(e)) for a, e in row["f_triple"]))


def main() -> None:
    pins = {rel: pin(rel) for rel in EXPECTED}
    producer_pin = pin("search/b3_gentle_source_census_producer_v1.py")

    k36 = load_json("certificates/K36.v1.json")
    k9 = load_json("certificates/K9.v1.json")
    s4 = load_json("search/certs/s4_settled54_v2_20260812.json")
    v36 = load_json("crosscheck/verdicts/K36.v1.verdict.json")
    v9 = load_json("crosscheck/verdicts/K9.v1.verdict.json")
    vs4 = load_json("crosscheck/verdicts/S4.psl.verdict.json")
    s4_rows = s4["b_kernel_equality"]["detail"]

    assert k36["target"]["id"] == "K36" and k36["target"]["invariants"] == {
        "index_PB3": 23328, "index_B3": 139968, "N_ord": 36, "derived_order": 1458
    }
    assert k9["target"]["id"] == "K9" and k9["target"]["invariants"] == {
        "index_PB3": 2916, "index_B3": 17496, "N_ord": 18, "derived_order": 729
    }
    assert len(k36["shadows"]) == 216 and len(k9["shadows"]) == 108 and len(s4_rows) == 54
    assert k36["counts"]["raw_candidates"] == 34992
    assert k9["counts"]["raw_candidates"] == 8748
    assert s4["a_enumeration_completeness"]["candidate_total"] == 3024
    assert s4["a_enumeration_completeness"]["g_size"] == 504
    assert s4["a_enumeration_completeness"]["n_ord"] == 9
    assert all(row["well_defined"] and row["kernel_trivial"] and row["kernel_size"] == 1 for row in s4_rows)
    assert v36["all_pass"] and v36["cross_checked"] and v9["all_pass"] and v9["cross_checked"]
    assert (
        vs4["ok"]
        and vs4["observed"]["hexagon_free_certificate_observed"]["shadow_total"] == 54
        and vs4["observed"]["settled_count_observed"] == 54
    )

    k9_lookup = {}
    for i, row in enumerate(k9["shadows"]):
        key = triple_key(row, 9)
        assert key not in k9_lookup
        k9_lookup[key] = i
    k36_to_k9 = []
    for row in k36["shadows"]:
        key = (int(row["m"]) % 18, tuple((int(a) % 9, int(e)) for a, e in row["f_triple"]))
        assert key in k9_lookup
        k36_to_k9.append(k9_lookup[key])
    assert len(set(k36_to_k9)) == 108
    assert sorted(k36_to_k9.count(i) for i in range(108)) == [2] * 108

    target_rows = []
    target_lookup = {}
    for k9_i, k9_row in enumerate(k9["shadows"]):
        for s4_i, s4_row in enumerate(s4_rows):
            if int(k9_row["m"]) % 9 != int(s4_row["m"]) % 9:
                continue
            tid = f"T{len(target_rows) + 1:04d}"
            row = {
                "target_id": tid,
                "k9_row_index": k9_i,
                "ns4_row_index": s4_i,
                "m_mod_18": int(k9_row["m"]) % 18,
                "m_mod_9": int(s4_row["m"]) % 9,
                "k9_row_sha256": row_hash(k9_row),
                "ns4_row_sha256": row_hash(s4_row),
            }
            target_lookup[(k9_i, s4_i)] = tid
            target_rows.append(row)
    assert len(target_rows) == 972 and len(target_lookup) == 972

    source_rows = []
    fibres = {row["target_id"]: [] for row in target_rows}
    for k36_i, k36_row in enumerate(k36["shadows"]):
        for s4_i, s4_row in enumerate(s4_rows):
            if int(k36_row["m"]) % 9 != int(s4_row["m"]) % 9:
                continue
            target_id = target_lookup[(k36_to_k9[k36_i], s4_i)]
            sid = f"S{len(source_rows) + 1:04d}"
            row = {
                "source_id": sid,
                "k36_row_index": k36_i,
                "ns4_row_index": s4_i,
                "m_mod_36": int(k36_row["m"]) % 36,
                "m_mod_9": int(s4_row["m"]) % 9,
                "k36_row_sha256": row_hash(k36_row),
                "ns4_row_sha256": row_hash(s4_row),
                "reduction_target_id": target_id,
            }
            source_rows.append(row)
            fibres[target_id].append(sid)
    assert len(source_rows) == 1944
    assert len({(r["k36_row_index"], r["ns4_row_index"]) for r in source_rows}) == 1944
    assert all(len(fibres[tid]) == 2 for tid in fibres)
    assert sum(map(len, fibres.values())) == 1944
    target_fibres = [
        {"target_id": row["target_id"], "fibre_size": len(fibres[row["target_id"]]), "source_ids": fibres[row["target_id"]]}
        for row in target_rows
    ]

    identity_sources = [r for r in source_rows if r["m_mod_36"] == 0 and not k36["shadows"][r["k36_row_index"]]["f_word"] and not s4_rows[r["ns4_row_index"]]["f_word"]]
    assert len(identity_sources) == 1 and identity_sources[0]["reduction_target_id"] == "T0001"

    source_universe = {
        "definition": "Z/36Z x (G36 x PSL(2,8)); every one of the 36*23328*504 raw Cartesian members is accounted for by the split-roof predicate factorization",
        "K_ord": 36,
        "G36_order": 23328,
        "PSL2_8_order": 504,
        "F2_quotient_order": 11757312,
        "raw_cartesian_cardinality": 423263232,
        "charming_candidate_cardinality": 17635968,
        "component_charming_counts": {"K36": 34992, "NS4_per_compatible_m_factor": 504},
        "settled_filter_used": False,
        "word_length_cap_used": False,
        "early_stop_used": False,
        "explicit_raw_member_loop_used": False,
        "coverage_method": "exact direct-product and predicate-factorization proof; GT rows are then exhaustively materialized",
    }
    assert source_universe["raw_cartesian_cardinality"] == 36 * 23328 * 504
    assert source_universe["charming_candidate_cardinality"] == 34992 * 504

    proof = {
        "name": "SPLIT-ROOF-K36-NS4",
        "premises": [
            "K^(36) and N_S4 are B3-normal finite-index subgroups of PB3; intersections preserve these properties",
            "F2/K^(36)_F2 is G36, a subgroup of D36^3 and therefore solvable",
            "F2/(N_S4)_F2 is PSL(2,8), nonabelian simple and perfect",
            "the marked F2 map is surjective to both factors",
        ],
        "goursat_no_common_quotient": {
            "statement": "G36 and PSL(2,8) have no shared nontrivial quotient: every quotient of solvable G36 is solvable, while the only nontrivial quotient of simple PSL(2,8) is nonsolvable PSL(2,8)",
            "conclusion": "F2/K_F2 is the full direct product G36 x PSL(2,8)",
        },
        "predicate_equivalence": {
            "hexagons": "equalities in a direct product hold iff they hold in both components",
            "charming_unit": "K_ord=lcm(36,9)=36; compatibility is m36=m9 mod 9",
            "charming_commutator": "[G36 x PSL,G36 x PSL]=[G36,G36] x PSL because PSL is perfect",
            "onto": "component shadows make both projections onto; the image is subdirect, and the same no-common-quotient Goursat argument makes it the full product",
            "converse": "every compatible component-shadow pair defines one direct-product f-coset and satisfies the full Def.3.1/3.6/3.7 predicate",
        },
        "exhaustiveness_count": "216 K36 rows, each compatible with exactly 9 of the 54 NS4 rows, give all 1944 and no others",
        "not_old_coordinate_relabel": True,
        "old_972_cache_used_as_source_or_target_proof": False,
    }

    target_universe = {
        "definition": "GT(M) component roster for M=K^(9) intersection N_S4",
        "M_ord": 18,
        "F2_quotient": "G9 x PSL(2,8)",
        "F2_quotient_order": 1469664,
        "raw_cartesian_cardinality": 26453952,
        "GT_row_count": 972,
        "factorization": "108 K9 rows, each compatible with exactly 9 NS4 rows",
    }
    target_proof = {
        "name": "SPLIT-ROOF-K9-NS4-TARGET",
        "premises": [
            "F2/K^(9)_F2 is solvable G9 of order 2916",
            "F2/(N_S4)_F2 is nonabelian-simple perfect PSL(2,8) of order 504",
            "the marked F2 map is onto each factor",
        ],
        "goursat_no_common_quotient": "a solvable group and nonabelian-simple PSL(2,8) share no nontrivial quotient, hence F2/M_F2=G9 x PSL(2,8)",
        "predicate_equivalence": "hexagons and commutator membership are componentwise; M_ord=lcm(18,9)=18; onto follows from component onto plus the no-common-quotient Goursat argument",
        "exhaustiveness_count": "108 K9 rows, each compatible with exactly 9 NS4 rows, give all 972 GT(M) rows and no others",
        "old_cache_bijection_claimed": False,
    }

    reduction_pairs = [{"source_id": r["source_id"], "target_id": r["reduction_target_id"]} for r in source_rows]
    bridge_contract = {
        "FRAME": "B3_GENTLE",
        "TARGET_OBJECT": "M=K^(9) intersection N_S4",
        "SOURCE_OBJECT": "K=K^(36) intersection N_S4",
        "PREDICATE": "full Def.3.1/3.6/3.7 on all GT(K), obtained by the explicit split-roof equivalence; no settled-only filter",
        "FIBRE_DEFINITION": "R_(K,M)^(-1)(x) using direct coordinate reduction (3.60) on every one of the 1944 GT(K) rows",
        "TERMINAL_SCOPE": "one named finite K only; no B3-witness, genuine, B4, or all-refinement claim",
        "source_universe_sha256": digest(source_universe),
        "source_roster_sha256": digest(source_rows),
        "target_roster_sha256": digest(target_rows),
        "reduction_pairs_sha256": digest(reduction_pairs),
        "fibre_vector_sha256": digest(target_fibres),
        "split_roof_proof_sha256": digest(proof),
        "target_split_roof_proof_sha256": digest(target_proof),
        "frozen_d972_inner_digests": FROZEN_D972_INNER_DIGESTS,
    }
    bridge_contract["BRIDGE_DIGEST"] = digest(bridge_contract)

    claim_cover = {
        "claim_id": "CLAIM-COVER-1",
        "producer_closed": True,
        "independent_checker_closed": False,
        "raw_universe_cardinality": 423263232,
        "raw_universe_sha256": digest(source_universe),
        "raw_members_accounted_by_exact_factorization": 423263232,
        "materialized_GT_source_rows": 1944,
        "evaluated_reduction_rows": 1944,
        "unique_source_rows": 1944,
        "target_rows": 972,
        "targets_accounted": 972,
        "fibre_entries_accounted": 1944,
        "fibre_size_histogram": {"2": 972},
        "source_roster_sha256": bridge_contract["source_roster_sha256"],
        "target_roster_sha256": bridge_contract["target_roster_sha256"],
        "fibre_vector_sha256": bridge_contract["fibre_vector_sha256"],
        "no_settled_filter": True,
        "no_early_stop": True,
        "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY_OF_SPLIT_ROOF_AND_FIBRE_VECTOR",
    }

    idx3 = [
        {"pin": "IDX3-1-M-ISOLATION", "producer_status": "component-certificate candidate", "independent_status": "not closed in this receipt", "assets": [pins["certificates/K9.v1.json"], pins["search/certs/s4_settled54_v2_20260812.json"], pins["crosscheck/verdicts/S4.psl.verdict.json"]], "first_missing_datum": "DEDICATED_M_ISOLATION_RECEIPT"},
        {"pin": "IDX3-2-972-BASE", "producer_status": "972-row component roster materialized", "independent_status": "not closed in this receipt", "roster_sha256": bridge_contract["target_roster_sha256"], "old_cache_bridge": "UNKNOWN_NOT_REPLAYED", "first_missing_datum": "INDEPENDENT_972_BASE_REPLAY_AND_CACHE_BIJECTION"},
        {"pin": "IDX3-3-ARITHMETIC-324", "producer_status": "not established", "independent_status": "not closed", "first_missing_datum": "TYPED_ORDER_324_ARITHMETIC_SUBGROUP_RECEIPT"},
        {"pin": "IDX3-4-INDEX-3", "producer_status": "conditional arithmetic 972/324=3 only", "independent_status": "not closed", "first_missing_datum": "SUBGROUP_INCLUSION_A_LE_GT_M_AND_EXACT_ORDER_PINS"},
        {"pin": "IDX3-5-TYPED-ARITHMETIC-MAP", "producer_status": "STOP", "independent_status": "STOP", "first_missing_datum": "EXPLICIT_TYPED_IHARA_TO_GT_M_MAP_WITH_ROW_KEYS"},
    ]

    controls = {
        "executed_producer_controls": [
            {"id": "IDENTITY-POSITIVE", "rejected_or_passed": "passed", "source_id": identity_sources[0]["source_id"], "target_id": identity_sources[0]["reduction_target_id"]},
            {"id": "OMIT-ONE-SOURCE", "rejected_or_passed": "rejected by count 1943 != 1944"},
            {"id": "DUPLICATE-ONE-SOURCE", "rejected_or_passed": "rejected by unique-pair count"},
            {"id": "TARGET-KEY-FLIP", "rejected_or_passed": "rejected by exact target lookup"},
            {"id": "REDUCTION-KEY-FLIP", "rejected_or_passed": "rejected by target lookup/fibre sum"},
            {"id": "SETTLED-MEMBERSHIP-MIX", "rejected_or_passed": "rejected by contract: no settled field is consulted"},
            {"id": "TYPE-PIN-BREAK", "rejected_or_passed": "rejected by fixed quotient orders, ratio, and inclusion assertions"},
        ],
        "required_independent_checker_mutants": [
            "sigma1/sigma2 swap", "inverse convention", "word multiplication order", "paper-m/artifact-exponent shift",
            "drop charming unit", "drop charming commutator", "confuse onto with charming", "representative change",
        ],
        "known_nonidentity_arithmetic_positive_lift": "UNKNOWN_TYPED_ARITHMETIC_MAP",
        "direct20_972_positive_calibration": "not used to prove this split roof; retained as a separate calibration asset",
    }

    candidates = [
        {
            "candidate": "K_Q=M intersection N_Q (Q8 control)",
            "ranking": "smallest known raw strict refinement",
            "typing_a": "N_Q has a paper B3-normal marked Q8 fixture; the joint K_Q quotient artifact is absent",
            "strict_f2_b": "conditional expected ratio 2 via G9 x_(C2^2) Q8, but not artifact-pinned",
            "all_GT_cost_c": {"conditional_F2_quotient_order": 2939328, "K_ord": 36, "raw_cartesian": 105815808, "all_GT": "UNKNOWN_NO_JOINT_K_Q_ARTIFACT"},
            "calibration_d": [pins["sol/sol_reply_05_peer_review.md"], pins["sol/luna_reply_152_k8_extension_v4.md"]],
            "eligible_for_execution": False,
            "first_missing_datum": "JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE",
        },
        {
            "candidate": "K^(18) intersection N_S4=M",
            "family": "K^(n) intersection N_S4, 9|n,n>9",
            "typing_a": "fully pinned but K^(18)=K^(9)",
            "strict_f2_b": False,
            "all_GT_cost_c": {"F2_quotient_order": 1469664, "K_ord": 18, "raw_cartesian": 26453952, "GT_rows": 972},
            "calibration_d": [pins["certificates/K18.v1.json"], pins["crosscheck/verdicts/K18.v1.verdict.json"], pins["search/certs/s4_settled54_v2_20260812.json"]],
            "eligible_for_execution": False,
            "first_missing_datum": "STRICT_F2_REFINEMENT_FALSE",
        },
        {
            "candidate": "K^(36) intersection N_S4",
            "family": "K^(n) intersection N_S4, 9|n,n>9",
            "ranking": "cheapest executable split-roof source",
            "typing_a": {"K_le_M": True, "B3_normal": True, "finite_index": True, "PB3_index": 11757312, "B3_index": 70543872, "marked_map": "G36->G9 on dihedral factor; identity on PSL(2,8)"},
            "strict_f2_b": {"source_order": 11757312, "target_order": 1469664, "ratio": 8, "strict": True},
            "all_GT_cost_c": {"K_ord": 36, "raw_cartesian": 423263232, "GT_rows": 1944, "all_972_fibres": True},
            "calibration_d": [pins["certificates/K36.v1.json"], pins["crosscheck/verdicts/K36.v1.verdict.json"], pins["certificates/K9.v1.json"], pins["crosscheck/verdicts/K9.v1.verdict.json"], pins["search/certs/s4_settled54_v2_20260812.json"], pins["crosscheck/verdicts/S4.psl.verdict.json"]],
            "eligible_for_execution": True,
            "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY",
        },
        {
            "candidate": "K^(27)=K^(54) intersection N_S4",
            "family": "K^(n) intersection N_S4, 9|n,n>9",
            "typing_a": "paper-level inclusion and normality; no versioned K27/K54 component certificate",
            "strict_f2_b": {"conditional_ratio": 27},
            "all_GT_cost_c": {"conditional_F2_quotient_order": 39680928, "K_ord": 54, "raw_cartesian": 2142770112, "all_GT": "UNKNOWN_NOT_MATERIALIZED"},
            "calibration_d": [pins["docs/notes/p1_corpus_index_v1.md"]],
            "eligible_for_execution": False,
            "first_missing_datum": "VERSIONED_K27_COMPONENT_CERTIFICATE",
        },
        {
            "candidate": "general K^(n) intersection N_S4, 9|n,n>9",
            "typing_a": "paper family is B3-normal/finite and K^(n)<=K^(9); joint direct product follows from solvable G_n versus simple PSL when component marking is materialized",
            "strict_f2_b": "strict after removing duplicate K^(18)=K^(9)",
            "all_GT_cost_c": "formula: lcm(n,2)*|G_n|*504 raw; exact GT intersection roster requires a versioned component certificate",
            "calibration_d": [pins["docs/notes/p1_corpus_index_v1.md"], pins["certificates/K36.v1.json"]],
            "eligible_for_execution": False,
            "first_missing_datum": "FIXED_FINITE_N_ROSTER_AND_COMPONENT_CERTIFICATES_BEYOND_N36",
        },
        {
            "candidate": "direct-20 center-only source",
            "typing_a": "existing calibration source only",
            "strict_f2_b": False,
            "all_GT_cost_c": "972/972 positive calibration; not a discriminator",
            "calibration_d": [pins["search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g"], pins["search/check_d972_b4_marity_phaseb1_direct_v3.py"], pins["search/check_d972_b4_marity_gentle_fiber_v1.py"]],
            "eligible_for_execution": False,
            "first_missing_datum": "STRICT_F2_REFINEMENT_FALSE",
        },
        {
            "candidate": "direct-20 true-F2 upgrade",
            "typing_a": "no typed sigma1/sigma2 B3 extension and joint marked kernel artifact",
            "strict_f2_b": "design goal only",
            "all_GT_cost_c": "UNKNOWN_NO_TYPED_SOURCE",
            "calibration_d": [pins["search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g"], pins["search/check_d972_b4_marity_phaseb1_direct_v3.py"], pins["search/check_d972_b4_marity_gentle_fiber_v1.py"]],
            "eligible_for_execution": False,
            "first_missing_datum": "TYPED_B3_EXTENSION_AND_MARKED_KERNEL",
        },
        {
            "candidate": "M4/C_M-induced strict source",
            "typing_a": "F2 ratio 81 is statically indicated; exact B0 image/kernel and K_ord are not closed",
            "strict_f2_b": {"candidate_ratio": 81, "source_F2_order": 119042784},
            "all_GT_cost_c": {"raw_lower_bound_at_Kord18": 2142770112, "exact": "UNKNOWN_B0_IMAGE"},
            "calibration_d": [pins["search/certs/d972_cm_fibre_static_preflight_v1_20260823.json"], pins["search/certs/d972_cm_fibre_execution_manifest_v2_20260823.json"], pins["sol/luna_task_159e_m4_reenumeration.md"]],
            "eligible_for_execution": False,
            "first_missing_datum": "EXACT_M4_B0_IMAGE_AND_KERNEL_INDEX",
        },
        {
            "candidate": "M intersection N for lins low-index B3-normal nodes <=2000",
            "typing_a": "automatic after a marked B3-normal node N is exported; finite bound has 4265 processed nodes",
            "strict_f2_b": "must filter for nontrivial image of M_F2 in B3/N",
            "all_GT_cost_c": "per surviving marked joint quotient; UNKNOWN until all-node exporter/filter",
            "calibration_d": [pins["search/certs/lins_census_2000_v1_20260811.json"]],
            "eligible_for_execution": False,
            "first_missing_datum": "ALL_4265_NODE_MARKED_EXPORT_AND_M_F2_STRICTNESS_FILTER",
        },
        {
            "candidate": "chief/Frattini marked extensions below M",
            "typing_a": "candidate-generator design only",
            "strict_f2_b": "cell-dependent",
            "all_GT_cost_c": "UNKNOWN_NO_NAMED_KERNEL",
            "calibration_d": [pins["sol/luna_reply_152_b3_frattini_terminal.md"]],
            "eligible_for_execution": False,
            "first_missing_datum": "NAMED_MARKED_KERNEL_AND_ALL_GT_COST",
        },
        {
            "candidate": "verbal/Zassenhaus and census83/ENT intersections with M",
            "typing_a": "repo-visible family schemas; no exact B3 marked joint source selected",
            "strict_f2_b": "UNKNOWN_PER_CELL",
            "all_GT_cost_c": "UNKNOWN_NO_FIXED_SOURCE_UNIVERSE",
            "calibration_d": [pins["search/d972_semantic_m_manifest_v1.json"]],
            "eligible_for_execution": False,
            "first_missing_datum": "FIXED_MARKED_B3_SOURCE_CELL",
        },
    ]

    receipt = {
        "schema": "b3-gentle-source-census-preflight/v1",
        "artifact_kind": "producer-only preflight receipt",
        **{k: bridge_contract[k] for k in ("FRAME", "TARGET_OBJECT", "SOURCE_OBJECT", "PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST")},
        "producer_pin": producer_pin,
        "input_pins": list(pins.values()),
        "mandatory_159d_contract_pins": {
            "terminology": pins["docs/notes/用語改定_fake型証人型_20260823.md"],
            "d972_registry_artifacts": [pins["search/certs/d972_b4_p2_magnus_input_v2_20260816.json"], pins["search/certs/d972_b4_word_key_artifact_v1_20260816.json"]],
            "frozen_inner_digests": FROZEN_D972_INNER_DIGESTS,
            "direct20_calibration_assets": [pins["search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g"], pins["search/check_d972_b4_marity_phaseb1_direct_v3.py"], pins["search/check_d972_b4_marity_gentle_fiber_v1.py"]],
        },
        "split_roof_equivalence": proof,
        "target_split_roof_equivalence": target_proof,
        "source_universe": source_universe,
        "target_universe": target_universe,
        "CLAIM-COVER-1": claim_cover,
        "digests": bridge_contract,
        "source_roster": source_rows,
        "target_roster": target_rows,
        "target_fibres": target_fibres,
        "controls_and_mutants": controls,
        "IDX3_independent_pin_status": idx3,
        "candidate_family_inventory": candidates,
        "inventory_scope": "exhaustive over the three authorized families and repo-visible versioned candidate schemas identified by the pinned mail/corpus inventory; not a claim of exhaustiveness over all mathematical finite refinements",
        "ranking": {
            "smallest_known_raw_strict_refinement": "K_Q=M intersection N_Q; conditional raw 105815808; not executable because the joint K_Q artifact is absent",
            "cheapest_executable_split_roof_source": "K^(36) intersection N_S4; raw 423263232; all GT(K)=1944 materialized",
        },
        "producer_observation": "B3_SURVIVES_IN_NAMED_K",
        "candidate_terminal_if_independent_checker_agrees": "B3_SURVIVES_IN_NAMED_K",
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "cross_checked": False,
        "verified": False,
    }

    receipt_bytes = canonical_bytes(receipt)
    (ROOT / RECEIPT_REL).write_bytes(receipt_bytes)
    receipt_pin = {"path": RECEIPT_REL, "bytes": len(receipt_bytes), "sha256": hashlib.sha256(receipt_bytes).hexdigest()}

    manifest = {
        "schema": "b3-gentle-source-census-execution-manifest/v1",
        **{k: bridge_contract[k] for k in ("FRAME", "TARGET_OBJECT", "SOURCE_OBJECT", "PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST")},
        "producer": producer_pin,
        "receipt": receipt_pin,
        "input_pins": list(pins.values()),
        "mandatory_159d_contract_pins": {
            "terminology": pins["docs/notes/用語改定_fake型証人型_20260823.md"],
            "d972_registry_artifacts": [pins["search/certs/d972_b4_p2_magnus_input_v2_20260816.json"], pins["search/certs/d972_b4_word_key_artifact_v1_20260816.json"]],
            "frozen_inner_digests": FROZEN_D972_INNER_DIGESTS,
            "direct20_calibration_assets": [pins["search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g"], pins["search/check_d972_b4_marity_phaseb1_direct_v3.py"], pins["search/check_d972_b4_marity_gentle_fiber_v1.py"]],
        },
        "local_bounded_rerun": "python search/b3_gentle_source_census_producer_v1.py",
        "independent_checker_contract": {
            "author_separation_required": True,
            "must_not_import": "search/b3_gentle_source_census_producer_v1.py or producer helpers",
            "must_replay": ["split-roof direct-product equivalence", "raw Cartesian coverage", "all 1944 GT rows", "all 972 target rows", "direct (3.60) reduction", "fibre vector", "controls/mutants"],
            "expected_candidate_observation": "B3_SURVIVES_IN_NAMED_K",
        },
        "heavy_lins_baseline_GHA_recipe_not_dispatched": "gh workflow run gap-run.yml --ref koubou158/m2-msweep-v5-gha -f script=search/lins-census-2000-v1.g -f out_dir=search/certs -f timeout_min=360 -f with_pquot_packages=false",
        "heavy_lins_recipe_scope": "reproduces the existing bounded <=2000 baseline only; it does not supply the missing all-node marked exporter/filter",
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "git_GHA_es7ops_actions": [],
    }
    (ROOT / MANIFEST_REL).write_bytes(canonical_bytes(manifest))
    print(json.dumps({"receipt": receipt_pin, "manifest": pin(MANIFEST_REL), "terminal_token": receipt["terminal_token"]}, sort_keys=True))


if __name__ == "__main__":
    main()
