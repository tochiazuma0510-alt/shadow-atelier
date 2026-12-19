# Task 819 — A4 bordered-resume repair v6

Role: Luna implementation worker.  Implement the smallest complete repair of
the six Task793 gates after the hostile v5 verdict.  Do not launch production
or GHA, change workflows, perform git operations, redesign the mathematics,
or add an audit framework.

Read in full, first to last:

1. `sol/sol_reply_812_audit_r07_a4_bordered_resume_repair_v5.md`
2. `sol/sol_task_793_audit_r07_a4_bordered_resume_repair_v4.txt`
3. `sol/sol_reply_793_audit_r07_a4_bordered_resume_repair_v4.md`
4. `sol/luna_reply_797_r07_a4_bordered_resume_repair_v5.md`
5. `sol/proof_r07_word_independent_successor_kernel_v434.md`
6. `search/d972_r07_word_independent_successor_kernel_v30.py`
7. `crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py`
8. `search/d972_r07_word_independent_successor_kernel_gha_driver_v52.g`
9. the frozen owners directly imported/pinned by those three files.

Write only these new versioned files:

- `search/d972_r07_word_independent_successor_kernel_v31.py`
- `crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py`
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v53.g`
- `sol/luna_reply_819_r07_a4_bordered_resume_repair_v6.md`

Process every numbered section below.  Repair production code first; fixtures
must exercise those production functions and may not replace them with
fabricated summaries.

## 1. Exact origin chronology and arbitrary continuation

On a fresh physical root with nonempty ordinary B, install the independently
authenticated row-27 origin before `direct_restore`.  Check its record/event
prefix IDs and bodies against the final ordinary stream.  Initialize archive
record/event/dual cursors, epoch, semantic counters and chain state from that
origin, never from the final oracle state or zero.  Compare archive additions
starting at those cursors and increment record/event cursors immediately after
each accepted entry, including multiple accepts in one shard.

Keep the origin immutable and distinct from the final state.  Remove the
row-27-only inherited terminal assumption from the reached RESOURCE path: one
streaming ordinary reader must capture both the authenticated row-27 origin and
an arbitrary honest final continuation (in particular row 28).  It must hash
each already-read segment buffer, not read it twice, and must not canon/JSON
clone a full state or copy final state as origin.

## 2. Complete HEAD, transition, normalization, and EOF binding

Bind each physical row transition to the independently materialized ordinary
terminal record and event IDs **and digests**, not membership in an ID set.
Cross-bind the final physical terminal digest, row digest, record digest,
event digest, bodies, counters, epoch and complete state digest at EOF.

Implement v434 normalization on the live insertion path.  Independently reduce
the raw candidate and stored boundary row through the current reducers and
derive their scales; do not compare producer scale metadata to itself.  Include
an honest live scale-two rank rise whose normalized pair is the v434-required
boundary/combined `2/1` and which is obtained through ordinary `add_boundary`,
not direct migration.

When publishing obsolete EOF, update the inner `completion_state.obsolete`
before sealing the complete HEAD.  Reload the genuinely published EOF and
compare every complete field.

## 3. RESOURCE and no-progress relation

Replace the reached-path call to the frozen row-27-specific ordinary
materializer with the single reader from Section 1.  Carry only bounded current
state and the two compact snapshots.  Do not retain shallow aliases that later
mutate the base snapshot.

The RESOURCE certificate must relate the independently materialized origin,
ordinary final state and physical final state using all completed counters,
record/event/dual counts and digests, terminal bodies, epoch, complete state
digest, head/archive identity and exact no-progress relation.  It must work for
both zero-local and nonzero-local continuations and must not construct K.
UNKNOWN_RESOURCE remains typed and must never become NONMEMBER.

## 4. Independent positive recurrence and closure

In v41 derive `candidate_E` and `Q` independently from the candidate literal
word, query, exact current B reducer and frozen recurrence.  Reconstruct raw
coefficients and bind `ancestry.parent_query` to its independently read
ordinary record/event.  A compensating producer mutation of E and Q must fail.

Independently rebuild the initial/anchor, bridge, queue/action matrices and
inverse laws from pinned authority inputs.  The closure payload/digest must bind
those objects, the authority row stream, the physical/ordinary/origin digests,
and K.  Do not copy producer `initial`, `bridge`, `inverse_laws`, queue or A4
flags into the checker result.  The positive comparison must cover the full
invariant, not only stream rank and a K summary.

## 5. Bounded ownership and serialization

Build the final ordinary B metadata summary once in the outermost result path.
Do not construct the v28 full stream and then a second replacement stream.
In memory, all required views may reference one immutable owner; on disk/JSON,
serialize the full row roster once and let `pure_B_roster`, `mixed_basis` and
closure views use authenticated digest/count references.  Eliminate repeated
packed-row digest traversals on the normal reached path.

The ordinary continuation reader must read each segment once and retain only
bounded current state plus compact origin/final receipts.  Report peak retained
full-roster owners by path and reject any hidden second dense owner.

## 6. Honest bounded fixtures

Use production functions to cover at least:

- a nonempty base archive starting at the real-shaped origin;
- two accepts in one shard and correct per-entry ordinals;
- genuine complete HEAD comparison;
- live scale-two `add_boundary` yielding `2/1`;
- terminal record/event/digest mutation rejection;
- obsolete EOF publish followed by reload;
- row-28 ordinary delta continuation;
- nonzero local continuation without base-state aliasing;
- RESOURCE complete-relation field mutations;
- independently derived nontrivial E, Q and coefficients;
- compensating E/Q forgery rejection;
- parent-query record/event mutation rejection;
- bridge/action/inverse/anchor mutation rejection; and
- a genuinely sealed final EOF, not an open R:28 control.

Fixture helpers may make tiny inputs, but may not monkeypatch the semantic
routine being tested, `_expected_candidate`, dual validation, archive
chronology, or the inherited writer.  State exactly which general function
each fixture reaches.

## 7. Driver and bounded checks

The v53 GAP driver must pin exact bytes/SHA-256 of v31/v41, all frozen owners,
proof v434 and authority inputs exactly as v52 did, and must generate a
syntactically valid shell without launching it.

Run only bounded local checks:

```text
python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v31.py crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py
python -B search/d972_r07_word_independent_successor_kernel_v31.py --fixture
python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py --fixture
.\gap.ps1 search\d972_r07_word_independent_successor_kernel_gha_driver_v53.g
```

You may syntax-check the generated shell outside the repository.  Do not open
or replay the 841 MB production archive locally and do not run production.

## 8. Reply and claim boundary

Report exact receipts, bounded timings/counters, reached call paths, each of
the six Task793 gates, and any remaining first production boundary.  Do not
claim A4 advancement, A0, COMMON, lift, fake or Ihara.  End with
`READY_FOR_HOSTILE_REAUDIT` only if all commissioned production paths and
fixtures pass; otherwise name the first exact blocker.  `verified=false`.
