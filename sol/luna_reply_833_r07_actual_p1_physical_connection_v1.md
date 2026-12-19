# Luna reply 833 — R07 actual P1 physical connection v1

Implemented the authorized versioned files:

- `search/d972_r07_canonical_p1_physical_connection_v1.py`
- `search/check_d972_r07_canonical_p1_physical_connection_v1.py`
- `.github/workflows/d972-r07-canonical-p1-physical-connection-v1.yml`

The producer contains the v487 four-trit codec (bytes 0..80 and final
coefficient padding), synchronized lower/top/coefficient GF(3) reduction,
pivot insertion ids, dependent records including zero/nonzero top, rolling
instruction records, append-only stores, bounded checkpoint emission, strict
v8 final-P1 acceptance, and caller-row override rejection.  The checker does
not import the producer and independently checks canonical JSON, byte ranges,
padding, offsets, row hashes, ordered reductions, normalization, triangular
dependent coordinates, counts, rolling ancestry, and EOF.  Both scripts have
bounded codec/transducer/mutation selftests and pass `py_compile`.

The workflow is manual-dispatch only, binds the exact Task712 v4 envelope
(run `33814194630/1`, head
`5ff2c5a30b604536df12acba8801828a5a7e5fe0`, artifact `9915928157`, archive
bytes `22404961`, digest
`sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858`),
keeps unchecked prefixes separate with 90-day retention, and never uploads a
candidate unless producer and independent checker succeed.

Validation performed (serial, bounded; no production run/GHA):

```text
python -B -m py_compile search/d972_r07_canonical_p1_physical_connection_v1.py search/check_d972_r07_canonical_p1_physical_connection_v1.py
python -B search/d972_r07_canonical_p1_physical_connection_v1.py --selftest
python -B search/check_d972_r07_canonical_p1_physical_connection_v1.py --selftest
```

Both selftests returned `selftest=PASS`.  No actual P1 candidate, complete
Task554 parent bundle, or authenticated Task565 arithmetic source was present
locally; therefore the build/check path intentionally returns
`UNKNOWN_RESOURCE` rather than inventing `(ell,g)` rows.  Checkpoint identity
validation and workflow resume-artifact plumbing are present, but full
source-row reconstruction, resumable continuation from a downloaded prefix,
and the independent physical arithmetic replay remain blocked on that exact
bundle.
No 8,059-offer run was performed and no measured artifact sizes/hashes exist.

```text
ACTUAL_8059_CONNECTION=NOT_RUN
CONNECTION_CROSS_CHECKED=false
GRADE2_MEMBER/NONMEMBER=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
P1_PHYSICAL_CONNECTION_V1_BLOCKED
```
