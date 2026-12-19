# Luna reply 862 -- R07 actual P1 physical connection v4

## Scope and boundary

Implemented the five narrow Task858 repair groups in the four authorized v4
outputs only. No GHA run, git operation, credential access, large artifact
download, or production P1 consumption was performed. The eventual P1 pin is
recorded as run `33851744070/1`, head
`6673eb2ea15ca6022acc2ddc5a8a204a0380172f`, artifact `9931437113`,
`task809-canonical-p1-degree2-lift-v9-33851744070-1`, archive bytes
`641518300`, digest
`sha256:6d6f2ec6eb7f1245b8e7d52645c710ecd519ae0cc442340237d1098c7fa63d5c`.
It was not consumed by the bounded tests.

## Repairs

1. The grade1 pin is the exact required
   `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` in
   the producer, checker, and workflow. Producer and checker use the v4
   launch/checkpoint schemas and one six-key source receipt:
   `node`, `instruction_sha256`, `p1_sha256`, `cache_row_sha256`,
   `predecessor`, `ancestry_sha256`. The positive fixture goes through the
   public `PhysicalSourceAdapter.bounded_fixture` path and uses ordinary JSON
   integers, including `node`.

2. Pivot stores are opened unbuffered for positioned reads. Canonical trits
   are checked at append/authenticated resume, while the three hot packed
   AXPYs retain only reusable buffers and the 81-entry scale lookup. The
   producer benchmark is the actual reduction callable; the checker benchmark
   is its independent recurrence loop. The measured final bounded run was:

   - producer: 128 offers, 8,001 reductions, 1.8256259000045247 s,
     `4382.60653509581` reductions/s, 32,469,711-reduction envelope
     `7408.76707502335` s = `123.479451` min;
   - checker: 128 offers, 8,001 reductions, 1.8194601000286639 s,
     `4397.4583448540325` reductions/s, envelope `7383.744984872116` s =
     `123.062416` min.

   With safety factor `1.25`, the combined bound is `308.177335` min, below
   the single-job producer/checker command cap `330` min and job cap `360` min,
   leaving `21.822665` min to the command cap. This is bounded-run capacity
   sizing, not a production completion claim.

3. Checker replay is lower-first: before each reduction it recomputes the
   first nonzero lower coordinate, requires the unique registered pivot and
   exact leading scalar, and rejects duplicate leads and registered remainder
   leads. It rejects non-plain JSON integers, forged P1/Task712 identities,
   non-exact five-file candidate rosters (including a sixth file), canceling
   reductions, and the forged duplicate-lead/true-rank-one rank-two fixture.
   The permanent mutation suite exercised 13 classes.

4. Task712 validation reads the complete authenticated 40-table roster,
   descriptors, dimensions, map kind, character/actor, row order, body/EOF,
   and digests. The restriction is the full
   `sum_a B_a(d2[a])` formula, rather than four first-vector checks. Both
   producer and public checker fixtures reach this gate; the bad-descriptor
   mutation changes a B table to T while retaining the rows, so it would pass
   the old spot check but fails the structural identity.

5. Resume pins are path-free and normalized. Checkpoints bind the digest of
   the actual prior checkpoint JSON head, record measured nonzero Linux RSS,
   and resume by direct cursor lookup without advancing an iterator through
   old rows. The fixture checks fresh node zero, Linux append/read visibility,
   and a byte-equal cross-directory resume through the public path.

## Verification commands and results

Commands run from the repository root:

```text
$pycachePath = Join-Path ([IO.Path]::GetTempPath()) 'd972-r07-v4-pycache-862-final'
New-Item -ItemType Directory -Force -Path $pycachePath
$env:PYTHONPYCACHEPREFIX = $pycachePath
python -m py_compile search/d972_r07_canonical_p1_physical_connection_v4.py search/check_d972_r07_canonical_p1_physical_connection_v4.py
```

Result: `external_pycache_compile=PASS`; the pycache was outside the
repository.

```text
python -B search/d972_r07_canonical_p1_physical_connection_v4.py --selftest
python -B search/check_d972_r07_canonical_p1_physical_connection_v4.py --selftest
```

Results: both `selftest=PASS`; producer reports `fresh_stage_owns_creation`,
`pair_node0=1`, `pair_node3523=1`, `checkpoint_rss=measured_nonzero`,
`resume=one_pass_cross_directory_byte_equal`; checker reports
`positive_fixture=production_shaped_public_adapter_and_full_task712_restriction`,
`pair_calls=8`, `pair_node0=1`, `pair_node7=1`,
`independent_source_replay=READY`, and `mutation_classes=13`.

PyYAML loaded the workflow (`jobs=1`), and Git Bash `bash -n -c` passed every
one of its 7 `run:` scalars: `yaml_parse=PASS`, `bash_n=PASS scalars=7`.

## Source receipts

All changed source/workflow files are UTF-8/ASCII-compatible, LF-only, and
end with LF:

| file | bytes | SHA-256 | LF | CR | final LF |
| --- | ---: | --- | ---: | ---: | --- |
| `search/d972_r07_canonical_p1_physical_connection_v4.py` | 62422 | `a6f0c20a9ababe3e041f563d9feb29245f2fe199d300148b914cdd3af00dc038` | 595 | 0 | true |
| `search/check_d972_r07_canonical_p1_physical_connection_v4.py` | 84379 | `a01b898126dbc556a0d885f6913dbc318e5c09fd979b95ae7f7baa9e73c2e446` | 1489 | 0 | true |
| `.github/workflows/d972-r07-canonical-p1-physical-connection-v4.yml` | 24157 | `3836678f1431310cdc717477d64334e15abe3dcb068c19820e5ed52c359e5ffe` | 331 | 0 | true |

R07_ACTUAL_P1_PHYSICAL_CONNECTION_V4_IMPLEMENTED_AUDIT_REQUIRED
SAFE_TO_DISPATCH_GHA=no until independent Sol audit
connection_cross_checked=false
GRADE2/A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
