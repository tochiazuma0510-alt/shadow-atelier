# Luna reply 295 - task192 checkpoint resume transport v1

Only the commissioned driver and this reply were created. The existing ZIP,
manifest, producer, checker, serial driver, workflow, and mathematical engine
were not changed. No Python, GAP, GHA, network, or git command was executed.

## Static identity

```text
driver  14718  cd7b881c1e89a412eff7a4dbbb08642960f7e9faa72313fdeb6366295a377217
reply   self-referential bytes/SHA intentionally omitted (CV-10)
```

The driver's path/schema/version identity is
`search/d972_r07_normalized_exact_common_word_cached_resume_gha_driver_v1.g`,
`d972-r07-normalized-exact-cached-colgen/resume-transport/v1`, and
`task295-v1`. It intentionally has no embedded raw self-SHA. The parent can
bind its external SHA above together with the eventual commit SHA.

## Immutable pins

All five current byte/SHA pairs were recomputed read-only and matched:

```text
checkpoint ZIP
  5001811  f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566
manifest
  1328     6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302
producer
  193704   f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37
checker
  154009   dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10
task192 serial driver v3
  11548    2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d
```

The GAP driver pins each with `StringFile` plus `HexSHA256`. Producer and
checker source bytes, including their internal transitive pins, remain
untouched.

Read-only central-directory inspection found exactly one ZIP member:

```text
d972_r07_normalized_exact_common_word_cached_v3.json.checkpoint.json
raw bytes  86368039
raw sha256 c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab
```

## Guarded extraction

The generated `set -euo pipefail` shell uses only Python standard-library
`hashlib`, `json`, `zipfile`, `pathlib`, and `sys`; it imports no repository
source.
Before an exclusive `xb` write it requires:

1. fixed ZIP, manifest, and destination paths with no absolute or `..` parts;
2. the ZIP and manifest byte/SHA identities above;
3. literal equality of the complete manifest object, including schema, source
   run `33149728601`, head `7dd85c94c01e35e090917f9d11f9a7252a260523`,
   artifact `9681838782`, source receipt terminal, progress
   `3145728/2896/0`, ZIP/member/raw identities, and six false claims;
4. a one-element namelist literally equal to the specified member, a
   non-directory one-part member path, and raw member size `86368039`;
5. decompressed raw SHA-256 equality and a second equality check after writing;
6. an absent fixed destination, with a race-safe exclusive create.

The extracted input is only:

```text
ci/resume/task192_run33149728601_checkpoint.json
```

It is never copied to `ci/out`. Existing destinations are stale STOPs. The
exact extraction marker, including member, bytes, and SHA, must occur once in
the producer log both before and after producer execution.

## Serial resume command and fresh paths

The exact producer command assembled by the driver is:

```text
python3 -u -B search/d972_r07_normalized_exact_common_word_cached_v3.py --mode PRODUCTION --output ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json --resume ci/resume/task192_run33149728601_checkpoint.json --seconds 19800 --boundary-pairs 8000000 --fibre-scans 80000000 --candidate-words 2000000 --retained-columns 250000 --checkpoint-bytes 4000000000 --rss-bytes 5700000000 --oracle-rounds 1
```

It is followed unconditionally and serially by:

```text
python3 -u -B crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json
```

Fresh/stale-rejected paths are:

```text
ci/resume/task192_run33149728601_checkpoint.json
ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json
ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.json.checkpoint.json
ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.producer.log
ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.checker.log
ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.sh
ci/out/d972_r07_normalized_exact_common_word_cached_resume_v1.ok
```

## Terminal and sidecar contract

The producer and checker prefixes must each occur exactly once. Their extracted
terminals must be exactly equal. The accepted grammar is copied from the pinned
task192 v3 PRODUCTION driver:

- exact `R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_COMMON_WORD`;
- `UNKNOWN_RESOURCE` only for the registered phase/cap pairs:
  task175 reconstruction/fine deletion/Q0 discovery/A_L scan/L closure/typed
  singleton/Q0 shortlex with wall or RSS; resume rebuild with boundary pairs,
  fibre scans, candidate words, retained columns, global roster, or oracle
  rounds; coarse inverse build; positive boundary correlation; rank increase;
  positive correction candidate; weighted eleven-occurrence/support-fibre;
  weighted global prefix; checkpoint serialization; positive global fallback;
  or positive correction dovetail, followed by numeric value and limit;
- `UNKNOWN_INPUT` only for `module_not_uniquely_pinned`, `module_missing`,
  `module_pin`, `module_loader`, `missing`, `pin`, `task175:not_READY`,
  `resume:input_identity`, `resume:target`, `resume:normalized_semantics`, or
  `resume:monitor_limits`, with the registered optional detail suffix.

After the independent checker passes, a second standard-library shell helper
checks the receipt/sidecar relation:

- COMMON must omit `checkpoint` and the fresh sidecar must not exist;
- UNKNOWN_RESOURCE must contain exactly a path/bytes/SHA reference to the
  fresh sidecar, whose bytes and SHA are replayed;
- UNKNOWN_INPUT may omit the sidecar, but any reference must be exact and an
  unreferenced sidecar is rejected.

That helper emits one typed sidecar marker. The driver finally requires
nonempty receipt/logs and writes one exact nonempty sentinel.

## Boundary and status

The transported checkpoint is not treated as a positive or negative result.
The existing producer performs its rank-zero replay firewall and the existing
checker independently replays the checkpoint contract. Only COMMON plus the
independent checker marker can be an A0 positive-terminal candidate;
UNKNOWN_RESOURCE is only a new checkpoint prefix.

```text
TRANSPORT DRIVER:       IMPLEMENTED STATICALLY
ZIP/MANIFEST MUTATION:  NONE
WORKFLOW CHANGE:        NONE
EXECUTION:              UNEXECUTED
FAKE / IHARA:           FALSE / NOT DECLARED
```

`TASK295_R07_TASK192_CHECKPOINT_RESUME_TRANSPORT_V1_UNEXECUTED`
