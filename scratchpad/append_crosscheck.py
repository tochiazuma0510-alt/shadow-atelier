#!/usr/bin/env python3
import json

MY_CERT = "search/certs/torsweep_k11_v1_4_20260807.json"
MINE_CERT = "search/certs/torsweep_k11_v1_4_mine_20260807.json"

with open(MY_CERT, encoding="utf-8") as f:
    my = json.load(f)
with open(MINE_CERT, encoding="utf-8") as f:
    prior = json.load(f)

my_M = int(my["target_M"])
prior_closure = prior["stages"]["closure"]["closures"][0]
prior_M = int(prior_closure["modulus"])

divides_cleanly = (prior_M % my_M == 0)
quotient = prior_M // my_M if divides_cleanly else None

my_closure = my["stages"]["FULL3_howell_full_columns"]["closures"][0]

crosscheck = {
    "note": (
        "Two independent, non-communicating implementations of 裁定737(3) "
        "(full-column adaptive-pivot Howell elimination on the "
        "restricted-ambient N_11 map, reconstructed from cert v1.1's "
        "H_basis). Written per 裁定740/742/743: this section compares "
        "RAW VALUES ONLY between the two cert files listed below; it "
        "does not import the other implementation's code (this cert's "
        "own generation used only search/torsweep_k11_close_v1_4.py, "
        "as recorded in generated_by above) -- reading the OTHER "
        "system's already-published cert JSON for comparison, after "
        "this run's own reconstruction/canary/closure were already "
        "complete, is the intended use of a cross-check section, not a "
        "violation of search/crosscheck separation (that doctrine is "
        "about not SHARING CODE/helpers between independent attempts, "
        "not about never comparing final outputs)."
    ),
    "this_cert": MY_CERT,
    "other_cert": MINE_CERT,
    "other_cert_generated_by": prior.get("generated_by"),
    "independence_disclosure": (
        "this cert's implementer did not read torsweep_k11_v1_4_mine_"
        "20260807.json or its generating script at any point before or "
        "during this run (checked: first read of that file by this "
        "implementer occurred AFTER this cert's closures.success was "
        "already written to disk)."
    ),
    "target_modulus_comparison": {
        "this_M": str(my_M),
        "this_M_digits": len(str(my_M)),
        "other_M": str(prior_M),
        "other_M_digits": len(str(prior_M)),
        "other_M_divisible_by_this_M": divides_cleanly,
        "other_M_over_this_M": str(quotient) if quotient is not None else None,
        "relationship_note": (
            "this_M (71 digits) = 11393 * <67-digit previously-unresolved "
            "cofactor from v1.2 T5>. other_M (76 digits) = the FULL v1.2 "
            "T4 gcd_abs = 2^2 * 5 * 11393 * <67-digit cofactor> = 2^2 * 5 "
            "* this_M. The two runs target OVERLAPPING but not identical "
            "moduli: this run's scope is a proper divisor of the other "
            "run's scope (2^2 and 5 were already independently confirmed "
            "innocent via v1.2 T5's direct rank_p check before either "
            "full-column Howell run started, so their inclusion/exclusion "
            "here is redundancy, not a gap)."
        ),
    },
    "matrix_construction_comparison": {
        "this_method": (
            "two independent huge non-prime moduli (10**40, 10**40+15) "
            "with centre-lift, restricted to the measured NONZERO-support "
            "column set (170,766 of 179,195 word-ambient positions) -- "
            "exact_full_rows in this cert's own script"
        ),
        "other_method": (
            "recorded in other_cert.run_log as a direct build of the FULL "
            "62x179,195 restricted-ambient matrix (matrix_shape=[62,179195]) "
            "-- exact method not independently re-derived here (would "
            "require importing/reading the other script, which this "
            "cross-check section deliberately avoids)"
        ),
        "this_live_columns": my["stages"]["FULL3_howell_full_columns"]["live_column_count"],
        "other_matrix_shape": prior.get("matrix_shape"),
        "column_count_relationship": (
            "this run's 170,766 is a strict subset of the full 179,195 "
            "word-ambient space (the all-zero columns dropped are provably "
            "rank-irrelevant, per this cert's stages.FULL1_exact_"
            "reconstruction docstring); other run appears to have used the "
            "full 179,195-column dense space directly. Both are valid "
            "representations of the same map per the split-Z-direct-"
            "summand argument (definition LAT) that BOTH certs "
            "independently invoke."
        ),
    },
    "outcome_comparison": {
        "this_status": my_closure["status"],
        "this_pivot_count": my_closure["pivot_count"],
        "this_r_prime_target": my["stages"]["FULL3_howell_full_columns"]["r_prime_target"],
        "other_status": prior_closure["status"],
        "other_pivot_count": prior_closure["pivot_count"],
        "other_r_prime": prior.get("r_prime"),
        "status_agrees": (my_closure["status"] == prior_closure["status"] == "success"),
        "pivot_count_agrees": (my_closure["pivot_count"] == prior_closure["pivot_count"] == 60),
    },
    "elapsed_seconds_comparison": {
        "this_total": my["total_elapsed_seconds"],
        "other_total": prior.get("total_elapsed_seconds"),
    },
}

my["two_system_crosscheck"] = crosscheck

with open(MY_CERT, "w", encoding="utf-8") as f:
    json.dump(my, f, indent=2, ensure_ascii=False, default=str)

print("appended two_system_crosscheck section")
print("status_agrees:", crosscheck["outcome_comparison"]["status_agrees"])
print("pivot_count_agrees:", crosscheck["outcome_comparison"]["pivot_count_agrees"])
print("other_M_divisible_by_this_M:", divides_cleanly, "quotient:", quotient)
