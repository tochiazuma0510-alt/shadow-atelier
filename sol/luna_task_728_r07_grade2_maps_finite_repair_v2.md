# Luna Task728 - grade-two forward/adjoint maps v2 finite repair

## 0. Scope

Repair exactly Task719 F719-1 through F719-4. Do not redesign sparse map
arithmetic, run the actual 40-table build, run GHA, or perform git.

Read in full:

- `sol/sol_reply_719_audit_r07_task712_grade2_maps_v1.md`
- `sol/luna_reply_712_r07_grade2_forward_adjoint_maps_v1.md`
- `search/d972_r07_grade2_forward_adjoint_maps_v1.py`
- `search/check_d972_r07_grade2_forward_adjoint_maps_v1.py`

Create without overwriting v1:

- `search/d972_r07_grade2_forward_adjoint_maps_v2.py`
- `search/check_d972_r07_grade2_forward_adjoint_maps_v2.py`
- `sol/luna_reply_728_r07_grade2_maps_finite_repair_v2.md`

## 1. Immutable producer binding

Build the versioned producer v2 first. In checker v2, pin its exact repository
path, bytes/LF if useful, and literal SHA-256. Before artifact parsing, hash the
actual producer-v2 bytes and require that literal. Require the artifact
manifest's `producer_sha256` to equal the same literal. Add a live changed-byte
path and wrong-literal rejection fixture. Do not import or execute the producer.

## 2. Actual actor/prefix fixture coverage

Preserve the generic sparse fixtures, but do not call them coverage of the
production actor and prefix compilers. In both producer and checker selftests:

1. drive actual production actor record generation for at least one full
   character through both inverse pairs `(x,x^-1)` and `(y,y^-1)`;
2. canonicalize those records with the actual duplicate/range/sort path and
   run the same inverse/application checks used by actual mode for all 36,288
   source coordinates of that character;
3. drive at least one genuinely nonidentity g760 prefix occurrence through the
   production aggregation record generator, canonicalizer and sparse
   application/parser-relevant path;
4. report `both_inverse_pairs=true` and `nontrivial_prefix=true` only after
   those production branches complete.

This bounded one-character coverage is allowed locally. Do not build/write the
actual 40-table artifact.

## 3. Strict nested integer types

In checker v2, recursively and explicitly require every integer leaf in fixed
dimensions, coordinate orders, occurrence triples, table descriptors, actor,
character, counts and indices to satisfy `is_int` (bool forbidden). Require the
exact table-receipt key set before values. Add live mutations at least for
`actor=1 -> true`, `character=0 -> false`, one occurrence coordinate, and one
dimension/order coordinate. Each must pass through the production manifest or
table validator and reject without relying on a hash collision.

## 4. Safe checker output

Before any success write, resolve artifact and output paths and require:

- output does not already exist;
- output is outside the authenticated artifact directory;
- output is outside the repository and its descendants;
- its parent is an existing or safely creatable external directory, with no
  symlink/reparse traversal under the same safe-root discipline.

Then retain same-directory temporary file, flush/fsync, atomic replace and
readback. Add live existing-file, artifact-descendant and repository-descendant
rejection fixtures. Do not delete or overwrite fixture files.

## 5. Preserve the accepted core

Preserve exact dimensions/orders, six coupled monomials, all 40 tables, sparse
entry orientation, duplicate cancellation, full producer/checker table
comparison, mechanical transposes, all-character actual inverse identities,
occurrence-first aggregation, independent checker arithmetic/import boundary,
canonical EOF/receipts, no dense matrix, mutually exclusive CLIs, and all false
downstream claims.

Run only py_compile and both bounded selftests. Report exact files, bytes/LF/
final-LF/SHA-256, v2/v1 diff scope, live production branches/counters, mutation
counts, `ACTUAL_MAP_BUILD=DEFERRED_TO_GHA`, `GRADE2_DECISION=NOT_RUN`, and
`verified=false`.
