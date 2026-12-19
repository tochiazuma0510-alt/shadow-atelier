# Luna Task623: fresh precision-two endpoint-signature consumer v2

Role: Luna implementation.  Build the narrow v470--v471 consumer which turns
an independently accepted packed Task601 selected-SLP payload into the fresh
degree-two residual.  This task stops before every grade-two MEMBER search.
It supersedes the unlaunchable Task617 v1 pins; do not edit or launch Task617.

Create only these four versioned files:

1. `search/d972_r07_a0_fresh_precision2_endpoint_signature_v2.py`;
2. `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v2.py`;
3. `.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v2.yml`;
4. `sol/luna_reply_623_r07_fresh_precision2_endpoint_signature_v2.md`.

Do not modify Task601, frozen grade-one/grade-two sources, v220, proofs, or
other files.  Do not run production, GHA, or git.  Small serial fixtures may
use cache outside the repository.  The workflow must remain undispatched
until root records a successful Task601 parent and a later Sol(max) static
release audit passes.

## 1. Exact paper and executable parents

Authenticate before semantic use:

- v470: 8,731 bytes, SHA-256
  `b56aa15ee87b4831cc999525233cfadbe8e62cd25c0503c0c98fce3106fb2b7a`;
- Task611 audit: 9,580 bytes, SHA-256
  `4212afae131eda13c8d1199bd2a41ad2b232957fd8de2d565fbfe24e34fccd92`;
- v471: 8,819 bytes, SHA-256
  `38d271514baf838953b6003f954be60c689771f0fd1c9fec14de1dfc55daf99f`;
- Task613 audit: 9,923 bytes, SHA-256
  `04acf864fd2fd95c13880510feb5087588f3f3970418f47ed44614f5bc74f75b`;
- Task622 final Task601 audit: 8,106 bytes, SHA-256
  `4eaf1f92f4ef1fdd0a7f3289175d7c8b97c5ac85714b0b368d4aa66a20f151e0`;
- Task554 source state run/attempt `33677346616/1`;
- Task595 MEMBER candidate run/attempt `33707397894/1`;
- packed Task601 run/attempt `33723160379/1`, expected head
  `6e0f0488e0698713317cb4f9d18a7de5e81a2316`, expected artifact name
  `task601-selected-slp-33723160379-1`;
- packed Task601 producer SHA-256
  `cfd581f8a71176f9252555a94028a8482ede862ee3430098270109e52fa0d3ff`;
- packed Task601 checker SHA-256
  `09ee815345e9ad2cfd80799a5bf7daf4446cda0eb3d8bc79bd7b3d9c61fa86c8`;
- permitted arithmetic-kernel source
  `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py`, 145,917 bytes,
  SHA-256
  `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8`.

The workflow must first require that the Task601 run and selected-payload
artifact exist and succeeded.  It must rerun the exact pinned Task601 checker
against its exact Task554/Task595 parents and require byte equality with the
uploaded verdict.  It must then bind the Task601 canonical manifest,
source-ancestry digest, complete-root digest, literal-leaf receipt, all
physical transcript receipts, and Task595 basis/remainder receipts.  Do not
hard-code values which are not available until the parent terminates: derive
them from the authenticated canonical manifest, echo them into the new
manifest, and require independent equality in the new checker.  If any parent
is absent, unsuccessful, noncanonical, or mismatched, stop NOT_READY/FAIL;
never emit a residual.

## 2. Complete exact source and leaf reconstruction

Use the exact ordered complete root

```text
C_1 = Compose(C_<1, C_T)
```

including sealed prior literal terms and the 3,317-root selected update.
Authenticate the canonical graph first.  Independently reconstruct from it
the exact

```text
(seed, freely-reduced actor-path) -> coefficient in F3
```

table, compare it byte-for-byte with the Task601 compact leaf receipt, and
retain the canonical graph as source authority.  The leaf receipt is a
derived evaluator only; current cancellation must not prune graph edges.

## 3. Endpoint-signature evaluation

Use the exact eleven ordered occurrence contexts from the registered
precision-two interpreter.  Directly require endpoint one for every reached
compact relator in every occurrence (at most `44*11=484` base checks) before
Fox coalescence.  Evaluate distinct freely reduced actor paths by a prefix
trie in stored left-to-right order,

```text
endpoint(prefix + next) = endpoint(prefix) * image(next).
```

Keep all eleven signature components, including repeated physical slots.
Only after exact-path reconstruction and endpoint gates may equal
`(seed, complete_11_component_signature)` pairs be coalesced for this current
evaluation.  Preserve coefficient `2=-1`, left multiplier side, occurrence
order, fixed prefixes, tag signs, PB3 maps, and physical aggregation order.
Emit authenticated counts `L` (nonzero exact keys), `U` (trie prefixes), and
`G` (nonzero signature buckets), and require `G <= L`.

## 4. Fresh residual, not a grade decision

The producer may import only the already paper-audited truncated-polynomial,
seed, action, target, and occurrence-first aggregation kernels from the pinned
Task565 source.  It must not call its old `run_member_join`, resume/closure
path, pure-projector loop, or grade-two owner construction.

Cache the 44 precision-two compact seed tuples (10,644,832 dense `uint8` row
bytes before metadata), then charge dense action to the `G` nonzero buckets.
Evaluate the complete source and target independently.  Require all

```text
8064 degree-zero + 24192 degree-one + 4 auxiliary = 32260
```

lower coordinates to vanish.  Separately compare the selected degree-one
update to the accepted Task601 physical replay and exact Task595 MEMBER
equation.  Only then seal

```text
rho2 in F3^48384, exactly 12096 packed base-three bytes,
```

with support, sparse digest, packed digest, target digest, and every parent
receipt.  All grade2/A0/COMMON/cofinal/fake/Ihara/verified flags remain false.

## 5. Independent checker and fixtures

The checker must not import the producer, Task565, or
`d972_r07_a0_c2fourier_joint_floor_v1`.  Independently implement endpoint
groups, substitutions, truncated polynomials, inverse/negative action,
target, PB3 maps, occurrence-first aggregation, graph traversal, exact-path
leaf derivation, and signatures.  Recompute all 32,260 lower and 48,384 top
coordinates and require byte equality of rho2 and every digest.

Add bounded real-path fixtures for multiplication side/order, inverse action,
coefficient two, omission/permutation of an occurrence component, endpoint
failure, prior-root omission, leaf/signature mutation, lower mutation, rho2
mutation, parent-digest mutation, and each false claim.  Dictionary-only
comparators do not count as semantic fixtures.

## 6. Resource/workflow boundary and report

The live algorithm may retain the selected graph, 44 seed tuples, one acted
tuple, four physical accumulators, and compact path/signature tables.  It may
not allocate one dense row per graph node/path, rebuild the 1.853-GiB joint
grade-two input, or execute the old approximately 10,743-second projector
loop.  State explicit wall/RSS/durable caps; exhaustion is
`UNKNOWN_RESOURCE`, never NONMEMBER.

The workflow downloads and authenticates the three exact parent runs, runs
producer then independent checker serially, uploads logs always, and uploads
the residual only after the checker marker.  Put an inert versioned fire
marker in the workflow; root will arm it only after the parent and static
audit pass.  Report exact source identities, fixture commands/results, file
bytes/SHA-256, resource design, remaining gates, and `verified=false`.

