# Task 832 Sol(max) hostile audit -- targeted grade-two rho2-v9 adapter v7

## 1. Verdict

`VERDICT=FAIL`, narrowly and for an evidence/fixture defect rather than a
discovered defect in the static production adapter path.

The production code, as read, has the requested exact endpoint-v9 pins,
requires the acquisition receipt, admits the final P1-v8 candidate while
excluding its checkpoint dialect, stages bulk bytes in one bounded copy/hash
pass, and leaves both physical barriers hard.  However, the delivered stager
selftest does not execute a successful staging operation at all.  It prints
`"atomic_promotion":"PASS"` without reaching the copy or promotion branch,
and its mutation checks exercise the unused `stream_receipt` test helper
rather than the production `small_json` / `copy_stream` paths.  This directly
misses Task829 section 6's bounded accepted-flat-parent and atomic-promotion
fixture, and makes Reply829 section 4 overclaim its evidence.  I therefore do
not release this version for use, even as an adapter, until that narrow
fixture/report defect is repaired.

No grade-two, A0, COMMON, cofinal, fake, Ihara, cross-checked, or Lean-verified
claim is created by this audit.

## 2. Scope and comparison

I read completely:

- `sol/luna_reply_829_r07_targeted_grade2_rho2_v9_adapter_v7.md`;
- `search/d972_r07_targeted_grade2_owner_generated_join_v7.py`;
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py`;
- `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py`.

I compared both validators against their v6 predecessors, and compared the
P1-v8 final-manifest construction against the inherited P1 consumer ABI.  I
also used Task824's audited small envelopes and frozen receipt table as the
endpoint reference.  I did not run a production payload, a heavy scan, GAP,
GHA, or any mathematical computation, and I did not implement a repair.

The complete v6-to-v7 diffs of the two validators are confined to:

1. the consumer schema bump;
2. the exact v9 producer/checker dialect tuple;
3. the terminal P1-v8 schema/status entry;
4. fixed v9/acquisition receipts and their validation;
5. the additional exact `rho2_parent.acquisition` launch member; and
6. bounded fixture/report additions.

The inherited arithmetic, ancestry, occurrence-lift, member, nonmember, and
column-generator functions have no semantic diff.

## 3. Endpoint-v9 and acquisition binding

The three new programs independently carry the commissioned acquisition
identity exactly:

```text
schema=d972.r07.targeted-grade2.rho2-v9.acquisition.v1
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
```

Canonical ASCII serialization with final LF is independently 550 bytes and
has SHA-256
`306c5906be7af744852a751c7af3b1fe0ab48a636b5d601bd34a10205499896b`.
Both validators require the exact basename `acquisition.json`, the exact
three-key receipt shape, bounded regular-file hashing, canonical bytes, and
equality to all 13 fields.  The receipt byte count and digest are therefore
forced by the canonical object even though they are derived rather than
duplicated as constants.

The registered v9 dialect is exactly:

```text
d972.r07.a0.fresh-precision2-endpoint-signature.v9
R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CANDIDATE
d972.r07.a0.fresh-precision2-endpoint-signature.v9.checker
R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V9_CHECKER_PASS
```

Payload and checker schema/marker are selected and checked as one tuple.
The legacy tuples retain their former exact matching rule; v9 is not
relabeled as v5/v6.

For v9, both validators additionally require the literal manifest receipt
26,047 bytes /
`55c42f06e70b2150d324ed8649fe4af0e6db1bf0e87e315db570d1fa80f61488`,
the literal verdict receipt 418 bytes /
`cdf0654738a10acf59844df3b9dda5ab8efdf2e387bba7d69b691a4ad46b2848`,
canonical verdict bytes, and exact equality of the seven-entry receipt map.
The small accepted artifact envelopes at the Task824 external path reproduce
those two sizes/digests and the exact v9 tuple.  I read the manifest receipt
map but did not rehash the two 28/46 MB payloads in this bounded audit; their
digests remain Task824 evidence:

| file | bytes | SHA-256 |
|---|---:|---|
| `authenticated-roots.json` | 255846 | `af1b035e0eb0af6e593770affb52a52905609fd9c19e988b0b7e8cf69e7592c5` |
| `lower-dense.bin` | 32260 | `c5657f998c12426cb1f2c1b4ae1e3a99ce4df9d61101eb33fba7921303bb4830` |
| `path-signatures.json` | 28393211 | `ef7fbd1d44647c058b33a1c18894ff5411dcd7870e7cf7e24b6763b68557ab25` |
| `rho2.bin` | 12096 | `b41b9e69fc1257bb1542062a2496bc94bd3cbe6b01e03aba653dae2e4af17c2e` |
| `rho2-dense.bin` | 48384 | `abfafbc7521af43c75f1b5a73a6da5d37b90ec1648b649401d684a58cf16752e` |
| `signature-buckets.json` | 46469668 | `e67876dce3bb144ad6afa4895236c8fc37fbc0488c135f9903d8288039829c43` |
| `target-dense.bin` | 80644 | `122dca3cf3dc3299214f1ba4c2bc5b82dbe64e510f8aef482329316c2a935ea2` |

The external-provenance boundary must remain explicit: `acquisition.json` is
an unkeyed commissioning envelope.  The offline code can require the frozen
API values but cannot prove that the caller obtained them from GitHub or
recompute the archive digest from an extracted directory.  A later trusted
workflow must create/authenticate that envelope.  Neither identical unchecked
payload bytes nor a directory name establishes accepted-artifact provenance.

## 4. P1-v8 acceptance and checkpoint exclusion

Both `P1_VARIANTS` tables contain exactly the new terminal entry

```text
d972.r07.canonical-p1-dag-degree2-lift.v8
CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE
```

and do not contain
`d972.r07.canonical-p1-dag-degree2-lift.checkpoint.v8` or
`UNCHECKED_PREFIX_CHECKPOINT`.  Static comparison with
`d972_r07_canonical_p1_dag_degree2_lift_v8.py` confirms that its completed
manifest emits the accepted schema/status and the same cache/instruction,
dimension/order, ancestry, EOF, and false-claim ABI consumed here.  A literal
checkpoint fails the schema/status gate before it can become a P1 parent;
rewriting only its schema/status still cannot satisfy the terminal manifest
and 8,059-row durable-file gates.

This is a static contract check, not a completed-P1 production replay.  The
new selftests merely inspect membership/nonmembership in `P1_VARIANTS`; they
do not call either full P1 parent validator.  Their printed
`p1_v8_candidate=PASS` and `p1_checkpoint_rejected=PASS` should be read only
as registry tests.

## 5. Static staging audit

The production stager is structurally bounded and byte preserving under its
ordinary local-filesystem model:

1. input root and `task640-payload` have exact rosters;
2. every listed object is a non-symlink regular file and every joined name is
   an exact basename;
3. manifest and verdict are read once as fixed small canonical envelopes;
4. acquisition is read once as a 550-byte canonical envelope;
5. each of the seven payload objects is read once by `copy_stream`, copied
   unchanged, and SHA-256 checked during that same pass with a 1 MiB buffer;
6. output uses exclusive file creation, flush/fsync, exact flat-roster check,
   a same-parent temporary directory, an absent-destination check, and rename;
7. an already existing output is rejected before payload work.

The resulting flat roster is exactly:

```text
acquisition.json
authenticated-roots.json
lower-dense.bin
manifest.json
path-signatures.json
rho2.bin
rho2-dense.bin
signature-buckets.json
target-dense.bin
task640-verdict.json
```

No production whole-payload prehash, JSON materialization of the 28/46 MB
objects, dense payload copy, prefix scan, multiprocessing, GitHub access, or
credential access is present.

One low-severity reporting defect is independent of the release-blocking
fixture defect: the result field named `bytes_retained` is computed as the
entire 75,319,124-byte staged output, although the implementation retains only
the three small envelopes plus one bounded copy chunk in memory.  The value
should be named as staged/output bytes, or the metric should be changed to the
actual retention quantity; it must not be cited as a memory-retention claim.

## 6. Release-blocking fixture defect

The stager selftest does not substantiate its positive labels:

1. Its only call to `stage_flat` is at line 443 with an already existing
   destination.  `destination_absent` rejects immediately, before
   `validate_input`, `copy_stream`, temporary staging, or `os.rename`.
2. It manually creates a directory named `flat` with one-byte dummy files and
   calls only `output_roster`; this is not a successful stage and checks no
   source/output byte equality.
3. `copy_stream`, the production bulk primitive, is never called by the
   selftest.
4. The payload and envelope one-byte mutations at lines 383--407 exercise
   `stream_receipt`, a helper used nowhere on the production path.  They do
   not reach production `small_json` or `copy_stream`.
5. `validate_input` is never called by the selftest, so the claimed exact-v9
   manifest/verdict acceptance is also not exercised.
6. Nevertheless the result unconditionally prints
   `"atomic_promotion":"PASS"` and
   `"manifest_verdict_payload_mutations":"PASS"`.

The two validator selftests likewise call `validate_v9_receipts` only on a
deliberately bad three-byte manifest; there is no positive call through the
full v9 parent validator.  Their dialect and acquisition predicate tests are
real and pass, but they do not supply the Task829 section 6 item 1 accepted
flat-parent fixture.

This does not expose a static byte-copy flaw.  It does mean the stated
bounded evidence can pass while the complete positive staging path is broken,
which is precisely the path an adapter release must exercise.  The narrow
repair is to add a tiny dependency-injected fixture that calls the same
production validation/copy/promotion functions, confirms exact source/output
bytes and receipts, and drives one-byte mutations through those functions;
then make the printed labels derive from reached assertions.  Production pins
must remain literal and unchanged.

## 7. Hard NOT_READY gates and claim boundary

The producer hot path remains:

```text
validate_launch
  -> validate_rho2_parent
  -> validate_p1_parent
  -> validate_task554_parent
  -> run_core
  -> ForwardAncestryOwner.connection_descriptor(0)
  -> Presentation1.lift2(0)
  -> physical_lift
  -> NOT_READY:implementation.physical_lift.occurrence_aggregation
```

`Presentation1.lift2` still emits `ell=None`, `g=None`, and
`physical_evaluation=None`; `physical_lift` therefore cannot produce a live
physical row.  The producer's `member_replay` and `nonmember_receipt`, and the
independent checker's `member_coordinate_check` and `nonmember_check`, still
raise unconditionally
`NOT_READY:implementation.physical_column_generator`.  These bodies are
unchanged from v6.  Bounded analogue helpers in selftest code are not wired to
the production CLI.

Consequently no MEMBER/NONMEMBER result, A0 result, COMMON result, compatible
or cofinal lift, fake result, or Ihara result is reachable.  The rho2 object
remains only a checker-accepted, independently replayed endpoint candidate
whose serialized `cross_checked` and `verified` fields are both false.

## 8. Traversal and memory accounting

No new redundant bulk traversal or dense retention is introduced by either
v7 diff.  The only newly retained validator bytes are the 550-byte acquisition
envelope; exact v9 receipt comparisons operate on already available small
manifest/verdict bytes and receipt dictionaries.

The inherited validator behavior must not be hidden: each rho2 payload object
is hashed and then read into memory by the old `read_receipt` implementation,
and the seven raw blobs plus decoded rho2 remain retained.  The P1/checkpoint
and Task554 readers likewise retain their inherited streaming/materialization
behavior.  Those costs predate v7 and were not expanded by Task829.  In
contrast, the new stager's production bulk path is one bounded hash/copy pass
per payload file.

## 9. Bounded executions

Only the commissioned selftests and syntax compilation were run:

```text
python -B search/d972_r07_targeted_grade2_owner_generated_join_v7.py --selftest
  exit 0, reported selftest=PASS, observed 548 ms

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py --selftest
  exit 0, reported selftest=PASS, observed 396 ms

python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py --selftest
  exit 0, reported selftest=PASS, observed 156 ms
  link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE

py_compile.compile(..., doraise=True) for the same three files, with cfiles
in a TemporaryDirectory outside the repository
  PASS, 3/3
```

All inherited v6 fixtures still execute because the v6-to-v7 diffs only add a
new fixture call and report fields around the existing selftest bodies.  Exit
zero does not cure the unreached staging branches described in section 6.

## 10. Independent file receipts

| file | bytes | LF | CR | other controls | BOM | final LF | SHA-256 |
|---|---:|---:|---:|---:|---|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v7.py` | 134813 | 2822 | 0 | 0 | no | yes | `67d4910c25f2ba3de24d154692133e9331e4b5cf3dc0f4a43473185d8de15281` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v7.py` | 94810 | 1960 | 0 | 0 | no | yes | `f7a0a3b28d553a170bea07b77d58954344cdbfa8fdb8eb3d5ace7201501aaa91` |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v1.py` | 21172 | 510 | 0 | 0 | no | yes | `329c0e090f3798fa776d45cc20cf4939bcd8a44eb44fdf12847876f5b797d8e8` |
| `search/d972_r07_targeted_grade2_owner_generated_join_v6.py` | 125058 | 2640 | 0 | 0 | no | yes | `eb2f3a5a7b44e9cf4936b338db14e270920454d6697657e5ed3ed55332cbf5c4` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v6.py` | 84669 | 1757 | 0 | 0 | no | yes | `e63a9d455f4d2fc760761a7c0d822827d2200508310089221ea4acd401f7e2d6` |

The v6 hashes exactly reproduce Task828, so the predecessors are unchanged.
The three v7 hashes exactly reproduce Reply829.  I changed no worktree file
other than this Task832 reply; the repository already contained unrelated
dirty/untracked state, which I did not alter.

```text
STATIC_ADAPTER_CONTRACT=PASS
BOUNDED_POSITIVE_STAGE_FIXTURE=FAIL
RHO2_V9_ADAPTER_ONLY=true
GRADE2_MEMBER=false
GRADE2_NONMEMBER=false
A0=false
COMMON=false
COFINAL=false
FAKE=false
IHARA=false
cross_checked=false
verified=false
SAFE_TO_USE_AS_ADAPTER_ONLY=false
VERDICT=FAIL
```
