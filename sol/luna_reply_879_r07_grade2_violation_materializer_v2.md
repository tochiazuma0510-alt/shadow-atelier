# Luna reply 879 — R07 grade-2 violation materializer v2

## Disposition

Task879's four Task869 repairs are implemented in the two named programs.  F1,
F2 and F4 pass the bounded producer/independent-checker acceptance paths.  F3
is bound to the stable Task877/v15 scalar parent and is retained as
audit-required pending the Task878/Task880 audit; it is not self-promoted.
No MEMBER, grade2, A0, COMMON, cofinal-lift, FAKE, Ihara, cross-checked, or
verified claim is made:

```text
R07_GRADE2_VIOLATION_MATERIALIZER_V2_IMPLEMENTED_AUDIT_REQUIRED
GRADE2_MEMBER=NOT_DECIDED
GRADE2_NONMEMBER=NOT_DECIDED
ACTUAL_VIOLATION_MATERIALIZED=false
ACTUAL_PHYSICAL_PIVOT_INSERTED=false
verified=false
```

### F1 — authenticated lower/direct comparison

The public path now consumes the authenticated Task554 precision-one parent and
file-backed P1 truncations.  It reconstructs both dense lower sides with
96,776 coordinates for each of all four character blocks, compares every
coordinate, and retains the direct/reduced source roots and hashes.  All four
projectors are replayed before selecting the requested character; the complete
145,152-column source resolution is retained in the receipt.  A coherent
mutation of a non-selected lower/projector block reaches the semantic check
and is rejected with `lower_zero_v2`.

### F2 — actor-path direction and noncommuting control

The stored raw tuple is preserved as `(t1,...,tk)`, while primal replay applies
`T_tk,...,T_t1` before `B`.  The `(1,2)` control is independently rebuilt and
requires:

```text
correct = 63a8f0c01693088050ba4751f1898da6bd83663e42e4383dfb907a110f4d8bad
wrong   = 42275d9aff5f3c678f6a07a02e13a4da81f8883fe22573bc9686eec6937e26e6
different coordinates = 1501
```

The coherently resealed wrong-order materialization reaches the independent
actor semantic check and is rejected as `material_word_v2`.

### F3 — exact v15 scalar-parent join

The materializer requires the exact stable Task877/v15 envelope and its
byte-level joins to Violation, raw-dual chain, and DualPivot.  It recomputes the
rolling scalar prefix through the named origin and rejects a zeroed/resealed or
reordered prefix.  The v15 fixture's literal
`current_s_provider=NOT_READY:authenticated_current_S_provider` and
`physical_provider=NOT_READY:authenticated_physical_provider` are accepted only
as the exact v15 fixture fields.  They are not used as an authority for F4's
public current-S parent.  Final status remains audit-required.

### F4 — file-backed current-S publication

The physical parent is general and file-backed.  The validator replays the
ordered transcript, enforces strictly increasing unique normalized leads,
rank/generation/head consistency, authenticated old-S byte-prefix equality,
and both raw and scaled lambda equations.  New generation-qualified payloads
are durably written before the single atomic `HEAD` replacement; stopping before
that replacement leaves the preceding accepted HEAD intact.  The semantic
rejection paths cover duplicate lead, forged rank/head, changed old-S prefix,
and interrupted publication.

## Bounded acceptance commands

All fixtures were external `%TEMP%` fixtures; no production CEGAR materializer,
full closure, GHA run, Git, credentials, or v15 source edit was used.

```text
python -m py_compile search/d972_r07_grade2_violation_materializer_v2.py search/check_d972_r07_grade2_violation_materializer_v2.py
exit 0

$env:PYTHONPYCACHEPREFIX = 'C:\Users\81905\AppData\Local\Temp\d972-r07-pycache-final'
python -m py_compile search/d972_r07_grade2_violation_materializer_v2.py search/check_d972_r07_grade2_violation_materializer_v2.py
exit 0

python search/d972_r07_grade2_violation_materializer_v2.py --selftest
exit 0
{"ACTUAL_PHYSICAL_PIVOT_INSERTED":false,"ACTUAL_VIOLATION_MATERIALIZED":false,"GRADE2_MEMBER/NONMEMBER":"NOT_DECIDED","all_projectors":true,"atomic_HEAD_rollback":true,"cases":["seed","actor"],"current_s_transcript":true,"dense_defect_matrix":false,"full_closure":false,"lower_coordinates":774208,"materialized_rows":2,"noncommuting_control":true,"physical_pivots":2,"schema":"d972.r07.grade2.violation-materializer.v2.selftest","status":"PASS","two_edge_word":true,"verified":false}

python search/check_d972_r07_grade2_violation_materializer_v2.py --selftest
exit 0
{"ACTUAL_PHYSICAL_PIVOT_INSERTED":false,"ACTUAL_VIOLATION_MATERIALIZED":false,"GRADE2_MEMBER/NONMEMBER":"NOT_DECIDED","all_projectors":true,"atomic_state_replay":true,"cases":[{"control_checked":true,"independent_fixture":true,"kind":"seed","materialization_checked":true},{"control_checked":true,"independent_fixture":true,"kind":"actor","materialization_checked":true}],"dense_defect_matrix":false,"full_closure":false,"global_relation_replay":true,"lower_zero_coordinates":387104,"noncommuting_control":true,"schema":"d972.r07.grade2.violation-materializer.v2.checker-selftest","status":"PASS","two_edge_word":true,"verified":false}

python search/check_d972_r07_grade2_violation_materializer_v2.py --check-violation-step C:\Users\81905\AppData\Local\Temp\d972-r07-materializer-v2-mcenypdz\violation-launch.json
exit 0
{"generation_after":8,"generation_before":7,"origin_id":44,"origin_kind":"actor","physical_pivot_sha256":"531abcc9fcca491313016f4ba6ca8674620b56c13633b6c8fe7d76b1b2574291","rank_after":3,"rank_before":2,"raw_materialization_sha256":"11b3bb3b344f81d044f37c5d99213d8e31b1f2ac5099f5780ccc7ae4d5ce6248","schema":"d972.r07.grade2.violation-materializer.v2.checker-result","status":"PASS","verified":false}

python search/check_d972_r07_grade2_violation_materializer_v2.py --check-violation-step C:\Users\81905\AppData\Local\Temp\d972-r07-materializer-v2-euh0kih1\violation-launch.json
exit 1  # forged physical rank mutation; materializer_result_v2:canonical
```

The producer selftest took approximately 85.7 seconds and the independent
checker selftest approximately 70.0 seconds on this host; the valid actor
fixture check took approximately 25.8 seconds.  RSS was not instrumented.

## File receipts

```text
search/d972_r07_grade2_violation_materializer_v2.py
search/check_d972_r07_grade2_violation_materializer_v2.py
```

The parent session should record the final byte/SHA-256 receipts after this
reply is written.  The two files contain no producer import in the checker.
