# Luna reply 152 — D972 k=8 relative hunt v1

## Result

I read the D972 definitions, the latest dovetail/sharded reports, and the
frozen worker path before preparing a k=8-only GHA harness.  No local GAP,
finite-group computation, workflow edit, commit, push, or dispatch was done.
The new files are:

    search/d972_k8_relative_hunt_v1.py
    search/d972_k8_relative_hunt_v1.g

The Python file is the independent planner/checker.  The GAP file is a
quote-safe `gap-run.yml` adapter.  It rejects every k other than 8, reconstructs
the five order-eight groups at runtime, delegates candidate cells to
`d972_dovetail_worker_v2.g`, and delegates every accepted cell to the frozen
literal `shadow-fiber` stage.  The adapter never emits global B.  A zero fibre
is only reported as an A candidate after the independent Python postcheck.

## Complete finite universe

The universe is the complete order-eight SmallGroups universe, not a selected
solvable subfamily:

| H | SmallGroups(8, id) | |Aut(H)| | marked outer radices |
|---|---:|---:|---|
| `C8` | 1 | 4 | `4^2 * 8^158 * 8^2` |
| `C4xC2` | 2 | 8 | `8^2 * 8^158 * 8^2` |
| `C2^3` | 3 | 168 | `168^2 * 8^158 * 8^2` |
| `D8` | 4 | 8 | `8^2 * 8^158 * 8^2` |
| `Q8` | 5 | 24 | `24^2 * 8^158 * 8^2` |

The five groups are checked by order and `IdGroup`; the independent Python
checker also constructs their multiplication tables and brute-force checks
all table automorphisms.  The expected Aut counts are therefore not trusted
from a GAP `AutomorphismGroup` shortcut.  The table SHA-256 values in the
planner are:

    C8     004b96203a652f6f1c232af0a48e43cdcb63f8f1e3333bdbda5b3feeb86635f1
    C4xC2  2a8646b71db7184e8d7fd51f253b575d1f3277e2ff71906f7ae65b3fbf9230e2
    C2^3   5f06920a637e6ce9d2724848f499b72dc80d4b862d0dcd03841382aa487e8031
    D8     1f105821c2196f71db6a6a5061d21f0569e9fd3eac4613ea57833efb90e97b95
    Q8     6d99ad3b47ef7c2198fa93496c5243f5d3f9ae32a7c3556c161041eb7bb0cbc1

For each fixed H, the complete marked-over-
`Q0 = PB3/M` cell is exactly

    Aut(H)^2 × H^158 × H^2.

The first factor enumerates the two quotient-generator actions, the second
factor enumerates the defect at each of the 158 pinned relators, and the last
factor enumerates both marked lift labels.  The worker's exact embedding gate,
factor kernel order, braid relation, marked generation, and pure-kernel order
then discard non-extensions.  No `NormalSubgroups` or `IsomorphismGroups`
shortcut is used by the adapter.

The exact cell sizes are:

| H | exact cursor count |
|---|---:|
| `C8` | 49947976805055875702105555676690660891977570282639538413746511354005947821116249921924897649015871538557230897942505966327167610868612564900642816 |
| `C4xC2` | 199791907220223502808422222706762643567910281130558153654986045416023791284464999687699590596063486154228923591770023865308670443474450259602571264 |
| `C2^3` | 88108231084118564738514200213682325813448433978576145761848846028466491956449064862275519452863997394014955303970580524601123665572232564484733927424 |
| `D8` | 199791907220223502808422222706762643567910281130558153654986045416023791284464999687699590596063486154228923591770023865308670443474450259602571264 |
| `Q8` | 1798127164982011525275800004360863792111192530175023382894874408744214121560184997189296315364571375388060312325930214787778033991270052336423141376 |

These are planning cardinalities, not completed computation claims.  They
show why the older k>=3 dovetail must not silently be called a k=8 result:
the k=8 universe is finite and exact, but its raw cursor space is enormous.

## Input and target binding

The adapter binds the existing lossless source
`search/certs/d972_b4_p2_magnus_input_v2_20260816.json`:

    file SHA-256       c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
    158-relator SHA    12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e
    sorted 972-key SHA 9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62

The first line above is intentionally checked again below because the
human-readable line must not be used as the byte binding:

    `c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9`

The GAP adapter sorts the 972 target keys before writing tasks, matching the
worker's sorted joined-LF digest gate.  This fixes the source JSON's original
non-sorted order without changing the source artifact.

## Sharding and exact fibre gate

The default logical plan uses 64 balanced shards per fixed H.  Each plan binds
`h_index`, `Aut(H)` count, exact `flat_start/flat_stop`, and the cursor

    (aut_pair_index, defect_index, lift_pair_index)

with lift index fastest, then 158-relator defect index, then the automorphism
pair.  The planner independently checks that the 64 half-open intervals have
no gap or overlap and cover the entire H cell.  It has no k≤7 branch.

For each cursor the GAP adapter writes a task for the frozen worker's
`candidate` mode.  If and only if that cell is an accepted marked extension,
it immediately runs `shadow-fiber`.  The latter must report all of:

    target_count = 972
    target_key_count = 972
    exact_972_fibers = true
    isolated = true
    all_shadows_settled = true

The Python postcheck independently verifies those fields, contiguous shard
coverage, target digest, and artifact paths.  A shard with a zero target fibre
is `A_TERMINAL_ELIGIBLE` only when the producer and this postcheck agree and
the shadow is isolated.  A complete shard with no zero is
`UNKNOWN_SHARD_EXHAUSTED_NO_A`; it is not B evidence in the global sense.
Partial, timeout, missing-artifact, or non-isolated results are UNKNOWN.

## Quote-safe dispatch recipes (not dispatched)

First run the adapter-only GAP gate:

    gh workflow run gap-run.yml --ref <commit-sha> -f script=search/d972_k8_relative_hunt_v1.g -f preamble='D972_K8_SELFTEST:=true;;' -f out_dir=ci/out -f timeout_min=10 -f with_pquot_packages=true

Then one logical shard, for example C8 shard 0 of 64:

    gh workflow run gap-run.yml --ref <commit-sha> -f script=search/d972_k8_relative_hunt_v1.g -f preamble='K8_GROUP:="C8";;K8_SHARD_COUNT:=64;;K8_SHARD_INDEX:=0;;K8_OUTPUT:="ci/out/d972_k8_C8_s000.json";;' -f out_dir=ci/out -f timeout_min=240 -f with_pquot_packages=true

The same command is used for `C4xC2`, `C2^3`, `D8`, and `Q8`, with the
corresponding group label and shard index.  Preamble values are plain ASCII
GAP assignments; there is no shell interpolation or embedded JSON.  The
generic workflow's artifact is `gap-run-out`.  After download, prepare the
matching plan and run the independent postcheck:

    python search/d972_k8_relative_hunt_v1.py --plan --group C8 --shard-count 64 --shard-index 0 --output ci/out/k8_C8_s000_plan.json
    python search/d972_k8_relative_hunt_v1.py --check ci/out/d972_k8_C8_s000.json --plan-file ci/out/k8_C8_s000_plan.json

This generic workflow has no DMTCP slice/resume facility.  Therefore the
recipe is a GHA-only bounded adapter, not a liveness theorem.  A shard that
does not finish in its 240-minute job is UNKNOWN and must not be read as A or
B.  A parent using the registered DMTCP v3 route must bind this k=8 plan to a
trusted handoff before dispatch; this adapter does not fabricate such a
handoff.

## Runtime and memory expectation

No local benchmark was run by instruction, so a precise per-cell runtime would
be fabricated.  Each accepted cell performs a finite-presentation embedding
gate (MTC/fp order), then a faithful permutation conversion and an exhaustive
972-fibre scan; the existing worker's own contract treats those calls as
opaque non-checkpointable work.  The safe operational expectation is:

* use a 240-minute GHA timeout as a slice, not as a completion estimate;
* provision at least 8 GiB RAM, with 12--16 GiB safer for an accepted
  nonabelian cell; and
* expect a raw 64-shard plan to require further bounded subshards or the
  registered DMTCP route.  A timeout/partial suffix has no mathematical
  status.

The cardinality table is exact; the wall-clock/memory statement is an
operational bound and explicitly not a measured result.

## Static checks

Executed without GAP or heavy computation:

    python -B -m py_compile search/d972_k8_relative_hunt_v1.py
    python -B search/d972_k8_relative_hunt_v1.py --self-test
      K8_RELATIVE_HUNT_SELFTEST_PASS groups=5 relators=158 targets=972
    git diff --check -- search/d972_k8_relative_hunt_v1.py search/d972_k8_relative_hunt_v1.g

Current file hashes:

    search/d972_k8_relative_hunt_v1.py
    e893d19c72830d9746e589f8ee7bd95cc02e63d67bcc247c774e352cc1515812

    search/d972_k8_relative_hunt_v1.g
    548bd24bde075311086064b5254d526e7512179f31be7756c685404476143507

No commit/push/dispatch was performed.  The parent must stage these files and
record the resulting commit SHA before any dispatch.

    FINAL:
    K8_UNIVERSE_COMPLETE_C8_C4xC2_C2^3_D8_Q8;
    K8_EXACT_MARKED_RADIX_AutSquared_times_H158_times_H2;
    K8_TARGET_FIBRE_GATE_972_SETTLEMENT_ISOLATION;
    ZERO_FIBRE_ONLY_A_TERMINAL_CANDIDATE;
    FINITE_ALLPASS_NOT_GLOBAL_B;
    K8_GHA_ONLY_NOT_DISPATCHED;
    NO_LOCAL_GAP;
    NO_COMMIT_PUSH;
