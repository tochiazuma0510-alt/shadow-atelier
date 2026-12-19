#!/usr/bin/env python3
"""Independent v2 baseline for the corrected 159n/159o canaries.

This program is intentionally pre-receipt.  It imports only the frozen v1
checker lineage and the explicitly pinned pre-existing Q0 artifact.  It never
opens a producer source, helper, report, receipt, or manifest.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import pathlib
import sys
import time
from collections import Counter

from sympy import __version__ as sympy_version
from sympy.combinatorics import Permutation, PermutationGroup


ROOT = pathlib.Path(__file__).resolve().parents[1]
V1_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
V1_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"
Q0_PATH = ROOT / "ci" / "b345_157en_artifacts_32458556448" / "d972_b345_q3_chief_v1.json"
Q0_BYTES = 231570
Q0_SHA256 = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_bytes(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest(obj: object) -> str:
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    actual_bytes = path.stat().st_size
    if actual_bytes != expected_bytes:
        raise RuntimeError(f"PIN_BYTES_MISMATCH:{path}:{actual_bytes}!={expected_bytes}")
    actual_sha = sha256_file(path)
    if actual_sha != expected_sha256:
        raise RuntimeError(f"PIN_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256}")
    return path.read_bytes()


def load_v1():
    bind_file(V1_PATH, V1_PATH.stat().st_size, V1_SHA256)
    spec = importlib.util.spec_from_file_location("pent_v1_frozen", V1_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen v1 checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


v1 = load_v1()


def perm_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(left[right[i]] for i in range(len(left)))


def perm_inv(value: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(value)
    for i, image in enumerate(value):
        out[image] = i
    return tuple(out)


def eval_perm_word(word: tuple[int, ...], generators: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    result = tuple(range(len(generators[0])))
    inverses = tuple(perm_inv(g) for g in generators)
    for letter in word:
        step = generators[letter - 1] if letter > 0 else inverses[-letter - 1]
        result = perm_mul(result, step)
    return result


def concrete_brunnian_witness(alg3, alg4) -> dict[str, object]:
    for a, b, c in itertools.product(range(1, 7), repeat=3):
        word = v1.comm_word((a,), v1.comm_word((b,), (c,)))
        value = alg4.eval_word(word)
        deletions = v1.deletion_values(alg3, word)
        if value != alg4.one and all(x == alg3.one for x in deletions):
            return {
                "word": word,
                "word_sha256": digest(word),
                "q4_coords": alg4.coords(value),
                "q4_coords_sha256": digest(alg4.coords(value)),
                "four_deletions_identity": [True, True, True, True],
            }
    raise AssertionError("no nonidentity Brunnian degree-3 witness")


def deletion_omission_mutant(alg3, alg4) -> dict[str, object]:
    for a, b, c in itertools.product(range(1, 7), repeat=3):
        word = v1.comm_word((a,), v1.comm_word((b,), (c,)))
        if alg4.eval_word(word) == alg4.one:
            continue
        values = v1.deletion_values(alg3, word)
        flags = [x == alg3.one for x in values]
        if flags.count(False) == 1:
            return {
                "word": word,
                "word_sha256": digest(word),
                "deletions_identity": flags,
                "omitting_deletion_zero_based": flags.index(False),
            }
    raise AssertionError("no deletion-omission discriminator")


def prime_semantics(p: int) -> dict[str, object]:
    started = time.perf_counter()
    alg2 = v1.TruncatedGroupAlgebra(p, 2, ())
    alg3 = v1.TruncatedGroupAlgebra(p, 3, v1.PB3_RELATORS)
    alg4 = v1.TruncatedGroupAlgebra(p, 6, v1.PB4_RELATORS)
    expected_filtration = {
        "F2": (1, 2, 4, 8),
        "PB3": (1, 3, 7, 15),
        "PB4": (1, 6, 25, 90),
    }
    observed_filtration = {
        "F2": alg2.filtration_dimensions(),
        "PB3": alg3.filtration_dimensions(),
        "PB4": alg4.filtration_dimensions(),
    }
    if observed_filtration != expected_filtration:
        raise AssertionError(f"filtration mismatch p={p}: {observed_filtration}")

    q2_words, q2_elements = v1.enumerate_group(alg2, alg2.generators)
    _, q3_elements = v1.enumerate_group(alg3, alg3.generators)
    expected_q2 = p**7
    expected_q3 = p**9
    if len(q2_elements) != expected_q2 or len(q3_elements) != expected_q3:
        raise AssertionError(f"quotient order mismatch p={p}: {len(q2_elements)}/{len(q3_elements)}")

    x, y = alg2.generators
    seed_commutator = v1.comm(alg2, x, y)
    conjugates = [alg2.mul(alg2.mul(alg2.inv(g), seed_commutator), g) for g in q2_elements]
    derived = v1.subgroup_generated(alg2, conjugates)
    if len(derived) != p**3:
        raise AssertionError(f"derived order mismatch p={p}: {len(derived)}")
    # For a two-generator group, the normal closure of [x,y] is the full
    # derived subgroup.  Check the defining generator commutators directly;
    # an exhaustive |Q2|^2 pair scan would add no independent theorem input.
    if any(
        v1.comm(alg2, a, b) not in derived
        for a in alg2.generators
        for b in alg2.generators
    ):
        raise AssertionError(f"derived subgroup misses a generator commutator p={p}")

    gx, ga13, gy = alg3.generators
    central = alg3.mul(alg3.mul(gx, ga13), gy)
    q3_marked_orders = {
        "x": v1.element_order(alg3, gx),
        "y": v1.element_order(alg3, gy),
        "c": v1.element_order(alg3, central),
    }
    n_ord = math.lcm(*q3_marked_orders.values())
    if n_ord != p**2:
        raise AssertionError(f"N_ord mismatch p={p}: {n_ord}")

    sorted_derived = sorted(derived)
    instrument_records: list[dict[str, object]] = []
    defect_cache: dict[tuple[int, ...], tuple[int, ...]] = {}
    defect_histogram: Counter[str] = Counter()
    first_nonidentity = None
    order_discriminator = None
    orientation_discriminator = None
    for value in sorted_derived:
        fword = q2_words[value]
        literal = v1.q4_defect(alg4, fword)
        wrong = v1.q4_defect(alg4, fword, True)
        defect_cache[value] = literal
        deletion_values = v1.deletion_values(alg3, v1.residual_word(fword))
        if any(x != alg3.one for x in deletion_values):
            raise AssertionError(f"literal BRUN-DEF deletion failure p={p}")
        literal_coords = alg4.coords(literal)
        wrong_coords = alg4.coords(wrong)
        is_identity = literal == alg4.one
        defect_histogram[digest(literal_coords)] += 1
        record = {
            "f_word": fword,
            "f_key": digest(alg2.coords(value)),
            "literal_defect_coords": literal_coords,
            "literal_defect_identity": is_identity,
            "wrong_order_defect_coords": wrong_coords,
            "four_deletions_identity": [x == alg3.one for x in deletion_values],
        }
        instrument_records.append(record)
        if not is_identity and first_nonidentity is None:
            first_nonidentity = record
        if not is_identity and orientation_discriminator is None and literal != alg4.inv(literal):
            orientation_discriminator = {
                "f_word": fword,
                "literal_coords": literal_coords,
                "inverse_coords": alg4.coords(alg4.inv(literal)),
            }
        if literal != wrong and order_discriminator is None:
            factors = {name: alg4.eval_word(v1.coface_word(name, fword)) for name in v1.COFACES}
            noncommuting = next(
                (
                    (a, b)
                    for a, b in itertools.combinations(v1.COFACES, 2)
                    if alg4.mul(factors[a], factors[b]) != alg4.mul(factors[b], factors[a])
                ),
                None,
            )
            if noncommuting is not None:
                order_discriminator = {
                    "f_word": fword,
                    "search_universe": "derived_instrument_universe",
                    "literal_coords": literal_coords,
                    "wrong_order_coords": wrong_coords,
                    "noncommuting_factor_pair": noncommuting,
                }
    # The complete instrument universe is deliberately [Q2,Q2], but the
    # syntax/order control need only exhibit one independently replayable
    # noncommuting case.  Search all of Q2 if the derived universe happens to
    # collapse the mutant (notably at p=2).
    if order_discriminator is None or orientation_discriminator is None:
        for value in sorted(q2_elements):
            fword = q2_words[value]
            literal = v1.q4_defect(alg4, fword)
            wrong = v1.q4_defect(alg4, fword, True)
            if orientation_discriminator is None and literal != alg4.inv(literal):
                orientation_discriminator = {
                    "f_word": fword,
                    "search_universe": "all_Q2_syntax_control",
                    "literal_coords": alg4.coords(literal),
                    "inverse_coords": alg4.coords(alg4.inv(literal)),
                }
            if order_discriminator is None and literal != wrong:
                factors = {name: alg4.eval_word(v1.coface_word(name, fword)) for name in v1.COFACES}
                noncommuting = next(
                    (
                        (a, b)
                        for a, b in itertools.combinations(v1.COFACES, 2)
                        if alg4.mul(factors[a], factors[b]) != alg4.mul(factors[b], factors[a])
                    ),
                    None,
                )
                if noncommuting is not None:
                    order_discriminator = {
                        "f_word": fword,
                        "search_universe": "all_Q2_syntax_control",
                        "literal_coords": alg4.coords(literal),
                        "wrong_order_coords": alg4.coords(wrong),
                        "noncommuting_factor_pair": noncommuting,
                    }
            if order_discriminator is not None and orientation_discriminator is not None:
                break
    if first_nonidentity is None or order_discriminator is None:
        raise AssertionError(f"instrument/order discriminator absent p={p}")
    if p == 3 and orientation_discriminator is None:
        raise AssertionError("p=3 must distinguish residual orientation")

    eligible_m = [m for m in range(n_ord) if math.gcd(2 * m + 1, n_ord) == 1]
    theta_images = ((2,), (1,))
    tau_images = ((2,), (-2, -1))
    tau2_images = ((-2, -1), (1,))
    rejection_counts: Counter[str] = Counter()
    gate_rows: list[dict[str, object]] = []
    survivors: list[dict[str, object]] = []
    survivor_histogram: Counter[str] = Counter()
    for m in eligible_m:
        for f in sorted_derived:
            fword = q2_words[f]
            h1 = alg2.mul(f, v1.automorphism_value(alg2, fword, theta_images)) == alg2.one
            ymf_word = (2,) * m + fword
            h2 = (
                alg2.mul(
                    alg2.mul(
                        v1.automorphism_value(alg2, ymf_word, tau2_images),
                        v1.automorphism_value(alg2, ymf_word, tau_images),
                    ),
                    alg2.eval_word(ymf_word),
                )
                == alg2.one
            )
            u = 2 * m + 1
            image_x = alg2.power(x, u)
            image_y = alg2.mul(alg2.mul(alg2.inv(f), alg2.power(y, u)), f)
            onto = len(v1.subgroup_generated(alg2, [image_x, image_y])) == len(q2_elements)
            defect = defect_cache[f]
            defect_identity = defect == alg4.one
            gate_row = {
                "m": m,
                "f_key": digest(alg2.coords(f)),
                "hexagon_1": h1,
                "hexagon_2": h2,
                "charming": True,
                "onto": onto,
                "defect_identity": defect_identity,
            }
            gate_rows.append(gate_row)
            if not h1:
                rejection_counts["hexagon_1"] += 1
            elif not h2:
                rejection_counts["hexagon_2"] += 1
            elif not onto:
                rejection_counts["onto"] += 1
            else:
                coords = alg4.coords(defect)
                survivor_histogram[digest(coords)] += 1
                survivors.append({
                    "m": m,
                    "f_word": fword,
                    "f_key": digest(alg2.coords(f)),
                    "defect_coords": coords,
                    "defect_identity": defect_identity,
                })
    registered_count = len(eligible_m) * len(sorted_derived)
    if len(gate_rows) != registered_count:
        raise AssertionError(f"pair coverage mismatch p={p}")

    identity_key = digest(alg4.coords(alg4.one))
    result = {
        "prime": p,
        "method": "Jennings dimension-subgroup embedding G/D4p into units of F_p[G]/I^4",
        "status": "INDEPENDENT_CHECKER_BASELINE_ONLY",
        "D4_formula": "G^4 gamma_2(G)^2 gamma_4(G)" if p == 2 else "G^9 gamma_2(G)^3 gamma_4(G)",
        "Q2_order": len(q2_elements),
        "Q2_derived_order": len(derived),
        "Q3_order": len(q3_elements),
        "Q3_marked_orders": q3_marked_orders,
        "N_ord": n_ord,
        "Q4_order_theorem_crosscheck_only_not_pc_measurement": p**26,
        "truncated_group_algebra_filtration_dimensions": observed_filtration,
        "brunnian_degree3_witness": concrete_brunnian_witness(alg3, alg4),
        "instrument": {
            "universe": "every element of the commutator subgroup of Q2p",
            "universe_count": len(sorted_derived),
            "evaluated_count": len(instrument_records),
            "identity_count": defect_histogram.get(identity_key, 0),
            "nonidentity_count": len(sorted_derived) - defect_histogram.get(identity_key, 0),
            "records": instrument_records,
            "coverage_sha256": digest([row["f_key"] for row in instrument_records]),
            "defect_histogram": dict(sorted(defect_histogram.items())),
            "first_nonidentity": first_nonidentity,
            "scope": "commutator over-universe; a nonidentity is not automatically charming",
        },
        "actual_charming_onto": {
            "m_residue_range": list(range(n_ord)),
            "eligible_m_residues": eligible_m,
            "registered_pair_count": registered_count,
            "evaluated_pair_count": len(gate_rows),
            "gate_rows": gate_rows,
            "gate_coverage_sha256": digest(gate_rows),
            "exclusive_rejection_counts": dict(sorted(rejection_counts.items())),
            "surviving_count": len(survivors),
            "survivors": survivors,
            "survivor_defect_histogram": dict(sorted(survivor_histogram.items())),
            "identity_defect_count": sum(row["defect_identity"] for row in survivors),
            "nonidentity_defect_count": sum(not row["defect_identity"] for row in survivors),
        },
        "destructive_controls": {
            "literal_order": v1.LITERAL_RESIDUAL,
            "wrong_order": v1.WRONG_ORDER_MUTANT,
            "wrong_order_noncommuting_discriminator": order_discriminator,
            "orientation_discriminator": orientation_discriminator,
            "deletion_omission_discriminator": deletion_omission_mutant(alg3, alg4),
        },
        "runtime_seconds_diagnostic_only": round(time.perf_counter() - started, 6),
    }
    return result


def containment_and_seed(q0: dict[str, object]) -> dict[str, object]:
    q0_model = q0["coarse_models"]["Q0"]
    marked = tuple(tuple(x - 1 for x in row) for row in q0_model["marked_permutations"])
    identity = tuple(range(q0_model["degree"]))
    sympy_group = PermutationGroup([Permutation(list(row)) for row in marked])
    group_order = int(sympy_group.order())
    derived_order = int(sympy_group.derived_subgroup().order())
    abelianization_order = group_order // derived_order
    marked_orders = [int(Permutation(list(row)).order()) for row in marked]
    if (group_order, derived_order, abelianization_order, marked_orders) != (1469664, 367416, 4, [18, 18]):
        raise AssertionError("independent Q0 permutation reconstruction mismatch")

    correction_records = q0["correction_fibre"]["records"]
    if len(correction_records) != 27:
        raise AssertionError("pinned correction fibre is not 27 rows")
    coarse_flags = [eval_perm_word(tuple(row["word"]), marked) == identity for row in correction_records]
    if not all(coarse_flags):
        raise AssertionError("pinned correction word is not Q0 identity")

    containment: dict[str, object] = {}
    for p in (2, 3):
        alg2 = v1.TruncatedGroupAlgebra(p, 2, ())
        images = [alg2.eval_word(tuple(row["word"])) for row in correction_records]
        first = next(i for i, value in enumerate(images) if value != alg2.one)
        if p == 2:
            witness_word = (1,) * 18
            if eval_perm_word(witness_word, marked) != identity or alg2.eval_word(witness_word) == alg2.one:
                raise AssertionError("p=2 x^18 containment witness failed")
            witness_kind = "x^18 exponent witness"
        else:
            witness_word = tuple(correction_records[first]["word"])
            witness_kind = "pinned coarse-kernel word independently replayed in D4_3"
        containment[str(p)] = {
            "contains_M_F2_in_D4p_F2": False,
            "status": "MEASURED_FALSE",
            "witness_kind": witness_kind,
            "witness_word": witness_word,
            "witness_word_sha256": digest(witness_word),
            "witness_is_Q0_identity": eval_perm_word(witness_word, marked) == identity,
            "witness_is_nonidentity_in_Q2p": alg2.eval_word(witness_word) != alg2.one,
            "pinned_kernel_bundle_count": len(images),
            "pinned_kernel_bundle_distinct_Q2p_images": len(set(images)),
            "pinned_kernel_bundle_nonidentity_Q2p_images": sum(value != alg2.one for value in images),
            "pinned_kernel_bundle_image_digest": digest(sorted(alg2.coords(value) for value in images)),
        }

    selected = q0["selected_solution"]
    rows = q0["canonical_roof_powers"]["rows"]
    row = next(item for item in rows if item["row_index"] == 37)
    if selected["roof_row_index"] != 37 or selected["roof_key"] != row["key"]:
        raise AssertionError("zero-based row36 pin mismatch")
    seed = {
        "zero_based_row": 36,
        "artifact_one_based_row_index": 37,
        "roof_key": selected["roof_key"],
        "roof_key_sha256": digest(selected["roof_key"]),
        "marking_m": selected["marking_m"],
        "typed_source_word": selected["typed_source_word"],
        "typed_source_word_sha256": digest(selected["typed_source_word"]),
        "q3_canonical_fibre_size_historical_not_new_refinement_fibre": row["q3_canonical_fibre_size"],
    }
    return {
        "pinned_Q0": {
            "path": Q0_PATH.relative_to(ROOT).as_posix(),
            "bytes": Q0_BYTES,
            "sha256": Q0_SHA256,
            "degree": q0_model["degree"],
            "order": group_order,
            "derived_order": derived_order,
            "abelianization_order": abelianization_order,
            "marked_orders": marked_orders,
            "independent_engine": f"sympy.combinatorics {sympy_version}",
        },
        "p_specific_containment": containment,
        "row36_seed": seed,
    }


def isolation_and_row36_contract(seed: dict[str, object]) -> dict[str, object]:
    mandatory_mutants = [
        "original_exponent2_W2_relabelled_class3",
        "reversed_2_20_order",
        "LHS_RHS_inversion_mismatch",
        "one_deletion_omitted",
        "strand_renumbering_shift",
        "one_coface_swapped",
        "identity_only_canary",
        "single_representative_as_fibre",
        "duplicate_fibre_row",
        "omitted_fibre_row",
        "nonisolated_refinement",
        "zero_based_row35_substitution",
        "zero_based_row37_substitution",
        "charming_without_onto",
        "producer_receipt_or_hash_mutation",
    ]
    return {
        "schema": "d972-pent-interleave-isolation-row36-checker-contract-v2",
        "status": "CONTRACT_FROZEN__NO_PRODUCER_DATUM_PARSED",
        "refinement": {
            "typed_target": "J <= K1 cap D4p(PB3), with K1=K^(36) cap N_S4",
            "required_parent_pins": ["K1 quotient/marked generators", "D4p(PB3) quotient", "joint H=K1 cap D4p quotient"],
            "containment_receipts": ["J_to_K1 marked factor map", "J_to_D4p marked factor map", "J_to_H marked factor map"],
            "B3_normality": "replay sigma1 and sigma2 conjugation on the marked finite quotient",
            "allowed_isolation_routes": {
                "direct": {
                    "universe": "all (m,f) in Z/J_ord x [F2/J_F2,F2/J_F2]",
                    "requirements": [
                        "complete no-duplicate charming+hexagon+onto enumeration",
                        "for every shadow, T images satisfy every defining relator of B3/J",
                        "the induced finite endomorphism is onto and hence an automorphism",
                        "therefore every source kernel equals J",
                    ],
                },
                "diamond": {
                    "base": "H=K1 cap D4p(PB3)",
                    "requirements": [
                        "complete GT(H) enumeration including the identity shadow",
                        "exact sigma1,sigma2 images for every T_(m,f): B3 -> B3/H",
                        "J is the kernel of the diagonal product of every enumerated T_(m,f)",
                        "marked diagonal image order equals the reported [B3:J]",
                        "node/edge/queue coverage proves no GT(H) shadow omitted",
                        "Prop 3.14 is invoked only after this complete intersection replay",
                    ],
                },
            },
            "operation_model_gate": "receipt must provide a self-contained marked permutation, pc-collection, or Jennings-product model; digest-only group claims fail closed",
            "index_rule": "report the measured [PB3:J] after isolation/diamond; never retain the naive intersection bound",
            "hard_fail": [
                "missing operation model",
                "incomplete GT universe",
                "a T map fails quotient descent",
                "diagonal image order not measured",
                "isolation asserted from characteristic/B3-normal alone",
            ],
        },
        "row36_full_fibre": {
            "seed": seed,
            "raw_universe_formula": "(J_ord/K1_ord) * |ker(F2/J_F2 -> F2/K1_F2)|",
            "raw_candidates": "all m lifts and all f-coset lifts of the exact seed before any hexagon/charming/onto filtering",
            "required_per_candidate_fields": [
                "contiguous candidate_id",
                "m residue",
                "canonical F2/J_F2 key",
                "one literal word used for every gate and Dpap",
                "literal hexagon_1",
                "literal hexagon_2",
                "charming",
                "onto",
                "reduction to exact zero-based row36 key",
                "Dpap in Q4p using literal RHS^-1*LHS order",
            ],
            "claim_cover": {
                "token": "CLAIM-COVER-PENT-CANARY-2",
                "bindings": ["parent digest", "refinement digest", "seed digest", "prime", "quotient digest"],
                "counts": ["formula count", "materialized count", "evaluated count", "unique-key count"],
                "coverage": ["contiguous IDs", "no omitted shard", "no duplicate key", "sorted-key SHA256"],
                "summaries": ["all gate truth-table rows", "all rejection reasons", "all-raw defect histogram", "gentle+onto defect histogram"],
            },
            "negative_rule": "PENT_WINDOW_REJECTS_FIXED_SEED only if at least one gentle lift exists and every such lift has nonidentity Dpap",
            "positive_rule": "one gentle lift with identity Dpap gives PENT_SURVIVES_IN_NAMED_WINDOW only",
            "no_gentle_rule": "RUNG_FALL_CANDIDATE requires separate CLAIM-COVER-RUNG-1 and producer/checker agreement",
            "hard_fail": [
                "one archived representative substituted for the fibre",
                "zero-based row35 or row37",
                "early-stop evaluation that omits later gate values",
                "different representatives used for reduction and Dpap",
                "missing CLAIM-COVER field",
            ],
        },
        "mandatory_mutants": mandatory_mutants,
        "routing": {
            "blindness_is_prime_local": True,
            "p2_does_not_imply_p3_or_all_class3_primes": True,
            "canary_receipt_may_not_name_K2": True,
            "K2_requires_parent_isolation_cost_fairness_adjudication": True,
            "ladder": "PROVISIONAL_UNFROZEN",
        },
    }


def build_baseline() -> dict[str, object]:
    q0_bytes = bind_file(Q0_PATH, Q0_BYTES, Q0_SHA256)
    q0 = json.loads(q0_bytes)
    p2 = prime_semantics(2)
    p3 = prime_semantics(3)
    q0_result = containment_and_seed(q0)
    # Runtimes are diagnostic and deliberately excluded from the frozen payload.
    p2.pop("runtime_seconds_diagnostic_only", None)
    p3.pop("runtime_seconds_diagnostic_only", None)
    contract = isolation_and_row36_contract(q0_result["row36_seed"])
    baseline = {
        "schema": "d972-pent-interleave-independent-checker-baseline-v2",
        "date": "2026-08-24",
        "author_role": "independent Luna checker",
        "firewall": {
            "producer_source_opened_or_imported": False,
            "producer_helper_opened_or_imported": False,
            "producer_report_opened": False,
            "producer_receipt_opened": False,
            "producer_manifest_opened": False,
            "stage": "STOPPED_BEFORE_IMMUTABLE_RECEIPT_HANDOFF",
        },
        "checker_lineage": {
            "frozen_v1_path": V1_PATH.relative_to(ROOT).as_posix(),
            "frozen_v1_sha256": V1_SHA256,
            "v1_import_is_checker_owned_not_producer_code": True,
        },
        "literal_residual": v1.LITERAL_RESIDUAL,
        "wrong_order_mutant": v1.WRONG_ORDER_MUTANT,
        "original_w2": {
            "token": v1.ORIGINAL_W2_TOKEN,
            "forbidden_as_class3": True,
        },
        "raw_lie_calibration": [v1.raw_lie_calibration(2), v1.raw_lie_calibration(3)],
        "prime_semantics": {"2": p2, "3": p3},
        "pinned_Q0_and_containment": q0_result,
        "isolation_row36_contract": contract,
        "crosscheck_status": {
            "all_values_are_checker_only": True,
            "producer_agreement_observed": False,
            "may_emit_interleave_ready": False,
            "may_emit_class3_window_blind": False,
            "may_name_K2": False,
        },
        "first_missing_datum": "IMMUTABLE_STAGE0_PRODUCER_RECEIPT_AND_MANIFEST_PATHS_BYTES_SHA256",
        "terminal_token": "V2_BASELINE_FROZEN__STOPPED_AT_RECEIPT_FIREWALL",
    }
    baseline["self_digest_sha256"] = digest({k: value for k, value in baseline.items() if k != "self_digest_sha256"})
    return baseline


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    baseline = build_baseline()
    payload = canonical_bytes(baseline) + b"\n"
    args.baseline_out.parent.mkdir(parents=True, exist_ok=True)
    if args.baseline_out.exists():
        if args.baseline_out.read_bytes() != payload:
            raise RuntimeError(f"FROZEN_BASELINE_MISMATCH:{args.baseline_out}")
    else:
        args.baseline_out.write_bytes(payload)
    print(json.dumps({
        "status": baseline["terminal_token"],
        "baseline": str(args.baseline_out),
        "bytes": args.baseline_out.stat().st_size,
        "sha256": sha256_file(args.baseline_out),
        "runtime_seconds": round(time.perf_counter() - started, 6),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"CHECKER_V2_FAIL_CLOSED:{type(exc).__name__}:{exc}", file=sys.stderr)
        raise
