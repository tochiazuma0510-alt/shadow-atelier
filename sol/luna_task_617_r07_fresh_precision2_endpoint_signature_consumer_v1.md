# Luna Task617: fresh precision-two endpoint-signature consumer

Role: Luna implementation.  Implement the narrow v470--v471 consumer which
turns an independently accepted Task601 selected-SLP payload into the fresh
degree-two residual.  This task stops before any grade-two MEMBER search.

Create only these four versioned files:

1. `search/d972_r07_a0_fresh_precision2_endpoint_signature_v1.py`;
2. `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v1.py`;
3. `.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v1.yml`;
4. `sol/luna_reply_617_r07_fresh_precision2_endpoint_signature_v1.md`.

Do not modify Task601, the frozen grade-one/grade-two sources, v220 or any
proof.  Do not run production, GHA or git.  Small serial fixtures are allowed
with cache outside the repository.

## 1. Exact parents

Pin and authenticate all of the following before semantic use:

- Task554 source state: run/attempt `33677346616/1`;
- Task595 MEMBER candidate: run/attempt `33707397894/1`;
- Task601 selected-SLP run/attempt `33717064826/1`, head
  `69e95d7fc50f04691a41417c495e27f7064f470d`, artifact name
  `task601-selected-slp-33717064826-1`;
- Task601 producer/checker SHA-256
  `4cc5d6ccb1bfdcb441b801a4826af04bbbdc9dc7f21d6f7c860d05929e64bfe9`
  and
  `8355fda531b9de41b37df811af932352f07546d6d0ec445764fedaced2595595`;
- the canonical Task601 manifest, its checker verdict, source-ancestry and
  roots digests, all physical transcript receipts, Task595 basis/remainder,
  and the sealed prepare/four-block chain.

The workflow must rerun the exact Task601 checker against the downloaded
parents and require byte equality with its uploaded verdict before invoking
the new consumer.  If Task601 run 33717064826 does not finish successfully,
the workflow remains unlaunchable and this implementation remains NOT_READY.

## 2. Complete source update and exact paths

Use the exact ordered complete root

```text
C_1 = Compose(C_<1, C_T)
```

including the sealed prior literal terms and the 3,317-root selected update.
Authenticate the canonical graph first.  Recompute the selected adjoint flow
and exact `(seed, freely-reduced actor-path) -> coefficient in F3` table; do
not trust an exported leaf table as authority.  Compare the recomputation to
the Task601 derived receipt.  Canonical source nodes and exact paths remain in
their parent receipts and are never replaced by endpoint signatures.

## 3. Endpoint gate and signature evaluation

Use the exact eleven ordered occurrence contexts from the registered
precision-two interpreter.  Before Fox coalescence, require endpoint one for
every reached compact relator in every occurrence, with at most `44*11=484`
base checks.  A failure is a rejection, never a residual.

Evaluate every distinct actor path by a freely reduced prefix trie using

```text
endpoint(prefix + next) = endpoint(prefix) * image(next)
```

in stored left-to-right word order.  Retain all eleven components, including
repeated physical slots.  Coalesce only equal pairs
`(seed, complete_11_component_signature)` and only for this current Fox
evaluation.  Preserve coefficient two as minus one and the left multiplier
side.  Emit authenticated counts `L` (nonzero exact keys), `U` (trie
prefixes), `G` (nonzero signature buckets), and require `G <= L`.

## 4. Fresh residual only

The producer may import the pinned grade-two prebuild source
`search/d972_r07_a0_first_rung_grade2_prebuild_v1.py`, SHA-256
`acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8`,
only for its already paper-audited truncated-polynomial, seed, action,
target and occurrence-first aggregation kernels.  It must not call the old
`run_member_join`, resume/closure path, per-defect pure-projector loop or
grade-two owner construction.

Cache the 44 precision-two compact seed tuples (10,644,832 dense uint8 row
bytes before metadata), then charge dense action to the `G` nonzero buckets.
Apply occurrence substitutions, left endpoint actions, inverse signs, fixed
prefixes, PB3 maps and physical aggregation in their pinned order.  Evaluate
the target independently and require all lower coordinates to vanish:

```text
8064 degree-zero + 24192 degree-one + 4 auxiliary = 32260.
```

Separately compare the selected degree-one update to the Task601 physical
replay and Task595 MEMBER equation.  Only then seal

```text
rho2 in F3^48384, exactly 12096 packed base-three bytes,
```

with support, sparse digest and packed digest.  The output marker and every
manifest must keep grade2/A0/COMMON/cofinal/fake/Ihara/verified false.

## 5. Independent checker

The checker must not import the producer, the grade-two prebuild source, or
`d972_r07_a0_c2fourier_joint_floor_v1`.  Independently implement endpoint
groups, truncated polynomials, inverse substitutions, actor action, target,
PB3 maps and occurrence-first aggregation.  Independently reconstruct the
complete exact-path/signature buckets from the accepted Task601 graph and
roots rather than trusting producer tables.  Recompute all 32,260 lower and
48,384 top coordinates and require byte equality of the sealed rho2 and all
digests.  This is the Task568 shared-helper repair; importing a differently
named wrapper around the same helper is not independence.

Add bounded fixtures for actor multiplication side/order, inverse action,
coefficient two, omission/permutation of one occurrence component, endpoint
failure, prior-root omission, leaf/signature mutation, lower-coordinate
mutation, rho2 byte mutation, parent-digest mutation and every false claim.

## 6. Resource and workflow boundary

The live algorithm may retain the Task601 selected graph, 44 seed tuples,
one acted tuple, four physical accumulators and compact path/signature tables.
It must not allocate one dense row per SLP node/path, rebuild the 1.853-GiB
joint grade-two input, or execute the old approximately 10,743-second
32,280-defect projector loop.  Set explicit time/RSS/durable caps and return
`UNKNOWN_RESOURCE`, never NONMEMBER, on exhaustion.

The workflow downloads the exact three parent runs, authenticates all source
hashes before execution, runs producer then independent checker serially on
GHA, and always uploads logs.  Successful residual artifacts are uploaded
only after the checker marker.  The workflow is not to be dispatched until
an independent Sol(max) static audit passes and the Task601 parent itself is
accepted.
