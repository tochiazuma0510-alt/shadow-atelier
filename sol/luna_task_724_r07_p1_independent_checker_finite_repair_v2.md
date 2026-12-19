# Luna Task724 - independent P1 checker v2 finite repair

## 0. Scope

Repair exactly the complete Task718 blocker list. Do not redesign the
componentwise arithmetic, edit producer v4, run real Task554 artifacts, run
GHA, or perform git.

Read in full:

- `sol/sol_reply_718_audit_r07_task713_p1_independent_checker.md`
- `sol/sol_reply_721_audit_r07_task720_p1_semantic_v4.md`
- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v4.py`
- `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v1.py`

Create without overwriting v1:

- `crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v2.py`
- `sol/luna_reply_724_r07_p1_independent_checker_finite_repair_v2.md`

The accepted producer candidate is exactly:

```text
path   search/d972_r07_grade2_p1_componentwise_semantic_replay_v4.py
bytes  41259
LF     381
SHA256 ff50d0ad50e080a15075bb52365987d9e389bf59e5e39666002b710947287a17
```

## 1. Exact six repairs

1. Add exactly `origin_reductions` to the required Task554 block-body key set.
   Preserve all existing key/cardinality/expression/DAG/basis checks.
2. In the production block replay, compare computed origin number `i` with
   stored origin number `i`. Never use `[-1]` and do not slice the 8,232-element
   list each iteration. Require exact count/exhaustion at EOF.
3. Bind the producer-v4 path and the immutable literal SHA above. Hash the
   actual file and require equality before artifact work. Replace the
   unversioned five-receipt wrapper interface by the actual six canonical
   producer receipts: prepare, ordered blocks 0--3, and join terminal.
4. Require `cv_sum_table` to be a length-four list of `plain_int` values, then
   exact `[1,0,0,0]`, and recompute its digest from the received typed list.
5. Add one production-called CLI validator. Exactly one of selftest, compact
   check, or complete named check is selected; all cross-mode fields are
   forbidden and no supplied option may be silently ignored.
6. Replace the Task718-green-but-inadequate fixtures by live bounded fixtures
   which exercise the exact repaired production branches, as detailed below.

## 2. Exact producer-receipt interface

Use one unambiguous interface; do not retain alternate wrapper/list shapes.

Compact form:

```text
--check PREP_ROOT B0_ROOT B1_ROOT B2_ROOT B3_ROOT \
        PREP_RECEIPT B0_RECEIPT B1_RECEIPT B2_RECEIPT B3_RECEIPT \
        JOIN_RECEIPT OUTPUT
```

Named form:

```text
--prepare-root PREP_ROOT
--block-roots B0_ROOT B1_ROOT B2_ROOT B3_ROOT
--phase-receipts PREP_RECEIPT B0_RECEIPT B1_RECEIPT B2_RECEIPT B3_RECEIPT
--join-receipt JOIN_RECEIPT
--out OUTPUT
```

Parse every receipt with the existing canonical final-LF parser. Independently
validate each phase receipt as before. Additionally validate the exact v4 join
receipt key set and values:

```text
schema=d972.r07.p1.componentwise.v1
terminal=TASK554_P1_COMPONENTWISE_SEMANTICS_REPLAYED
global_relations=32280
old_ranks=2014
new_ranks=6045
dag_nodes=8059
old_local_relations=8232
direct_packet_halves=32928
packet_basis_halves=32928
new_actor_identities=24180
compound_obligations=65340
resident_global_matrix=false
independent_checker=false
precision2=false
A0=false
COMMON=false
COMPATIBLE_LIFT=false
FAKE=false
IHARA=false
verified=false
producer_sha256=<exact v4 SHA above>
```

Require strict types, including bool-not-int, and agreement with the five
phase receipts and the checker's independently replayed counts. Bind all six
raw canonical receipt SHA-256 values in the final checker result. Do not accept
a join receipt alone, omit the join, or accept a separately invented wrapper.

## 3. Required bounded live fixtures

Keep all useful existing fixtures, but make the following genuine:

- a correct-key bounded body reaches the exact production block-key helper;
  deleting or renaming `origin_reductions` rejects;
- at least two distinct packet origins enter the production
  `expected_origin_reductions` comparison branch in correct order; swapping
  them rejects;
- a nonzero old-grade row with a nonzero negative reduction enters the same
  old-lift arithmetic used by `replay_prepare`; changing its sign rejects;
- wrong block parent and true A0/COMMON/lift/fake/Ihara/verified mutations are
  actual mutated receipts passed through their production validators;
- `[true,false,false,false]` with the old integer digest rejects through the
  production projector validator;
- missing join, wrong join count/terminal/claim, reordered phase receipts,
  changed producer path bytes/SHA fixture, mixed CLI forms, partial named form,
  and compact+named combinations reject;
- the perfect bounded six-receipt chain accepts through the same join
  validator called by actual mode.

Do not claim `run_actual_check` itself was executed unless a complete safe toy
artifact root drives it. Factored helpers are acceptable only when they are
the exact helpers called on the production route. Every reported mutation
must assert that the mutated object is rejected, rather than asserting a
known-good false value is true.

## 4. Preserve sound design and claims

Preserve the independent arithmetic, exact 65,340 obligations, 8,059 DAG
nodes, packet ranges/EOF, Q1 endpoints/Walsh, FIFO, safe roots, resource
UNKNOWN behavior, bounded memory, atomic output, and no producer/Task565/shared
executable import. Reading the exact producer-v4 bytes only for the pinned hash
is allowed.

The only possible success remains independent P1 componentwise replay.
`independent_checker=true` is metadata; precision2, A0, COMMON, compatible
lift, fake, Ihara and verified remain false.

Run only py_compile, bounded selftest and bounded CLI fixtures. Reply with
exact files/bytes/LF/final-LF/SHA-256, repair locations, commands/results,
accept/reject counts, `ACTUAL_FIVE_ARTIFACT_CHECK=DEFERRED_TO_GHA`, and
`verified=false`.
