# Sol Task 556 — audit the frozen A4 v27/v37/v49 snapshot

Role: Sol(max), independent adversarial audit only. Process every numbered
section in order. Luna Task552 was stopped after writing its three code files
but before a reply. Treat the pinned snapshot below as candidate, do not edit
it, and change only the designated reply in section 8. Do not use git, GHA,
es7ops, another agent, the real 841-MB archive, or the 6,441-row production
job. Run at most one local Python process at a time.

## 1. Read the full dependency chain

Read in full:

1. `sol/sol_reply_546_audit_r07_a4_bordered_echelon_resume_v1.md`
2. `sol/luna_task_552_r07_a4_bordered_resume_repair_v2.md`
3. `sol/proof_r07_boundary_quotient_bordered_echelon_v434.md`
4. `search/d972_r07_word_independent_successor_kernel_v26.py`
5. `crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py`
6. `search/d972_r07_word_independent_successor_kernel_gha_driver_v48.g`
7. `search/d972_r07_word_independent_successor_kernel_v27.py`
8. `crosscheck/check_d972_r07_word_independent_successor_kernel_v37.py`
9. `search/d972_r07_word_independent_successor_kernel_gha_driver_v49.g`

Frozen candidate identities:

| file | bytes | SHA-256 |
|---|---:|---|
| v27 | 65,369 | `554ef545c905f630fa39e595144e8d4ca9d5f5e533e48d8c8d6b69826f64239e` |
| v37 | 28,626 | `f1cc312e51d14cffcb7151d4b0d8235948d4937625a40e64e8fceddfa37dd06e` |
| v49 | 13,057 | `9d6957c08956206a58cd2c04dc56e069078889a503cc89976fffd0d2cfeaf5ae` |

Recompute the pins first and STOP on drift.

## 2. Run only bounded reached-path checks

In a repository-external temporary directory, and one Python process at a
time, run:

- `py_compile` for v27 and v37;
- the producer's seconds-scale fixture;
- the checker's seconds-scale fixture and its validation of the producer
  fixture if supported;
- ASCII-byte validation of v49 and a parse/generation check through the
  repository GAP wrapper with all generated files confined to the external
  temporary directory.

Do not accept a PASS boolean alone. Confirm from code coverage and mutations
that the fixture actually reaches the repaired production functions. Record
commands, timings, exit codes, peak RSS where available, and exact outputs.

## 3. Audit the one ordinary chain and authenticated install

Trace the production main call path. Check that the original archive
base/HEAD/delta names remain one reachable chain, the same real HEAD is used
as resume input and checkpoint output (or one fully resealed fork exists),
and no nonexistent renamed base can be derived. Check body-before-HEAD writes
and unique completed/open-row persistence routes.

Verify that base and delta restore install and compare the actual open query,
candidate/mask state, oracle epoch, semantic counters, B/K ranks,
event/record counts, dual/correlation data and terminal HEAD binding before
new candidate work. Mutate query, epoch, digest and HEAD linkage through the
actual validators.

## 4. Audit scales and ownership

Trace both distinct scale contracts through their actual restore entry
points:

- frozen migration permits boundary scale 1/2 but normalized legacy combined
  scale 1 with empty reduction and `{label:1}`;
- post-base bordered delta permits normalized B scale 1/2 and never enters the
  frozen-migration gate.

Confirm reached cases for boundary-2/combined-1 and post-base scale 2.

After migration, inspect object ownership—not merely field names. There must
be one packed/full B owner; events and result views may retain only compact
labels, pivots, scalars and digests, never `column`, `boundary_row`,
`combined_row`, `combined_detail.row`, or an equivalent full dictionary.
On a positive result, `pure_B_roster`, `mixed_basis`, canonical views and
checker input must not duplicate full B maps. Compact compatibility metadata
under an old field name is allowed only if its bounded contents are proved.

## 5. Audit producer/checker schema and physical replay

Compare every positive/RESOURCE field required and emitted. Check that the
checker compares the full bordered `B+K` invariant, not an obsolete B-only
view. Trace the actual positive branch to independent physical
base-plus-delta replay; it must consume the real chain and cannot silently
fall back to a fresh duplicate echelon. RESOURCE may produce only a typed
continuation receipt and no progress claim.

Check exclusive terminals, source/authority pins, streamed ZIP access without
`extractall`, row ordering, caps, and every downstream false flag. A fixture
helper that bypasses the production branch does not discharge these gates.

## 6. Audit driver v49

Require ASCII only, immutable release URL/hash/bytes, exact producer/checker
pins, original ordinary checkpoint naming, same resume/checkpoint path,
resource caps, terminal markers, fail-closed shell behavior, and artifact
coverage of the durable ordinary and physical chains. Confirm that running
the GAP file only generates a shell driver and does not itself touch the real
archive or start production during this audit.

## 7. Verdict discipline

Return exactly one:

- `A4_BORDERED_RESUME_SNAPSHOT_GO_FOR_IMPLEMENTATION_REPLY`
- `A4_BORDERED_RESUME_SNAPSHOT_GO_AFTER_NARROW_REPAIR`
- `A4_BORDERED_RESUME_SNAPSHOT_STOP`

GO means only that the frozen implementation candidate may receive its Luna
reply and a later dispatch decision. It does not advance row 27 or A4. If a
defect exists, give the smallest exact repair; do not modify code. Distinguish
fixture evidence, static proof, and any untested production path.

## 8. Designated reply

Create only:

`sol/sol_reply_556_audit_r07_a4_bordered_resume_snapshot_v1.md`

Record pins, commands, reached paths, failures, ownership accounting, and
verdict. End with:

`A4: 1/3 THROUGH ROW 26; ROW 27 NOT ADVANCED`

`A0 / COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED`

`verified=false`
