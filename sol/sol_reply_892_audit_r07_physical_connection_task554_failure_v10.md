# Sol Task892 narrow release audit: physical-connection v10 Task554 failure authority

## Ruling

**PASS.  The paired producer-v6/checker-v7 repair is accepted, and exactly
one `[task891-physical-connection-v10]` marker may be fired on
`sol/r07-explicit-lift-20260825`.**

I audited only the five commissioned gates.  I used source inspection,
public run/job metadata, exact extracted workflow checks, bounded selftests,
and temporary canonical mutation fixtures.  I did not implement, use Git or
GHA, download production artifacts, or run the large production path.

| Gate | Result | Exact evidence |
|---|---|---|
| **1. Task554 completed/failure authority** | **PASS** | Both public executables hard-code `TASK554_CONCLUSION = "failure"` and validate all five frozen artifacts by exact dictionary equality, including repository, run `33677346616`, attempt `1`, head `22c6dddb43d107c05e65f53ad898823ae8ebe276`, artifact id/name/bytes/digest/expiry, `run_status=completed`, and `run_conclusion=failure`.  The frozen ids are `9865061266`, `9865238399`, `9865242284`, `9865193269`, and `9865239848`.  There is no conclusion CLI/input or `ANY` path.  For each executable, canonically reserialized mutations of every one of the five conclusions to `success`, `cancelled`, or `ANY_COMPLETED`, plus omitted and renamed conclusion fields, rejected.  A coherent replacement by an arbitrary failed run/head also rejected. |
| **2. Other authority typing** | **PASS** | Producer and checker still require the semantic checker and Task712 exact frozen artifact tuples with `completed/success`; both reject conclusion/status flips.  At the workflow boundary, all seven canonical-P1 fields remain fixed and equality-guarded before launch; its run/artifact records are internally linked and both executables require `completed/success`.  Public metadata independently gives semantic `33819301663/1`, Task712 `33814194630/1`, and P1 `33851744070/1` as the exact registered heads and `completed/success`.  Only optional resume uses `ANY_COMPLETED`, after the unchanged all-or-none fields, exact run identity, repository-scoped artifact tuple, numeric repository-id predicates, and downstream checkpoint authentication. |
| **3. Executable semantic diffs and frozen production baseline** | **PASS** | Producer v5->v6 has no added/removed top-level definition: 42/45 definitions are AST-identical; only `validate_launch`, executable-receipt plumbing, and bounded `selftest` change, alongside v6 schema constants and the Task554 failure constant.  Checker v6->v7 likewise has no added/removed definition: 65/69 are AST-identical; only `validate_launch`, file-roster plumbing, the benchmark's temporary-prefix label, and `selftest` change.  Thus checker-v6's already repaired production path is the baseline: `PhysicalSourceAdapter`, `MappedStore`, `check_candidate`, complete-map comparison, packed lower-first replay, and positioned O(B) reads are unchanged.  The existing complete-map assertion remains; its redundant emitted counter is replaced by named authority-mutation receipts.  Repository-id checks, artifact identities, source ancestry, resume/candidate boundary, and the measured `330m` command / `360m` job caps remain intact. |
| **4. Workflow v9->v10** | **PASS** | The v9 and v10 authority environment and complete query shell are byte-for-value equal: source is still queried as `failure`, semantic/Task712/P1 as `success`, and resume as `ANY_COMPLETED`; both artifact branches retain `repository_id==1312092366` and `head_repository_id==1312092366`.  The remaining diff is version/marker/upload labels, v6 launch/checkpoint/connection schema plumbing, and replacement of the old executable-envelope pins/commands by exactly producer v6 and checker v7 with the receipts below.  The sole new marker occurs once.  Safe YAML parsing found one job and seven run scalars; Git Bash `bash -n` passed all seven, both Python heredocs compiled, and the exact immutable preflight passed all ten unique pinned files.  Both executable selftests passed.  Independent canonical fixtures added 32 rejecting authority mutations per executable, including all commissioned conclusion cases. |
| **5. Non-circular interpretation** | **PASS** | Public metadata confirms source workflow `33677346616/1` is `completed/failure`.  Its artifact-producing jobs `paired lower presentation and four packets` and `character block 0` through `3` are each `completed/success`; only the later `joint lower-first physical fibre` job is `completed/failure`.  Public metadata also confirms failed v9 run `33873651024/1`, job `101025325091`: steps 1--16 succeeded, producer step 17 failed, and the checker/final publication were skipped, matching the commissioned `launch_task554:identity` failure fact.  V10 therefore does not treat the word `failure` as evidence of artifact correctness: it additionally requires immutable artifact identities, successful producing jobs as historical provenance, and the separately pinned successful semantic checker. |

## Exact receipts

All six files below are BOM-free, CR-free, final-LF terminated, and match the
stated byte/LF/SHA-256 receipts.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_canonical_p1_physical_connection_v5.py` | 68162 | 689 | `26fee30c0f7934c7da85751ecff3c2e8f3d087a4ac8f338d1592f0290de10330` |
| `search/d972_r07_canonical_p1_physical_connection_v6.py` | 68202 | 690 | `6c450c2d82f7ad5795d9188e2912a4587882ae3fb9351217f33393c96f75526a` |
| `search/check_d972_r07_canonical_p1_physical_connection_v6.py` | 98787 | 1735 | `c2f82d7fb68d765d585d3feda2e093f1b1b1d09a04d9a66c9f56239b5c895422` |
| `search/check_d972_r07_canonical_p1_physical_connection_v7.py` | 100990 | 1768 | `b5b210f6063a8fed6172417d350510eeccbafa0f60e5e676aa2732fee5e8757e` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v9.yml` | 27642 | 366 | `f9d40a246446ac2fc0375bb8dba7817504c76db9210c9de6ac1bc6a4d21cb104` |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v10.yml` | 27315 | 362 | `7c84501dc66bba6c4040ae58e48dd0da3b7c261ea46b3df3447fb384057e3788` |

This accepts the bounded implementation and authorizes root to commit/push
the v10 bundle and fire exactly one named marker.  It is not a physical
connection result or a grade-two decision.

VERDICT=PASS
IMPLEMENTATION_ACCEPTED=yes
SAFE_TO_PUSH_TRIGGER_GHA=yes
PHYSICAL_CONNECTION=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
