# Luna reply — task434

Implemented only the four authorized v1 outputs:

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_a0_quotient_weighted_colgen_v1.py` | 22162 | `1060052a5c286ea0f2fc3d125af20148c9b410842c9817ab955396962b9351dc` |
| `crosscheck/check_d972_r07_a0_quotient_weighted_colgen_v1.py` | 6520 | `9619eac0d23096ed20fd7c73dcefe2ddf1ceb8f7b9a098f9f19be9f1ae471b57` |
| `search/d972_r07_a0_quotient_weighted_colgen_gha_driver_v1.g` | 2559 | `bb97bdf57a7a042580910bb324d7bf295d8ec4557deaec1468b6e51d4a206741` |
| this reply | pending after final write | pending |

## Gates

- Python 3.13 compile with repository bytecode disabled: PASS.
- Producer self-test: PASS, 0.00065 s. It covers 39 PB3/PB4 quotient-key cases, central exponents 0/1/2, both normalized exponent keys, tau omission/sign mutations, non-section adjoint mutation, eleven-term mod-3 merge, selector branches, and a toy rank-rise checkpoint round trip.
- Independent checker self-test: PASS, 0.0004 s. It rebuilds the triangular raw map independently and rejects a strict-replay semantic mutation.
- `git diff --check` on the three code/driver outputs: PASS.
- GAP driver static construction: PASS; it requires the external
  `D972_R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_RUN:=true;;` preamble and has no
  self-enabling production flag.

## Mathematical/production boundary

The producer contains the explicit raw-map transpose (`quotient_adjoint`),
never calls `normal_section` as an adjoint, retains/counts tau terms, and
fails closed as `UNKNOWN_RESOURCE:quotient_adjoint_tau` when a nonzero tau
dual lacks a bounded registered expansion. The weighted branches are the
registered `(9,9,9,9,9,1,1,1,3,3)` / `357128352` schedule, with duplicate
indicator terms merged in F3 before W is computed. Empty capped scans are
never labelled NONMEMBER.

The current v1 production adapter authenticates the accepted dependencies but
stops before any zero/nonmembership claim with
`UNKNOWN_RESOURCE:compact_runtime_adapter`; the compact physical runtime
bridge needed to instantiate the first real dual is not exposed by the pinned
v12 ABI. Therefore no `COMMON_CANDIDATE`, cross-checked production result,
fake, Ihara, or A0 witness is claimed. A durable `ci/out` checkpoint is
written before this resource terminal when the driver supplies the path.

Reused pins:

- v12 producer: 51884 bytes,
  `3016b6a21d9fafbf037dbb5384dcca81f49e1fa44ae45a466ff16f1fd13948b3`.
- task179 producer: 123870 bytes,
  `47116826e1b94750fa5eaa0c577586aeaec23a476c5f004fc0d5ea83892845c7`.
- v142 proof: 4942 bytes,
  `5f0fffe64b729a8e44643ce86e9d588ef96cbe199ef8ca03741c712c2b162ee8`.
- v143 proof: 5253 bytes,
  `aae57d5481d7e649d449b58d06ade2d9cbf90fa48d50a8ae43650da5243cf259`.

Production preamble/command (GHA only; not run locally):

```gap
D972_R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_RUN:=true;;
```

```text
python3 -u -B search/d972_r07_a0_quotient_weighted_colgen_v1.py --mode PRODUCTION --seconds 9000 --rss-bytes 4800000000 --output ci/out/d972_r07_a0_quotient_weighted_colgen_v1.json --checkpoint ci/out/d972_r07_a0_quotient_weighted_colgen_v1_output.checkpoint
```

Untouched: the running sequence-65/v12 A0 owner and checkpoint, the v12 and
task179 producers/checkers, the v13 probe and drivers, all workflows, v220,
proofs, receipts, and prior task/reply files. No production run, download,
checkpoint migration, commit, push, or dispatch was performed.
