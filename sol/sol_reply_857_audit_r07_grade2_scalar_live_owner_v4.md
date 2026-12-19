# Sol 857 -- hostile audit of grade-two scalar live owner v4

## Ruling

V12 does not close the actual scoped scalar-mode implementation boundary.
Task856 accurately reported that no bounded end-to-end fixture was added, and
the v12 producer/checker are byte-for-byte copies of v11.  That missing fixture
is not the only issue: static call-graph inspection and two bounded negative
smokes expose load-bearing defects on the live paths themselves.

The arithmetic cores for the five value arrays and the three global-relation
cases are substantially correct.  The public scalar dispatches are also
distinct from the inherited owner.  Nevertheless, neither live route can
currently reach an accepted scalar terminal, the alleged `RawDual` is not a
v534 raw-dual receipt, and the launch does not authenticate a separator.
Consequently the green inherited selftests and Task712 smokes cannot accept
the implementation.  `verified=false`.

## F857-1 -- load-bearing correctness: both live routes die at seed evaluation

Producer `scalar_live_owner` calls `_seed_direct_values` after completing the
P1 pass and relation construction.  Checker `scalar_live_check` analogously
calls `checker_seed_values`.  Both functions resolve their helper and word
file through a global named `ROOT`, but neither v12 module defines `ROOT`.

Direct bounded calls reproduced the real failure:

```text
producer _seed_direct_values(zero_q,0)
  NameError: name 'ROOT' is not defined       (producer line 3142)

checker checker_seed_values(zero_q,0)
  NameError: name 'ROOT' is not defined       (checker line 2337)
```

Thus an otherwise valid full launch would perform its expensive authenticated
P1 pass and then terminate `REJECTED`; it cannot emit/accept either a
`Violation` or `ScalarEOF`.  Compilation and the old scalar selftests do not
call these functions and therefore do not cover this defect.

Even after defining a path, both sides dynamically load the same executable
helper `check_d972_r07_a0_first_rung_grade2_prebuild_v1.py` and the same
unreceipted `scratchpad/a0_paper_words_v1.json`.  The direct seed values are
independent of the reduction arrays, but they are not independently
implemented or authenticated across producer/checker.  A common helper or
word-file error would agree on both sides.  This is an independence blocker,
not merely a missing test.

## F857-2 -- load-bearing correctness: no authenticated separator enters the mode

The live launch contains bare fields `separator_generation`, `current_S_head`,
and a packed lambda file.  The code authenticates only the lambda file's own
size/hash.  On both sides:

- `current_S_head` is never read after the launch key-set check;
- no separator receipt or current-`S` receipt is opened;
- no `lambda(S)=0` replay is performed;
- no `lambda(rho2)=1` replay is performed; and
- the integer generation is merely copied and compared with the same launch
  value.

The rho2 parent is authenticated by the inherited base launch, but it is never
paired with lambda.  An arbitrary 48,384-trit covector can therefore be
presented as the lambda of a `RawDual`.  Equations v533 (2.1)--(2.3) do define
a conditional scalar primitive for an arbitrary covector, but strict physical
rise and the intended separator-generation join do not follow from such a
primitive.  The current `scalar-live.v10.result` schema does not mark this
limitation or require a separator-receipt digest, so the stronger receipt type
is not enforced.

## F857-3 -- load-bearing receipt defect: the constructed object is not v534 RawDual

The numerical construction itself uses the right direction: `B` is applied by
transpose to lambda, the input word is extended left-to-right by actor
adjoints, and the four right children are obtained from the resulting raw
`q`.  No normalized pivot is used in those array calculations.

The sealed record does not establish that fact, however.  For every word,
including a nonempty one, producer emits only

```text
word_node = {"actors": [...]}
actor_table_identities_along_w = [actor integers]
raw_predecessor_sha256 = None
raw_q_packed_offset = 0
```

There is no root/edge parent chain, no intermediate packed-q digest, no
per-edge Task712 table identity, and no stored/reopened packed-q object to
which the offset and length refer.  `B_adj_table_identity` is the literal
string `"B_adj"`, not an accepted table receipt.  No separately sealed
`DualPivot` is accepted by the live launch at all.  Checker recomputes the
final q, but ignores the word-node, predecessor, B identity, actor identities,
and packed location.  Hence a resealed mutation of those fields survives the
live checker so long as the final q digest is left unchanged.  This fails the
v534 raw-versus-normalized and topological-word boundary.

## F857-4 -- Task712 is usable, but the full typed envelope is not closed

Both independent Task712 smokes accepted the real artifact and returned the
pinned manifest SHA-256
`48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`.
Both implementations reconstruct the adjoints from forward triples and
compare them with the five selected explicit adjoint tables.  The subsequent
fixed-width map applications bind the actual `B:36288->48384` and
`T:36288->36288` coordinates for the pinned artifact.

This is real code-path progress, but not the full Task854/855 envelope:

- workflow and checker JSON are accepted by selected `.get(...)` fields,
  without exact key sets or pinned receipt digests;
- forward-table semantic fields such as declared dimensions, encoding, EOF,
  map kind, and filename-slot-to-actor equality are not all asserted (the
  producer alone requires an exact forward receipt key set);
- explicit adjoint files are hash-checked but their own footer/body/count and
  complete receipt semantics are not replayed; and
- none of the accepted per-table identities is propagated into `RawDual`.

The immutable manifest hash makes the observed real artifact unambiguous; it
does not turn placeholder RawDual identities or subset validation of the
workflow/checker receipts into the required typed joins.

## F857-5 -- global scalar formulas and production EOF

Conditional on reaching them, `_global_relations` and
`checker_global_relations` independently implement the audited three cases:

1. every seed receives all four old reductions and, for each old character,
   all four target-new `origin_reductions`;
2. every old pivot/actor receives its shifted old transition and all four
   target-new reductions; and
3. every new pivot/actor receives the same-new-block transition.

The two implementations normalize modulo 3 separately.  Seed direct values
are computed separately from the relation streams, and both scalar loops use
`direct - reduction`; actor slots are `(1,-1,2,-2)` and use the four raw child
arrays.  These local formulas agree with v533/v534.

Production constants are rigid in this version:

```text
P1_ROWS       = 8059
SCALAR_ORIGINS = 44 + 4*8059 = 32280
```

Both producer and checker require 8,059 actor rows and 32,280 scalar records.
V12 contains no scalar bounded-row injection, so none can leak into
production.  This proves the production constant is unchanged; it does not
supply the bounded entrypoint evidence Task856 was commissioned to produce.

## F857-6 -- load-bearing checker joins and live mutation boundary remain open

The producer result has not been passed through the checker entrypoint.  More
strongly, the current checker accepts a broken authenticated join.  I produced
a valid in-memory zero EOF, changed only its `raw_dual_sha256`, resealed it,
and passed it to `replay_scalar_receipt`.  The observed terminal was:

```text
RESEALED_WRONG_RAW_DUAL_EOF=ACCEPTED
```

The EOF branch checks counts and the independently recomputed rolling scalar
chain, but unlike the violation branch never compares
`receipt.raw_dual_sha256` with the supplied RawDual.  It also has no scalar
HEAD binding the P1 manifest and global relation stream at EOF.  The
Violation branch, in turn, does not check `word_node_sha256` or
`scalar_prefix_digest`.  These are v534 join failures at the intended scalar
checker boundary.

The outer producer fields `value_sha256` and `relation_sha256` are never read
by `scalar_live_check`.  Full independent terminal recomputation would be
enough for the scalar result, so this omission is not separately dispositive;
however the two fields are self-declared, cannot be cited as evidence, and
must either be removed/typed as non-evidentiary or compared with the checker's
five arrays and relation stream.

The required live semantic mutations were not implemented.  The reported
`normalized_dual`, `generation`, `direction`, `omitted_new`, and `wrong_sign`
labels come from the inherited synthetic v9 selftest.  In particular,
`wrong_sign` only permutes actor order, and `omitted_new` removes an actor row;
neither mutates the live arithmetic/sign or an inner new-block coefficient.
Short P1 instruction/cache reads on the live readers raise ordinary
`RuntimeError` and are reported `REJECTED`, not the commissioned
`UNKNOWN_RESOURCE`.  No live short-relation, RawDual parent-link,
normalized-child, generation/current-S, or provider mutation reaches the
public result boundary.

Counters likewise do not establish the requested trace.  Producer counters
are process-global and not reset or sealed into the live result.  The
checker-local P1 loop accumulates live values but does not increment the
displayed `SCALAR_CHECK_CALLS`; the familiar `8059/32281/96840` values are
only old selftest activity.  Task856 correctly made no contrary claim.

## F857-7 -- material performance blocker on the producer scalar path

There is no eager `32280 x 36288` defect matrix and no per-origin P1 reopen;
the five value arrays themselves are exactly `5*8059=40,295` bytes.  The
checker performs one chronological cache scan at its live row-read site.

The producer also scans the P1 cache once, but does so through the inherited
`Presentation1.lift2`.  For every P1 row that path reconstructs and packs an
unneeded 96,776-trit precision-one row from Task554.  It opens two Task554
blob files for each of 2,014 old rows and one for each of 6,045 new rows:

```text
2*2014 + 6045 = 10,073 extra file opens per RawDual scan.
```

It additionally retains all DAG/basis descriptors.  The checker scalar path
does not perform this reconstruction, and the scalar formulas use only the
degree-two character slice plus the already authenticated Task554 relation
bodies.  This inherited general-owner work is therefore material overhead on
the result-dependent route and violates the commissioned lean one-pass scalar
owner.  The inherited rho2 validator also reads and retains the approximately
75 MB signature/bucket payload although the unchecked separator relation
never uses it.

## F857-8 -- honest downstream boundary

The two named provider absences remain hard:

```text
NOT_READY:authenticated_physical_provider
NOT_READY:authenticated_current_S_provider
```

No grade2 MEMBER/NONMEMBER, A0, COMMON, compatible/cofinal lift, FAKE, IHARA,
cross-checked, or verified claim is emitted by the scalar result/checker.  This
part of the boundary passes, but cannot cure F857-1 through F857-7.

## Bounded audit commands and observations

```text
python -B -m py_compile <producer-v12> <checker-v12>
  exit 0

producer --selftest
  exit 0; inherited scalar counters 1 / 8059 / 32281

checker --selftest
  exit 0; inherited scalar counters 2 / 8060 / 96840

producer and checker --task712-smoke <accepted Task712 root>
  both exit 0; used_tables=5; pinned manifest digest matched

direct live seed-function smokes
  both exit 1 with NameError(ROOT)

resealed wrong-RawDual ScalarEOF replay
  accepted (incorrect)
```

The v11 and v12 SHA-256 values are identical on each side:

```text
producer bcf8f6834f7d763f1fee644f4addc334885e7df8e12f51d6f6cbc865823240ba
checker  6fc07b87c7c96276066d1d57a92bd65fceeb3f45f10cf3ca6b132d015e6dbbf0
```

No production computation, physical provider, git, GHA, credential, or code
change was performed.

VERDICT=FAIL
IMPLEMENTATION_ACCEPTED=no
