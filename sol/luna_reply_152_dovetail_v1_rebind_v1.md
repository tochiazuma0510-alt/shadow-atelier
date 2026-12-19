# Dovetail v2 worker rebind audit (2026-08-17)

## Result

The failure of GHA run `31962113025` is a real fail-closed source-binding
failure, not a reason to disable a gate.  `search/d972_dovetail_worker_v1.g`
is now the post-`0bbbedfe` implementation and its SHA-256 is

```
f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8
```

The old v2 loader expected
`323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd`,
so aborting before loading the worker was correct.  The source change is
semantic: `D972Can9` now preserves the three block coordinates as three
two-entry records (`Add`), while `D972NFTargetKey` explicitly flattens those
records only at the scalar target-key serialization boundary.  This is not a
digest-only or formatting change.

## Files rebound

The following versioned bindings were updated, with all gates retained:

| binding | old | new |
|---|---|---|
| `D972V2ExpectedV1SHA256` in `search/d972_dovetail_worker_v2.g` | `323d18de...aefd` | `f9ad3f8f...994e8` |
| v2 manifest `base_permutation_groups.source_sha256` | `323d18de...aefd` | `f9ad3f8f...994e8` |
| v2 manifest `gap_4_12_materialized_rewrites.frozen_v1_sha256` | `323d18de...aefd` | `f9ad3f8f...994e8` |
| v2 manifest `dmtcp_contract.contract_sha256` | `7cd157ae...75df` | `1044311458e44b0e7e0639e0bde2e39ad546946b74f09aa85d4dca471085fac1` |
| v3 `underlying_v2_worker_sha256` | `93d54d70...f69f2` | `1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972` |
| v3 `underlying_v2_manifest_sha256` | `0f907764...963f` | `c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace` |
| v3 `worker_v2_contract_sha256` | `7cd157ae...75df` | `1044311458e44b0e7e0639e0bde2e39ad546946b74f09aa85d4dca471085fac1` |
| v3 `dmtcp_contract.contract_sha256` | `8e597b10...4acc` | `ad7a579a133fb1947657da02890dc770b790f98ccd5b409839844c81e1f57445` |

The complete file hashes after the rebind are:

```
search/d972_dovetail_worker_v1.g       f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8
search/d972_dovetail_worker_v2.g       1760a78c82aeb63c4a67df608a91d3deff3c99aaeb3ed66aba38ac32a5f26972
search/d972_dovetail_manifest_v2.json  c6ee557fab7a63f05759aa24451fe4726ae822cb67ffdf783ab77473b6533ace
```

The v3 manifest's contract digest was recomputed over its canonical JSON body;
the v2 contract digest was likewise recomputed over the canonical body after
changing both source/frozen worker fields.  No old v1 receipt or historical
manifest was rewritten.

## Checks

Python-only checks passed; no local GAP process was started:

```
python -m py_compile search/d972_dovetail_producer_v2.py search/check_d972_dovetail_v2.py search/d972_dovetail_sharded_v3.py search/check_d972_dovetail_sharded_v3.py
python search/d972_dovetail_producer_v2.py --self-test
python search/check_d972_dovetail_v2.py --self-test
python search/check_d972_dovetail_sharded_v3.py --self-test
```

Observed: producer self-test `PASS`; v2 checker self-test `PASS` with 11
negative cases; v3 checker self-test `PASS` (including suffix/gap/overlap,
missing/duplicate, and tamper gates).  Both manifest contract hashes recompute
exactly, and both v3 underlying-file bindings equal the files on disk.

This is an implementation/rebinding report only.  No commit, push, workflow
dispatch, workflow-YAML edit, or GAP computation was performed by Luna.
