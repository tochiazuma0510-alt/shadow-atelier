# Sol(max) Task719 — Task712 grade-two forward/adjoint maps v1 release audit

## Verdict

`FAIL_GRADE2_MAPS_V1`

`SAFE_TO_DISPATCH_GHA=no`

The underlying sparse-map design is coherent and the two bounded selftests pass, but four finite release blockers remain. In particular, the independent checker does not bind the audited producer bytes, its bool-as-int rejection is incomplete, its advertised inverse fixtures do not exercise the two production actor inverse pairs, and its output path can mutate or overwrite authenticated/user state. These are bounded repairs; no redesign of the grade-two mathematics is requested.

## Audited files

The parent receipts reproduce exactly:

| file | bytes | LF | final LF | SHA-256 |
|---|---:|---:|---|---|
| `search/d972_r07_grade2_forward_adjoint_maps_v1.py` | 42,763 | 928 | yes | `944ab92b4142ee58c24b6f570081e7a0785c0997a5a5bbf9c6b6dd126a6b77c3` |
| `search/check_d972_r07_grade2_forward_adjoint_maps_v1.py` | 40,753 | 806 | yes | `373c7fcc47faabc6957a7713c51cf4edeef0224c60269350e65e27d5c0aab5df` |

I read every Task719 input in full. I did not edit either implementation.

## Findings

### F719-1 — blocker: checker does not pin the accepted producer

The producer correctly writes its own byte digest into `manifest["producer_sha256"]` at producer line 745. The checker, however, has no literal for the accepted producer SHA and never hashes the producer file. `check_artifact` merely copies the untrusted manifest value into the checker result at checker line 658. The only occurrences before that are the manifest key declaration; there is no equality to `944ab92...b77c3`.

Therefore a coordinated change of producer bytes plus its recomputed `producer_sha256` is accepted whenever the changed producer emits tables still matching the checker-local reconstruction. This violates Task719 §4's explicit immutable-source requirement even though table arithmetic remains independently compared.

Finite repair: add the exact producer path and literal SHA-256, hash its bytes before artifact parsing, require equality, and require the manifest field to equal that same literal. Add a live changed-bytes/SHA rejection fixture.

### F719-2 — blocker: claimed two inverse-pair fixtures are not production actor fixtures

The actual inverse proof is structurally appropriate: producer lines 681–685 and checker lines 631–635 test `T(a,x)` against `T(a,x^-1)` and `T(a,y)` against `T(a,y^-1)` for every character and every one of the 36,288 source coordinates.

The bounded fixtures do something different. Producer lines 827–857 and checker lines 706–739 create two arbitrary 12-coordinate permutation tables, derive each table's transpose, and pass the forward table together with its own transpose to `verify_inverse` / `check_inverse`. Neither fixture invokes `iter_actor_raw` / `actor_records`, and neither constructs the `x,x^-1` or `y,y^-1` production pair. Nevertheless both return `"both_inverse_pairs": true`. The nontrivial-prefix fixture likewise only checks that a prefix receipt has positive `nonidentity_count`; it does not carry the prefix through `iter_aggregation_raw` / `aggregation_records`.

Thus the selftests do reach the generic sparse reducer, parser, application, transpose and inverse kernels, but they do not cover the production actor/prefix compilers as Task719 §5 requires. A reversal or actor/prefix translation bug shared by the unchecked production branch would remain green.

Finite repair: use bounded selected source coordinates from both actual actor inverse pairs and at least one nonidentity-prefix occurrence, feed their production-generated records through the same canonical compiler/application/inverse checks, and report the claim only after those branches execute. Full table construction is unnecessary.

### F719-3 — blocker: bool-as-int mutations survive nested fixed metadata gates

The checker defines `is_int` correctly and applies it to several top-level counts. But many fixed integer-bearing structures are accepted with ordinary Python equality. For example:

- table descriptor checks at checker lines 615–617 accept `actor=true` where the expected actor is `1`, and `character=false` where the expected character is `0`;
- `coordinate_order`, `occurrence_triples`, and nested `dimensions` are compared as whole Python structures at lines 572 and 587–594, so booleans can equal `0` or `1` in those positions;
- table receipt key sets are not exact, and descriptor fields are not given explicit strict integer checks.

Consequently the claimed bool-as-int rejection is not complete. This is an authenticated-metadata type ambiguity, not a stylistic issue.

Finite repair: strictly validate every integer leaf of the fixed dimension/order/occurrence and table-descriptor records with `is_int`, require exact table-receipt keys, and add mutations at `actor=1`, `character=0`, and an occurrence/dimension coordinate.

### F719-4 — blocker: checker output is not safely separated and overwrites

Producer `emit` is appropriately fail-closed: it resolves the destination, forbids the repository and descendants, requires the final directory not to exist, builds in a sibling temporary directory, and atomically renames it (producer lines 763–805).

Checker `atomic_output` at lines 680–694 instead creates parent directories and calls `os.replace` without requiring a fresh output. It also does not forbid `--output` inside the authenticated artifact directory. Since roster authentication happens before output, `--check ARTIFACT --output ARTIFACT/new.json` can return PASS and then mutate the very artifact just authenticated; an existing unrelated file is silently overwritten.

Finite repair: resolve and require a fresh output outside the checked artifact tree (and outside protected repository paths if that is the intended lane), then retain the existing same-directory temporary-file/fsync/replace write. Add live overwrite and artifact-descendant rejection fixtures.

## Positive structural audit

Subject to those blockers, the core implementation follows the frozen contract:

- dimensions are `V_a=36,288` and `P=48,384`; source order is six tags × two components × six coupled monomials × 504 PSL positions;
- `map_specs` gives exactly 16 actor forwards, 4 aggregation forwards, and their 20 mechanically transposed adjoints, for 40 table files;
- sparse entries consistently mean `(source,destination,c)`; both implementations combine duplicate pairs modulo 3, delete zero sums, range-check, and sort canonically;
- actor records agree with the audited pure-grade-two `associated_degree2_actor`: the source character contributes its scalar, and the PSL coordinate moves by the registered left map without acting on an aggregated physical row;
- aggregation uses the exact six triples and exact g760-derived shifts, processes tag occurrences before physical coordinates, preserves the six-monomial owner, and agrees with the pure-degree-two specialization of `aggregate_precision2`;
- the primitive map direction is compatible with v474: a stored forward sends a basis source to the recorded destination, transpose swaps the coordinates, and a right-extended dual word applies the corresponding `T_adj(a,t)` without changing the stored word order;
- canonical JSONL parsing checks every entry, strict ordering/no duplicate, body and full digests/counts, an EOF record, and absence of trailing bytes;
- the checker imports no producer, Task565 module/checker, or shared executable arithmetic and reconstructs all 40 expected tables locally;
- no dense `36,288²` or `48,384×36,288` matrix is built. Duplicate collection uses a dictionary and sorting, context is constructed once, and the retained sparse forward tables are linear-size. I found no obvious performance blocker that makes the GHA build vacuous;
- downstream claim flags and grade-two decision remain false, and the producer/checker CLIs are mutually exclusive at their top level.

The checker-local table reconstruction means ordinary coordinated table/receipt digest mutations do not bypass arithmetic comparison. F719-1 is specifically the missing immutable producer-source identity required by the release contract.

## Bounded commands and results

Executed only:

```text
python -B -m py_compile search/d972_r07_grade2_forward_adjoint_maps_v1.py search/check_d972_r07_grade2_forward_adjoint_maps_v1.py
python -B search/d972_r07_grade2_forward_adjoint_maps_v1.py --selftest
python -B search/check_d972_r07_grade2_forward_adjoint_maps_v1.py --selftest
```

Results:

```text
py_compile: PASS
producer selftest: PASS, fixture_rejection_count=2
checker selftest: PASS, fixture_rejection_count=2
```

Both rejections are truncation and trailing-data cases. These green results do not close F719-1 through F719-4, and the inverse/prefix coverage labels are overstated for the reasons above. No actual `--emit` or `--check` artifact run was performed.

## Boundary

```text
SAFE_TO_DISPATCH_GHA=no
ACTUAL_MAP_BUILD=DEFERRED_TO_GHA
GRADE2_DECISION=NOT_RUN
verified=false
```

The final reply byte/LF/final-LF/SHA-256 receipt is supplied externally after sealing because embedding its own digest would change its preimage.

`TASK719_R07_TASK712_GRADE2_MAPS_V1_AUDIT_FAIL`
