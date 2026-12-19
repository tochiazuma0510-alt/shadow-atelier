# Luna task 425 — v7 exact dispatch patch

## Verdict and scope

Task424/v6 is **NO-GO**. Keep its standalone quotient architecture and every
passed input/output-seal and boundary-free invariant. Make one versioned v7
patch containing only the five confirmed production-loop blockers below.
This is not another redesign or audit framework.

Allowed new outputs only:

1. `search/d972_r07_a0_pb34_direct_quotient_owner_v7.py`;
2. `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v7.py`;
3. `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v7.g`;
4. `sol/luna_reply_425_r07_a0_pb34_direct_quotient_owner_v7_dispatch_patch.md`.

Read task424, v6, its reply, and the five findings below. Do not edit old
files, workflows, proofs, v220, checkpoints, or artifacts. Do not run
production locally, commit, push, or dispatch. Run only compile/help and
seconds-scale executable fixtures.

## 1. Correct physical aggregation — no coordinate loss

V6 lines 194/200/207 retain only keys whose prefix is not `O`; this discards
every occurrence quotient coordinate and keeps essentially only the two `N`
coordinates. Replace all three sites by one explicit helper which implements
v405/v406's physical aggregation:

- for `O + ordinal + Qkey`, remove exactly the first two bytes and add the
  coefficient into `Qkey` modulo three;
- retain `N` coordinates unchanged;
- reject any other occurrence-row key;
- cancel zero sums.

The helper output is already in quotient coordinates; either insert it
directly or pass it through a demonstrably identity-on-canonical-Q transform.
Do not apply an old-coordinate interpretation. One executable fixture must
contain at least two tagged occurrence Q coordinates which aggregate to a
nonzero physical Q coordinate plus one N coordinate; it must fail under v6's
filter.

## 2. Restore the reachable positive terminal

V6 returns `UNKNOWN` as soon as `phys.dual(target)` has zero remainder, so a
candidate is unreachable. Implement and call the compact positive terminal
from the accepted v403/v406 design. It must:

1. expand each selected PHYSICAL source through `occ.expr` and the
   `LEAF(seed)` / `CONJUGATE(letter,parent)` instruction DAG; conjugation
   letters prepend in the same convention as v4/v5;
2. reconstruct the fresh physical source from the authenticated occurrence
   pivot using the corrected aggregation helper, with no original-row map;
3. reconstruct each selected action row from the exact
   `pure_relations(4)[5:11]`, `family_index`, and `translation_blob`;
4. assemble the literal correction word with the frozen v3 word helpers,
   perform the existing 54-lattice exactification, and require exponent pair
   `(0,0)` and all joint identities;
5. freshly evaluate all eleven Fox occurrences and require the quotient
   correction sum to match;
6. require `target + correction_sum + action_sum = 0`.

On success return `COMMON_CANDIDATE`, never `COMMON_WORD`, and keep every
public promotion flag false. Emit exactly the candidate envelope already
expected by the checker: literal word, exact exponent pair, strict/direct
replay flags, compact seed/prefix atoms, sanitized action ancestry with
`family_index`, `translation_blob`, selected coefficient and encoded fresh
source row, plus encoded target/correction/action sums.

All word and row helpers must be called from their real v3/v7 namespace. An
executable bounded fixture must traverse the instruction-DAG/source-selection
helper and the final sparse zero-envelope helper; a constant
`positive_replay=True` is forbidden.

## 3. Make the controlled time stop real

V6 parses `--seconds` but never reads it. The single resource guard must test
both elapsed seconds and RSS before and after every seed, completed four-letter
parent, six-action batch, and immediately before checkpoint serialization.
On elapsed limit or RSS limit, force an atomic checkpoint and return
`UNKNOWN_RESOURCE` with a reason distinguishing time from RSS. Preserve
`MEMORY_STATE_LIMIT` for a restored quotient state already at the RSS cap.

Add an executable toy clock fixture which crosses the limit and proves the
resource-stop/save path, without bootstrapping production.

## 4. Freeze durable telemetry instead of aliasing live echelons

V6's last durable object aliases live row/order dictionaries which continue to
mutate after the checkpoint is sealed. After a successful seal, retain an
immutable scalar summary copied from that exact sealed state:

```text
phase, seed_cursor, parent_cursor, action_cursor,
occurrence_rank, physical_rank, frontier_length,
occurrence_pivot_nnz, physical_pivot_nnz,
checkpoint_seq, checkpoint whole bytes/SHA
```

Artifact telemetry must use this scalar summary only. On resume, initialize it
from the authenticated input state. The checker must compare the summary to
the actual output checkpoint. A fixture must seal state A, mutate live state to
B, and prove the reported durable summary remains A until a second seal.

## 5. Bound progress overhead

V6 prints on every parent forever after total elapsed reaches 60 seconds and
re-sums both complete echelons each time. Track `last_progress_time` and
`last_progress_rank`. Print only when at least 60 seconds have elapsed since
the preceding report or at least 32 new occurrence pivots have been accepted.
Update both markers after printing. Compute full pivot-nnz totals only inside
that bounded report/checkpoint path.

## Preserved gates and driver

- No v4/v5 runtime dependency and no call to their quotient wrappers.
- `eliminated_boundary_rows=0`, `old_boundary_closure_present=false`.
- No boundary source, `_original_row`, originals map, or old boundary state.
- One owner process, RSS cap `4_800_000_000`, no local/GHA Python fan-out.
- Distinct immutable input checkpoint and fresh output checkpoint, with whole
  and inner seals checked.
- Initial fresh GHA run has no input checkpoint.
- Producer/checker pins and unique v7 filenames in the driver.
- Checker rejects `COMMON_WORD`; candidate remains envelope-only and
  unpromoted.

The v7 fixture must call `Quotient.transform` itself on empty and
multi-coordinate/tau inputs; do not test only a separate tau utility. The
checker self-test must rebuild a fresh valid object for each mutation.

Report exact commands, outputs, bytes and SHA-256. Answer each of the five
findings with line/function evidence. End with
`V7_LOCAL_GO_FOR_PARENT_DISPATCH` or precise `NO-GO`.

