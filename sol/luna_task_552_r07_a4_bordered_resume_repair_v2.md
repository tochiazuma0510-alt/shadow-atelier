# Luna Task 552 — narrow A4 bordered-resume repair after Task546 STOP

Role: Luna implementation only. Process every numbered section in order.
This is the bounded v27/v37/v49 repair required by Task546. Do not redesign
the A4 mathematics, search order, row roster, resource cap, or provenance
model. Change only the four designated outputs in section 9. Do not download
or open the 841-MB production archive, dispatch GHA, use git/es7ops, or run
parallel local processes.

## 1. Read the complete STOP and frozen implementation

Read in full:

1. `sol/sol_reply_546_audit_r07_a4_bordered_echelon_resume_v1.md`
2. `sol/luna_task_533_r07_a4_bordered_echelon_resume_v1.md`
3. `sol/luna_reply_533_r07_a4_bordered_echelon_resume_v1.md`
4. `sol/proof_r07_boundary_quotient_bordered_echelon_v434.md`
5. `search/d972_r07_word_independent_successor_kernel_v26.py`
6. `crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py`
7. `search/d972_r07_word_independent_successor_kernel_gha_driver_v48.g`

Treat every Task546 F1--F7 finding and all six mandatory repairs as binding.
Copy forward only the minimum needed code into new versions. Do not edit v26,
v36, or v48.

## 2. Preserve one real ordinary checkpoint chain

Remove the partial filename fork. In the temporary production workspace,
preserve the archived ordinary base/HEAD/delta basenames exactly and pass the
same actual HEAD path as both resume input and checkpoint output. If the
underlying writer cannot safely update that HEAD in place, make one complete
resealed fork containing a correspondingly renamed base and every referenced
delta; never derive a base name that was not emitted.

The RESOURCE receipt must reference the actual durable ordinary chain and
the physical base-plus-delta head. A completed row and an open row must each
have exactly one reachable persistence route. Add a reached tiny-archive test
using the real archived filename pattern.

## 3. Install authenticated base state before continuation

Make base replay return and install, rather than discard:

- the exact open query and its candidate/mask state;
- oracle epoch;
- semantic before/after counters and completed counter;
- B/K ranks, event/record counts, dual state and terminal HEAD binding.

Before any candidate work, compare the recomputed live state to every
authenticated base value. Extend producer-side local-delta restore to replay
query continuity, raw candidate reconstruction, masks, rank/event/record
counts, dual/correlation facts, epoch/semantic continuity and HEAD linkage
before installing a delta. A malformed or cross-linked delta must fail
closed before mutating the live owner.

## 4. Separate the two scale contracts

Implement exactly:

- frozen K=0 migration: boundary normalization scale may be 1 or 2, while
  the already-normalized legacy combined insertion has scale 1, empty
  reduction and relation `{label:1}`;
- new bordered post-base delta: its single normalized B row may have scale 1
  or 2 and must pass the bordered gate on restore.

Do not call the strict frozen-migration gate on a post-base bordered entry.
Mirror the distinction in the checker. Exercise both a
boundary-2/combined-1 migrated row and a post-base scale-2 delta through the
actual restore entry points.

## 5. Remove full-row duplication rather than renaming it

After a migrated B row has entered the one packed boundary owner, retain in
events only compact semantic references/digests and scalar metadata. Do not
retain `column`, `boundary_row`, `combined_row`, or `combined_detail.row`
dictionaries. The reached tiny archive must prove that none of these row
bodies remains owned after migration.

On a positive terminal, do not construct duplicate full `pure_B_roster`,
`mixed_basis`, canonicalized maps, or a second from-scratch two-echelon
checker state. Define a bounded streamed/digest grammar from which the
checker can replay the complete bordered `B+K` invariant one row at a time.
Peak live ownership must be one packed B owner, the immutable K roster, and
one streamed row plus bounded reducer scratch.

## 6. Define one truthful producer/checker schema

The producer and checker must agree exactly on every required positive field;
there must be no missing `column` field or hard-coded scale/reduction story.
Authenticate the raw B grammar and immutable K roster, then compare the full
bordered `B+K` membership invariant. Do not compare only rows formerly
labelled B in the obsolete combined echelon.

Wire independent physical base-plus-delta replay into every branch that
accepts or carries physical state. On producer RESOURCE, the checker may emit
a typed checker-only continuation receipt without claiming progress. On a
positive branch, it must consume the actual base/delta chain; it must not
start the old duplicate from-scratch computation.

## 7. Keep terminals and production order fail-closed

Preserve atomic body-before-HEAD writes, row-terminal ordering, exclusive
RESOURCE/positive branches, exact source/authority pins, streamed ZIP access,
and the absence of production fixture/self-test flags. Do not use
`extractall`. Keep the existing A4 candidate order and job resource caps.

The new driver is a candidate only. It must not download the real archive or
run the 6,441-row production job in this task.

## 8. Bounded reached-route tests

Use only a small synthetic ZIP outside the repository, but call the real
repaired entry points. Cover:

1. original-pattern ordinary base/HEAD/delta resume and next write;
2. exact authenticated query/epoch/counter installation;
3. boundary-2/combined-1 frozen migration;
4. post-base scale-2 delta restore;
5. compact event ownership with no retained full-row copies;
6. RESOURCE references the one real chain;
7. positive physical checker consumes base plus delta and checks full `B+K`;
8. one-field resealed rejections for query, epoch, scale, row digest and HEAD
   linkage;
9. exclusive terminals and ASCII-only GAP driver parsing.

Tests should finish in seconds. Do not add a large SELFTEST or emulate the
production search.

## 9. Designated outputs

Create only:

1. `search/d972_r07_word_independent_successor_kernel_v27.py`
2. `crosscheck/check_d972_r07_word_independent_successor_kernel_v37.py`
3. `search/d972_r07_word_independent_successor_kernel_gha_driver_v49.g`
4. `sol/luna_reply_552_r07_a4_bordered_resume_repair_v2.md`

The `.g` driver must be ASCII-only. The reply must record exact commands,
runtime, byte/SHA-256 identities, reached-route results and peak ownership.
End with:

`A4 BORDERED RESUME v49: IMPLEMENTED CANDIDATE; INDEPENDENT AUDIT REQUIRED`

`A4: 1/3 THROUGH ROW 26; ROW 27 NOT ADVANCED`

`A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED`

`verified=false`
