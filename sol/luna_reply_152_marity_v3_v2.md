# M-ARITY corrected Phase-A v3 / B1 N3 v2

The earlier Phase-A v1/v2 and B1 v1 are retained as negative historical versions and are not production inputs. v1 replayed a B3 relation against pure generators; v2 used the wrong geometric A13 marking and its B1 coface source also failed to freeze the canonical PB3 type/order.

## Corrected contracts

`search/probe/wac_v1/d972_b4_marity_m_export_v3.g` uses canonical pure-PB3 order `(x12,x13,x23)` and checks

```text
c = x12*x13*x23 = (s1*s2)^3
```

The component and diagonal target marking is `[X, X^-1*Y^-1, Y]`. The producer checks PB3 index 6, S3-kernel marking, all PB3 relators, target onto-ness, center replay, and the common diagonal-kernel boundary. It does not assert B4 stability or GT descent.

`search/probe/b4_cal_v1/d972_b4_marity_phaseb1_n3_export_v2.g` is the corrected typed harness. It uses the same canonical PB3 source, converts the paper A.18 order `(x12,x23,x13)` to `(x12,x13,x23)`, records both label orders, replays every PB3 relator into PB4 for all five cofaces, then constructs the 20 deletion/coface composites and the exact finite N3 quotient. It also exports N3 quotient order, F2-image order, and M/N3 index when the runtime inclusion gate passes.

The 972 gentle-shadow fiber stage is intentionally fail-closed as `BLOCKED_NOT_IMPLEMENTED`; no all-pass or zero-fiber claim is made.

## No-GAP checks performed

```text
python search/check_d972_b4_marity_m_export_v3.py --selftest
D972_B4_MARITY_M_EXPORT_V3_SELFTEST_PASS

python search/check_d972_b4_marity_phaseb1_n3_v2.py --selftest
D972_B4_MARITY_PHASEB1_N3_V2_SELFTEST_PASS
```

The live GAP producers were not run locally. Example GHA commands (not dispatched):

```text
gh workflow run gap-run.yml --ref <commit-sha> \
  -f script=search/probe/wac_v1/d972_b4_marity_m_export_v3.g \
  -f preamble='D972_B4_MARITY_V3_OUTPUT:="ci/out/d972_b4_marity_m_export_v3.json";;' \
  -f out_dir=ci/out -f timeout_min=60 -f with_pquot_packages=true
python search/check_d972_b4_marity_m_export_v3.py --check ci/out/d972_b4_marity_m_export_v3.json

gh workflow run gap-run.yml --ref <commit-sha> \
  -f script=search/probe/b4_cal_v1/d972_b4_marity_phaseb1_n3_export_v2.g \
  -f preamble='D972_B4_MARITY_PHASEB1_N3_OUTPUT:="ci/out/d972_b4_marity_phaseb1_n3_v2.json";;' \
  -f out_dir=ci/out -f timeout_min=120 -f with_pquot_packages=true
python search/check_d972_b4_marity_phaseb1_n3_v2.py --check ci/out/d972_b4_marity_phaseb1_n3_v2.json
```

## SHA-256

```text
search/probe/wac_v1/d972_b4_marity_m_export_v3.g
ef9ad725c8b2eee39855eff0efe7b7ae0ef9048f6fdfe2dbd0781bfd362023e2
search/check_d972_b4_marity_m_export_v3.py
c7eae610302d074202dbf9cef0a9061ff50d94124b2ca563cb2772fa8182599c
search/probe/b4_cal_v1/d972_b4_marity_phaseb1_n3_export_v2.g
cd4ae8020c1f40c9fe2a899a2eeb3bae0c0140f9ba509163aee3f770cc310f15
search/check_d972_b4_marity_phaseb1_n3_v2.py
8daef3d14fe8dfccf6b78a49a91ce0fc24a7ab9f7402b72dc524a60e6c832fbc
```

The checker hashes were computed after the final file read; the producer artifacts remain unrun pending GHA.
