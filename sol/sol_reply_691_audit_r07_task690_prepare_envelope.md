# Sol(max) Task691 — cumulative F668-1 through F668-7 producer-envelope audit

## Verdict and scope

`verified=false`

The initially frozen Task690 producer passes the bounded F668-1 through
F668-7 audit.  This verdict is bound only to
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` at 29,564 bytes, 350 LF
lines, SHA-256
`f0c5b08ede6e60c6bca83ef59c3ba33b49f34857d1c3967822087bc1597da543`.

Task692 began changing the shared path after that input had been frozen and
inspected.  Its old-row scan is outside this verdict and is neither accepted
nor rejected here; it has its own audit.  This is not an input mismatch for
the Task690 snapshot above.

The accepted slice parents used here are Task675
`76e4ea7d3496ef7b3aa151ab07c7338f8ca15e01940e84d16cc90b552141fcbe`,
Task677
`b7a6372aa55d90c4251f8490bf696c64fbe7badecad8672f93f6f9db1e0cbdce`,
Task679
`dd6b86327a9c6cfd35bf25ddc66cc59c8137956ab10fe376eba0b48f540d6e13`,
Task687
`2f189d70dd1d32cf6fb59179ae113d6a68029c2d66e32056faaf8ee24597ac77`,
and Task689
`867b82640133593a86f410c9a57d963519ef804024b7474921f4854ae52a5148`.

## Live envelope and record coverage

The helper `validate_prepare_envelope` (frozen lines 254–262) is the single
validator used by production ingest and by `envelope_fixture`.  Production
uses the fixed prepare-body digest, while the digest override is confined to
constructing self-contained tiny fixtures.  The helper enforces canonical
HEAD bytes, exact whole HEAD content, body SHA-256, canonical body bytes, and
the exact body schema/phase/fixture predicates.

All ten advertised mutations enter that same helper and reach live rejection
gates: noncanonical HEAD; wrong parent, stem, HEAD schema, and HEAD body
digest; altered body bytes under the original digest; noncanonical body under
a recomputed digest; and wrong body schema, phase, and fixture flag.  None is
a fixture-only `fail()` substitute.

The five new record mutations in `expression_fixture` (frozen lines 227–252)
likewise enter the same `validate_old_records` used by production: wrong outer
rank, wrong record rank, wrong attempts, false FIFO exhaustion, and wrong
actor order.  They raise the expression/DAG/record total from 20 to 25 while
preserving the previously accepted forward-edge, self-edge, duplicate-lead,
typing, and expression mutations.

The cumulative live matrix is therefore exactly:

```text
input_binding=6
typed_blob=11
roster_origin_packet=11
expression_dag_record=25
file_safety=7
head_body_envelope=10
```

The accepted F668-1 input pins and dimensions, F668-2 typed streaming receipt
checks, F668-3 roster/origin/packet binding, F668-4 expression/DAG gates, and
F668-5 file-safety gates remain on the production path.  No prior slice
regressed.

## Exact accounting and resource reporting

The reported outer counts have distinct, correct meanings.  With ranks
`[505,503,503,503]`, attempts are `44+4r`, hence
`[2064,2056,2056,2056]`; actor-transition rows and DAG nodes are both
`sum(r)=2014`; actor-expression lists are `4*sum(r)=8056`; seed-expression
lists are `4*44=176`; and origins are `8232`.  The live expression traversal
separately accumulates coefficient-pair totals seed `547`, actor `1,538,745`,
and DAG `299,414`, so the list counters are not mislabeled as pair counters.

The typed receipt arithmetic independently gives authenticated bytes

```text
6,048 + 3,049,196 + 36,542,016 + 149,361,408 = 188,958,668.
```

Production records the 15,398,340 serialized body bytes, validates their
canonical form and hash, obtains the parsed object, and executes `del br,hr`
at frozen line 324.  Blob authentication does not start until frozen line
331.  Thus the serialized body byte strings are dropped before streaming;
the returned memory description correctly says that the parsed JSON remains
and makes no OS-cache-release claim.  The authentication read ceiling is
exactly 1,048,576 bytes.

`time.perf_counter()` starts before root inspection and is sampled after all
Task690 ingest/authentication/accounting work.  On this Windows platform,
`peak_rss_bytes` uses `GetProcessMemoryInfo` and returns
`PeakWorkingSetSize`; the Unix branch uses `getrusage` with the Darwin/Linux
unit distinction, and failure falls back to `null`.  Accordingly Task690's
4.125639300007606-second elapsed value and 295,723,008-byte process peak-RSS
value are honestly typed run receipts, not unmeasured estimates.

The exact-source Task690 reply records serial `py_compile`, full selftest, and
one real replay as passing.  My bounded serial syntax/selftest regression run,
performed after the out-of-scope Task692 addition had begun, also exited zero
and retained every Task691 matrix count above.  No 200 MB replay was repeated.

Actual packed-row lead scanning, an independent checker, four new block
artifacts, and any resulting structural conclusion are deliberately outside
this audit.  No code, production/GHA, git, proof, optional hardening, or v220
state was changed.  The first-rung numerator remains `1/6`.

PASS_PREPARE_PRODUCER_ENVELOPE
