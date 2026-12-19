"""d972_atype_gtpair_sweep_v2_O1O5.py

A-type instrument, mathematician contract O-1..O-5 (2026-08-22), replacing
the prior ad-hoc "Q=<x,y> BFS" scope (v1) per commander instruction.
Engine = scratchpad/audit_P0_naive_judge_v4.py (composition-order-fixed
Ad(sigma_k) table). production untouched.

O-1: candidate f-list is NOT guessed -- it is q3["correction_fibre"]["records"][*]["word"],
the ALREADY-FROZEN, ALREADY-ENUMERATED "order-27 correction kernel" (27
words in the SAME 2-letter {x=1,y=2} abstract alphabet FIXED_WORD uses --
confirmed by direct inspection: every letter in every record's word is in
{1,-1,2,-2}). sha256 of the canonical word-list recorded in the cert.

O-4 (checked, reported honestly, NOT glossed over): B's own h1(0)
(FIXED_WORD) was tested for literal membership in this 27-word list --
it is NOT a member (confirmed: FIXED_WORD not in words). This is an
O-4 MISMATCH, reported as a finding, not silently absorbed.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402

import importlib.util
spec = importlib.util.spec_from_file_location("p0v4", str(ROOT / "scratchpad" / "audit_P0_naive_judge_v4.py"))
p0v4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p0v4)  # noqa: E402

SCHEMA = "d972-atype-gtpair-sweep/v2-O1O5"
FIXED_WORD = p0v4.FIXED_WORD


def main():
    q3 = p0v4.load_q3()
    artin_words = q3["formulas"]["presentations"]["PB4"]["artin_words"]
    coface_slot = q3["formulas"]["cofaces_3_4"][0]
    table = p0v4.derive_aij_conjugation_table(artin_words)
    e4 = core.E4(q3)
    p0v4.run_self_tests(q3, artin_words, coface_slot, table, e4)

    # ---- O-1: enumerate f-candidates from correction_fibre.records (frozen, NOT guessed) ----
    records = q3["correction_fibre"]["records"]
    core.require(len(records) == 27, f"expected 27 correction_fibre records, got {len(records)}")
    f_words_abstract = [r["word"] for r in records]
    for w in f_words_abstract:
        core.require(all(letter in (1, -1, 2, -2) for letter in w),
                    "correction_fibre word uses letters outside {1,-1,2,-2} -- O-1 alphabet assumption violated")
    blob = json.dumps(f_words_abstract, sort_keys=True, separators=(",", ":")).encode("utf-8")
    f_list_sha256 = hashlib.sha256(blob).hexdigest()
    print("=" * 70)
    print("O-1: f-candidate list = q3.correction_fibre.records[*].word (27 words, frozen)")
    print("=" * 70)
    print(f"  n_records={len(records)}  word lengths={[len(w) for w in f_words_abstract]}")
    print(f"  sha256(canonical word-list)={f_list_sha256}")

    # ---- O-4: sha/membership check against B's own h1(0) generating word (FIXED_WORD) ----
    print()
    print("=" * 70)
    print("O-4: is B's h1(0)-generating word (FIXED_WORD) a member of THIS SAME list?")
    print("=" * 70)
    fixed_word_is_member = FIXED_WORD in f_words_abstract
    print(f"  FIXED_WORD in correction_fibre words? {fixed_word_is_member}")
    if not fixed_word_is_member:
        print("  ==> O-4 MISMATCH: B's own h1(0) is NOT built from a word in this list. "
              "Reported as a finding (per CV-9 discipline), NOT silently absorbed. "
              "The sha-match the ruling wanted (same list -> same predicate) does NOT hold "
              "at this literal level; f=FIXED_WORD and f in correction_fibre are DIFFERENT "
              "objects unless a further (unverified here) equivalence connects them.")

    # ---- push each f through coface (abstract 2-letter -> PB4 word) ----
    f_words_pb4 = [p0v4.push_through_coface_letters(w, coface_slot) for w in f_words_abstract]

    delta_images = p0v4.aij_automorphism_images([2, 3], table)
    delta2_images = p0v4.aij_automorphism_images([2, 3, 2, 3], table)
    halftwist_images = p0v4.aij_automorphism_images([2, 3, 2], table)

    def theta_of(word):
        return p0v4.apply_automorphism(word, halftwist_images)

    def tau_of(word):
        return p0v4.apply_automorphism(word, delta_images)

    def tau2_of(word):
        return p0v4.apply_automorphism(word, delta2_images)

    N_ORD = 9  # PROVISIONAL (measured this session; P3-level re-measurement pending)
    Y = coface_slot[2]

    # ---- O-3: entrance gate, (H-a): f.Ad(Delta)(f) == 1, tau-free necessary condition ----
    print()
    print("=" * 70)
    print("O-3: entrance gate -- (H-a) f.Ad(Delta)(f)==1 per f (tau-free necessary condition)")
    print("=" * 70)
    ha_pass = []
    ha_fail = []
    for idx, fw in enumerate(f_words_pb4):
        word_ha = core.reduce_word(fw + theta_of(fw))
        ok = e4.eval(word_ha) == e4.identity
        (ha_pass if ok else ha_fail).append(idx)
    print(f"  (H-a) PASS: {len(ha_pass)}/27 indices={ha_pass}")
    print(f"  (H-a) FAIL (quarantined): {len(ha_fail)}/27 indices={ha_fail}")

    # ---- O-2: positive control -- f0 (identity correction, records[0].word==[]) at m=0 ----
    print()
    print("=" * 70)
    print("O-2: positive control -- f0 (identity correction) at m=0 must be GT-pair")
    print("=" * 70)
    core.require(f_words_abstract[0] == [], "records[0] expected to be the identity correction (word=[])")
    idx0 = 0
    fw0 = f_words_pb4[idx0]
    g0 = core.reduce_word(Y * 0 + fw0)
    word34_0 = core.reduce_word(tau2_of(g0) + tau_of(g0) + g0)
    ok34_0 = e4.eval(word34_0) == e4.identity
    word33_0 = core.reduce_word(fw0 + theta_of(fw0))
    ok33_0 = e4.eval(word33_0) == e4.identity
    print(f"  f0 (idx=0): (H-a)={0 in ha_pass}  (3.3)={ok33_0}  (3.4)={ok34_0}  "
          f"GT-pair(m=0)={ok33_0 and ok34_0}")
    core.require(ok33_0 and ok34_0, "O-2 POSITIVE CONTROL FAILED -- f0/m=0 must be GT-pair")
    print("  O-2 POSITIVE CONTROL: PASS")

    # ---- O-5: for gated f's, sweep m=0..N_ord-1, report GT-pair m-set ----
    print()
    print("=" * 70)
    print(f"O-5: sweep f (gate-passed only) x m=0..{N_ORD-1} -- (3.3)&(3.4), report GT-pair m-set per f")
    print("=" * 70)
    per_f_gt_pair_m_sets = {}
    for idx in ha_pass:
        fw = f_words_pb4[idx]
        gt_ms = []
        for m in range(N_ORD):
            g = core.reduce_word(Y * m + fw)
            word34 = core.reduce_word(tau2_of(g) + tau_of(g) + g)
            ok34 = e4.eval(word34) == e4.identity
            word33 = core.reduce_word(fw + theta_of(fw))  # m-independent, computed once but shown per m for shape
            ok33 = e4.eval(word33) == e4.identity
            if ok33 and ok34:
                gt_ms.append(m)
        per_f_gt_pair_m_sets[idx] = gt_ms
        print(f"  f[{idx}] (len={len(f_words_abstract[idx])}): GT-pair m-set = {gt_ms}")

    all_gt_pairs_flat = [(idx, m) for idx, ms in per_f_gt_pair_m_sets.items() for m in ms]
    print(f"\n  TOTAL (f,m) GT-pairs across all gate-passed f: {len(all_gt_pairs_flat)}  raw={all_gt_pairs_flat}")

    # ---- BK: corrected-row prediction test ----
    print()
    print("=" * 70)
    print("BK: corrected row (Ad-form + RHS=c^(m-s)) vs uncorrected -- prediction test")
    print("=" * 70)
    print("prediction (pre-registered): diff = (m-s).nabla(c) mod (V+im D2bar); "
          "periodic in m mod 3; nonzero iff m !== s (mod 3).  s=1 (measured).")
    s = 1
    c_word = [4, 5, 6]
    # use f0 (identity correction) as the representative row for this test
    fw_bk = f_words_pb4[0]
    sys.path.insert(0, str(ROOT / "search"))
    import koubou158_L3_core_completebfs_v1 as cbfs  # noqa: E402

    def membership_at_j(nabla_pi, j):
        ech_combined, idx_map, sp, info = cbfs.build_V_and_D2bar_from_q3_complete(e4, q3, j)
        target_proj = core.project_vec_to_Ij(nabla_pi, j)
        target_indexed = {idx_map[k]: co for k, co in target_proj.items() if k in idx_map}
        tv = sp.vec(target_indexed)
        ech_clone = ech_combined.clone()
        _, pivot = ech_clone.reduce(tv)
        return pivot >= 0, info["depth_requirement_satisfied"]  # (non_member, depth_ok)

    nabla_c_pi = core.project_to_pi(core.fox_gradient(e4, c_word))
    J_TEST = 4
    for m in range(0, 9):
        exponent = m - s
        c_pow = (c_word * exponent) if exponent >= 0 else (core.inv_word(c_word) * (-exponent))
        row_uncorrected = core.reduce_word(Y * m + fw_bk)
        row_corrected = core.reduce_word(row_uncorrected + c_pow)
        nb_unc = core.project_to_pi(core.fox_gradient(e4, row_uncorrected))
        nb_cor = core.project_to_pi(core.fox_gradient(e4, row_corrected))
        nm_unc, ok_unc = membership_at_j(nb_unc, J_TEST)
        nm_cor, ok_cor = membership_at_j(nb_cor, J_TEST)
        predicted_nonzero = (m % 3) != (s % 3)
        print(f"  m={m} (m-s={exponent}, m mod3={m%3}, s mod3={s%3}): "
              f"uncorrected non_member={nm_unc}  corrected non_member={nm_cor}  "
              f"differ={nm_unc != nm_cor}  predicted_diff_nonzero={predicted_nonzero}  "
              f"prediction_match={(nm_unc != nm_cor) == predicted_nonzero}")

    # ---- cert ----
    cert = {
        "schema": SCHEMA,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander contract O-1..O-5 + BK, 2026-08-22, superseding v1's ad-hoc Q=<x,y> scope",
        "engine": "scratchpad/audit_P0_naive_judge_v4.py (composition-order-fixed, self-tests PASSED)",
        "O1_f_list": {
            "source": "q3.correction_fibre.records[*].word (order-27 correction kernel, frozen, "
                      "NOT re-derived/guessed)",
            "n_words": len(f_words_abstract),
            "word_lengths": [len(w) for w in f_words_abstract],
            "sha256_canonical_word_list": f_list_sha256,
        },
        "O4_sha_match": {
            "checked": "is FIXED_WORD (B's own h1(0)-generating word) a literal member of the "
                      "O-1 27-word list?",
            "fixed_word_is_member": fixed_word_is_member,
            "verdict": "MISMATCH -- B's h1(0) is NOT built from a word in this list" if not
                       fixed_word_is_member else "MATCH",
        },
        "O2_positive_control": {"f_index": 0, "m": 0, "check_33": ok33_0, "check_34": ok34_0,
                               "gt_pair": ok33_0 and ok34_0, "pass": ok33_0 and ok34_0},
        "O3_entrance_gate": {"pass_indices": ha_pass, "fail_indices_quarantined": ha_fail,
                            "n_pass": len(ha_pass), "n_fail": len(ha_fail)},
        "O5_sweep": {
            "N_ord_used": N_ORD,
            "N_ord_provisional_note": "measured this session via direct nabla_b_pi periodicity scan; "
                                     "P3-level re-measurement still pending per prior ruling",
            "per_f_gt_pair_m_set": {str(idx): ms for idx, ms in per_f_gt_pair_m_sets.items()},
            "total_gt_pairs": len(all_gt_pairs_flat),
        },
        "grade": "candidate, single-system measurement (this file's own from-scratch artin/meridian "
                "engine, composition-order-fixed); O-1 list is the FROZEN correction_fibre "
                "enumeration (not guessed); O-4 shows a literal MISMATCH between B's own h1(0) "
                "and this list -- flagged, not resolved here.",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"d972_atype_gtpair_sweep_v2_O1O5_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".json.tmp")
    tmp.write_text(text, encoding="utf-8")
    readback = tmp.read_text(encoding="utf-8")
    core.require(readback == text, "checked-write readback mismatch")
    tmp.replace(out_path)
    print(f"\nOUTPUT={out_path.as_posix()}")


if __name__ == "__main__":
    main()
