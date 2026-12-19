# Luna Task 829 — targeted grade-two v7: exact accepted-rho2-v9 adapter

Role: Luna.  This is a finite implementation handoff only.  Read all numbered
sections first to last.  Reply to
`sol/luna_reply_829_r07_targeted_grade2_rho2_v9_adapter_v7.md`.

## 1. Purpose and fixed scope

The accepted endpoint artifact from run/attempt `33839962829/1` is one
checker-accepted, independently replayed precision-two endpoint candidate.
It is not A0 or a grade-two MEMBER/NONMEMBER result.  V6 deliberately does not
ingest its v9 dialect/layout.  Implement only that exact adapter while
preserving every hard physical-column and occurrence-aggregation NOT_READY
gate.

Read completely:

- `sol/sol_reply_824_audit_a0_v17_rho2_result_scope.md`
- `sol/luna_reply_822_r07_targeted_grade2_streaming_join_v6.md`
- `sol/sol_reply_828_audit_r07_targeted_grade2_streaming_v6.md`, if present
- the v6 producer and independent checker
- the endpoint v9 producer/checker and workflow named by Task824

Do not implement physical columns, run production/GHA, or alter mathematics.

## 2. Versioned outputs

Create versioned successors, leaving v6 unchanged:

- `search/d972_r07_targeted_grade2_owner_generated_join_v7.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py`
- one small versioned offline flat-staging adapter under `search/` if needed
- `sol/luna_reply_829_r07_targeted_grade2_rho2_v9_adapter_v7.md`

Do not add a workflow in this task: the canonical P1 parent is not yet a
terminal.  The staging executable must be ready for a later root-owned
workflow, but must not contact GitHub or use credentials.

## 3. Exact external acquisition identity

The stager and both v7 validators must bind an immutable acquisition receipt
containing exactly the accepted object, not the unchecked sibling:

~~~text
repository=tochiazuma0510-alt/shadow-atelier
run_id=33839962829
run_attempt=1
head_sha=17a8439c766d92719d7ae7d35846ea444da598fa
workflow_path=.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v17.yml
workflow_id=349904905
event=push
conclusion=success
artifact_id=9925190479
artifact_name=task640-fresh-rho2-v17-33839962829-1
artifact_archive_bytes=6049643
artifact_digest=sha256:01722bfda081e577195aa6ca9c0bba3425a50dcfd829eca6ac23e33cb5d79ca4
~~~

The receipt is commissioning/external API evidence; do not pretend those
fields can be recovered from payload bytes.  The later workflow will supply
canonical GitHub API JSON or an exact canonical acquisition envelope.  The
offline stager must validate the complete expected fields and bind the
resulting canonical acquisition receipt by filename, byte count and SHA-256
in the targeted launch parent.

## 4. Exact v9 payload dialect and flat layout

Add this complete tuple to RHO2_VARIANTS independently in producer and
checker:

~~~text
payload schema  = d972.r07.a0.fresh-precision2-endpoint-signature.v9
payload marker  = R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CANDIDATE
checker schema  = d972.r07.a0.fresh-precision2-endpoint-signature.v9.checker
checker marker  = R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS
~~~

Never relabel it as v5/v6.  The accepted artifact input layout is:

~~~text
INPUT/task640-payload/manifest.json
INPUT/task640-payload/<the exact seven manifest-listed payload files>
INPUT/task640-verdict.json
~~~

The adapter must require an exact safe roster, regular non-link files, the
Task824 manifest/verdict receipts, all seven manifest-listed sizes/digests,
and the complete v9 tuple.  It creates one fresh flat output root containing
unchanged bytes:

~~~text
manifest.json
<the same seven payload files>
task640-verdict.json
acquisition.json
~~~

No basename weakening, traversal, overwrite, schema rewrite, or trust in a
download-directory name.  Use bounded streaming copy/hash and atomic
promotion; do not materialize the 28 MB and 46 MB JSON payloads in memory.

## 5. Parent/launch binding in both validators

Extend the exact `rho2_parent` launch shape to include a receipt for
`acquisition.json`.  Independently require:

- the exact acquisition fields in Section 3;
- the exact accepted v9 manifest receipt: 26,047 bytes, SHA-256
  `55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488`;
- the exact verdict receipt: 418 bytes, SHA-256
  `cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848`;
- the verdict-to-manifest and verdict-to-rho2 bindings already described by
  Task824;
- the existing exact seven-file roster, dimensions, false flags, packing,
  roots, occurrence, compression and rho2 checks.

Task827's checkpoint successor uses the final-candidate schema
`d972.r07.canonical-p1-dag-degree2-lift.v8`.  Add that exact terminal
schema/status to both `P1_VARIANTS`.  The resumable-prefix checkpoint
schema/status is operational only and must remain rejected as a P1 parent.

The producer and checker may use separate code but must accept the same exact
launch contract.  Do not loosen legacy dialect validation.

## 6. Bounded hostile fixtures

Preserve all v6 fixtures.  Add small, honest fixtures for:

1. the exact v9 tuple and flat parent accepted;
2. v9 payload paired with each legacy checker dialect rejected;
3. legacy payload paired with v9 checker rejected;
4. accepted versus unchecked artifact identity rejected;
5. wrong run, attempt, head, workflow, artifact id/name/size/digest rejected;
6. nested/unflattened, extra file, missing file, link, overwrite, traversal,
   one-byte manifest/verdict/payload mutation rejected;
7. acquisition receipt absent/unbound/mutated rejected.

Large production payloads are not required locally.  Use tiny fixtures while
retaining exact production constants and reached validation functions.
Do not add an expensive SELFTEST or a repeated whole-file pass beyond the
bounded authentication needed once by the stager/consumer.

## 7. Claim and performance boundary

The honest production path must still stop no later than
`NOT_READY:implementation.physical_lift.occurrence_aggregation` and
`NOT_READY:implementation.physical_column_generator`.  MEMBER, NONMEMBER,
COMMON, compatible lift, fake and Ihara remain unreachable.

Audit your own diff for newly introduced repeated full traversal, dense
retention, prefix rescan, or unnecessary copies.  Report inherited versus new
passes separately.  No multiprocessing and no local heavy computation.

## 8. Reply

Report file SHA/bytes/LF/control receipts, exact CLI, staged roster,
acquisition schema, mutation matrix, bounded commands/timings, production
NOT_READY trace, and remaining gate.  End literally:

~~~text
RHO2_V9_ADAPTER_ONLY=true
GRADE2_MEMBER=false
GRADE2_NONMEMBER=false
A0=false
COMMON=false
COFINAL=false
FAKE=false
IHARA=false
verified=false
~~~
