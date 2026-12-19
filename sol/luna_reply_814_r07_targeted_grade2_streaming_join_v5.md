# Luna Reply 814 — targeted grade-two streaming join v5

## 1. Disposition and scope

The finite v5 repair is implemented in exactly the two commissioned
executables. This reply is the third commissioned output. No production
8,059-row run, GHA launch, workflow change, git operation, physical-column
generator, or broader framework was used.

Commission seal:
`7c9de4d4aa5dc0facf94cec9c4b2b71d81c1b8cc590e84aa574cace18c1cb7d5`.

## 2. Audited repairs

1. **_parent_segment(index)** now returns
   **(segment, base, index-base)**. Therefore all three
   **Presentation1._segment** consumers receive the actual segment-local row,
   not the segment length. The producer fixture calls the real **_segment**
   and **_blob_row** for the first and last node of every one of the eight
   segments. Eight corresponding **local == rows** mutations are rejected by
   the ordinary local-row shape gate. The fixture uses tiny one-byte rows in
   a temporary directory and no production blob.
2. A serialized actor tuple remains in registered left-to-right order.
   Producer **actor_word_apply** and checker **actor_word** now iterate that
   tuple in reverse for ordinary column-vector application, so **(t1,t2)**
   computes **T[t1](T[t2](v))**, exactly v518 (3.1)--(3.2). Both sides use
   the same concrete noncommuting 4-coordinate maps and assert the registered
   result **[0,1,0,0]**; they also show the wrong composition is different.
   The adjoint right-extension code was not changed.
3. Public **ForwardAncestryOwner.connection_step(..., raw=...)** rejects a
   supplied raw descriptor. With a live presentation it stops exactly at
   **connection_live_raw_forbidden**. Synthetic injection exists only through
   the explicitly private **_fixture_connection_step**, which itself requires
   **presentation is None**; a direct raw injection on the fixture owner is
   also rejected.
4. Checker **validate_source_basis** independently compares **origin**, the
   exact ordered global **reductions**, and **scale** with metadata parsed
   from the P1 instruction stream. Its comparisons do not use the producer
   **dag_root**.
5. Every checker orbit source validation now invokes
   **task554_origin_descriptor**. It independently compares the Task554
   origin id, nested origin character, source kind/data, exact ordered
   expression with coefficients, raw origin record/digest, and exact ordered
   **referenced_p1** node/coefficient roster. Only after those equalities does
   it validate every referenced P1 basis receipt. The outside orbit projector
   character remains independent of the Task554 lower character, as required
   by v518; its index/label pair is checked for its own exact consistency.
6. **CheckerConnection.companions** is a dictionary keyed by actual pivot
   lead. A bounded fixture inserts its first pivot at lead 2 and successfully
   uses the lead-2 companion in a dependent reduction.
7. Both row-swap fixtures now construct two complete instruction records and
   first pass the ordinary producer/checker instruction validators. Honest
   order passes. Swapping only the packed rows while keeping the records
   fixed fails at **lift2_cache_row_receipt** in the producer and
   **lift2_row_binding** in the checker. Both selftests also reject an actor
   mutation and a separately mutated path.
8. **lift2** reuses **base["packed"]**; it no longer repacks
   **base["row"]**. Task554 **body_raw** is used for canonical authentication
   and is no longer retained in the producer state. No replacement cache was
   introduced.

## 3. First boundary and exact work bounds

After the local-index repair, the honest minimal producer call graph is:

```text
run_core
  -> connection_descriptor(0)
  -> Presentation1.lift2(0)
  -> _precision_one(0), with segment=0 and local=0
  -> physical_lift
  -> NOT_READY:implementation.physical_lift.occurrence_aggregation
```

Thus the first source/physical terminal is the intended occurrence boundary,
not a row shape/address failure. Before that boundary the minimal path reads
one P1 instruction line, one 36,288-byte P1 row, and the two Task554 rows
needed for old node 0. This statement follows from the repaired call graph
and the bounded live-style addressing fixture; the production parent was not
run locally.

Production MEMBER and NONMEMBER remain unconditionally stopped in both
executables at:

```text
NOT_READY:implementation.physical_column_generator
```

For a complete chronological producer pass, with **N=8,059**:

- exactly **N** P1 instruction data-line reads and **N** 36,288-byte
  cache-row reads, followed by one instruction EOF probe and one cache EOF
  probe;
- exactly **2*2,014 + 6,045 = 10,073** Task554 fixed-offset row reads;
- no P1 prefix reopen, cache prefix rescan, decoded Task554 family, or
  transitive ancestry expansion;
- one current packed degree-two row and one current decoded/packed
  precision-one row, plus **N** compact DAG nodes and **N** compact basis
  descriptors; retained metadata is **O(N+E+A)** for reduction edges **E**
  and actor-origin edges **A**.

The independent checker performs exactly **N** instruction parses and **N**
sequential P1 cache-row reads in its authentication pass, plus the two EOF
probes. For **K** requested connection lifts it then performs exactly **K**
direct cache seeks/reads, hence **N+K** total P1 cache rows. If requested
nodes contain **D_old** old and **D_new** new Task554 nodes, memoized
reconstruction uses exactly **2*D_old + D_new** fixed-offset Task554 row
reads, bounded by 10,073, and retains only **D_old+D_new** compact receipts.
Exact metadata/origin checking is linear in each direct referenced roster and
does not scan a prefix. On the presently hard-stopped checker terminal,
post-authentication **K=0**, **D_old=D_new=0**, and
**dag_nodes_emitted=0**.

## 4. Bounded commands

The commissioned three-command suite was run in three bounded repair
iterations; all nine invocations exited 0. The final post-edit iteration was:

```text
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v5.py search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v5.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py --selftest
```

The compile command had empty output. Both final selftests printed
**selftest=PASS** and **verified=false**. The two pyc files explicitly
created by py_compile were removed afterward so that the final workspace
output remains the commissioned three files; they were disposable compiler
artifacts and are reproducible by the command above.

## 5. Complete bounded fixture/mutation ledger

Producer results:

```text
coefficient_2=PASS
packed_roundtrip=PASS
segment_endpoint_addressing=PASS
raw_normalized_ancestry=PASS
strict_rank_increase=PASS
nonmonotone_leads=PASS
maps_transpose=PASS
actor_word_registered_side=PASS
live_raw_injection_rejected=PASS
fixture_raw_private_path=PASS
owner_connection_nonzero_zero=PASS
forward_dag=PASS
actor_path_mutations_rejected=PASS
lift2_distinct_grades=PASS
lift2_cache_binding=PASS
lift2_cache_row_swap=PASS
lift2_full_instruction_rows=PASS
lift2_wrong_width=PASS
lift2_offset_mutation=PASS
lift2_precision1_mutation=PASS
lift2_grade_substitution=PASS
defect_lower_gate=PASS
separator_cegar=PASS
member_replay=PASS
orbit_eof=PASS
incomplete_nonmember_rejected=PASS
```

The aggregate producer entries include 16 accepted segment endpoint
addresses, eight rejected one-past-segment locals, a changed cache byte, an
invalid actor, an independently changed path edge, dependent nonzero and zero
connections, a bad member replay, an illegal CEGAR transition, and a missing
orbit pairing EOF.

Independent checker results:

```text
coefficient_2=PASS
nonmonotone_leads=PASS
forward_dag=PASS
actor_word_registered_side=PASS
actor_path_mutations_rejected=PASS
monomial_split=PASS
transpose_mutation=PASS
dependent_nonzero_zero=PASS
lead_keyed_companions=PASS
lift2_distinct_grades=PASS
lift2_cache_binding=PASS
lift2_cache_row_swap=PASS
lift2_full_instruction_rows=PASS
lift2_offset_mutation=PASS
lift2_precision1_mutation=PASS
lift2_wrong_width=PASS
lift2_grade_substitution=PASS
basis_metadata_mutations_rejected=PASS
task554_origin_roster_replayed=PASS
all_eof_classes=PASS
incomplete_nonmember_rejected=PASS
```

The checker aggregate entries separately reject P1 basis **origin**,
**reductions**, and **scale** mutations; nested Task554 origin-id and
origin-character mutations; an outside orbit character-label mismatch; a
source-expression coefficient mutation; an ordered referenced-roster
coefficient mutation; and a mutated referenced basis receipt. They also
reject both orientations of the two-row cache swap at **lift2_row_binding**,
cache-byte/offset/precision-one/width/grade substitutions, actor and path
mutations, incomplete connection/orbit EOF, omission of each mandatory tiny
NONMEMBER family (connection, orbits, dual, pairings, separator), and a
changed pairing.

## 6. Exact executable receipts

| file | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| search/d972_r07_targeted_grade2_owner_generated_join_v5.py | 121268 | 2566 | 0 | no | 2a4699de36570358e69ef851af4c9e4070c61fd9e9d51a9f537897af45960f97 |
| search/check_d972_r07_targeted_grade2_owner_generated_join_v5.py | 81530 | 1693 | 0 | no | c05bbb7c89e3c33e124bab85a00d2c988c7451c1dead9c5cedc0dc770343df4c |

## 7. Claim boundary

No actual rho2, grade-two MEMBER/NONMEMBER, A0, COMMON, compatible lift,
fake, or Ihara result is claimed. The bounded selftests do not establish
cross-checking, and no Lean certificate was produced.

```text
cross_checked=false
verified=false
```

READY_FOR_HOSTILE_REAUDIT
