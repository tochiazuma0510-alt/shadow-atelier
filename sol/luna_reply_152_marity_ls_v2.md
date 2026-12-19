# A.18 / M-ARITY: direct-v4 and Lochak--Schneps v2 handoff

## Scope and result

This is a versioned GHA handoff. GAP was not run locally. The direct-v3
20-factor construction is not reused: its nested `DirectProduct`/`Embedding`
shape was replaced by explicit disjoint 20 blocks in
`d972_b4_marity_phaseb1_direct_v4.g`. The independent Python v4 checker
reconstructs the 720-point block permutations and has a passing selftest.

The Lochak--Schneps stage is now v2. Corollary 1.8 requires both equations
of (1.16) on every row; v1 was only a one-branch diagnostic and is retained
unchanged. v2 records, for all 972 rows, the first equation and the
residue-dependent second equation, including both tested permutations and
both lossless 36-point witnesses. It remains fail-closed:

* no archived row is declared a `GT(M)` target by this receipt;
* `typed_target_required=true` and `terminal_allowed=false` are checked;
* a missing LS witness is only a typed defect candidate, never a global B4
  conclusion.

No LS receipt or fibre verdict exists until the GHA producer is executed.
An independent parent-side PSL component preflight reportedly found no LS
obstruction in that component; this is not a 972-row Q0 receipt and is not
used as a terminal result here.

## Exact LS conventions

The producer uses the canonical marked roof generators `X,Y` and GAP's
`i^(ab)=(i^a)^b` convention:

```
theta(X)=Y, theta(Y)=X
tau(X)=Y,   tau(Y)=(X*Y)^-1 = Y^-1*X^-1
```

For each row `[m,f]`, with `u=(2m+1) mod 3`, it evaluates both equations:

```
f                    in Im(g -> theta(g)^-1*g)
f*X^m                in Im(h -> tau(h)^-1*h)       if u=1
f*X^m                in Im(h -> tau(h)^-1*X*Y*h)   if u=2
```

This is the paper's Corollary 1.8 (1.16), not the earlier incorrect
one-equation loop. The v2 producer's `tauXY` expression is literally
`Image(tau,h)^-1*(XM*YM)*h`; the checker independently uses the same
noncommutative product convention and checks the generator marking.

## Files and commands

Producer (GHA only; enumerates the 1,469,664-element roof group):

```
.\gap.ps1 search\probe\b4_cal_v1\d972_b4_marity_ls_v2.g
```

Independent receipt audit:

```
python search/check_d972_b4_marity_ls_v2.py --receipt ci/out/d972_b4_marity_ls_v2.json
```

Independent full Cayley/image replay (GHA only):

```
python search/check_d972_b4_marity_ls_v2.py --receipt ci/out/d972_b4_marity_ls_v2.json --replay
```

Producer selftest (does not construct GAP groups):

```
$env:D972_B4_MARITY_LS_V2_SELFTEST="true"
.\gap.ps1 search\probe\b4_cal_v1\d972_b4_marity_ls_v2.g
python search/check_d972_b4_marity_ls_v2.py --selftest
```

Direct-v4 producer/checker:

```
.\gap.ps1 search\probe\b4_cal_v1\d972_b4_marity_phaseb1_direct_v4.g
python search/check_d972_b4_marity_phaseb1_direct_v4.py --receipt ci/out/d972_b4_marity_phaseb1_direct_v4.json
```

The v4 producer exports 20 explicit degree-36 blocks, identity coordinates,
canonical coface labels, center image/order, `N_ord`, and the conditional
`Q0 x C18` numeric gate. It does not set `M.B4_stable` and does not enumerate
typed fibres.

The v4 producer's canonical center representation is nested under
`center:{image,order}`. The v4 checker was repaired (versioned checker only)
to require that nested representation while accepting duplicated top-level
fields if a future producer emits them; it no longer rejects the producer's
actual schema merely because those duplicate fields are absent.

## Frozen input pins

The LS scripts independently pin the existing p2 source and word archive:

```
d972_b4_p2_magnus_input_v2_20260816.json
c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9

d972_b4_word_key_artifact_v1_20260816.json
564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

The first displayed source digest is the exact file hash used by the code:
`c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9`.
The word digest is exact. The checker also requires 972 rows and exact
roof-word/source-key binding.

The separate calibration receipt binds the canonical A/B source-map key set
and frozen roof words, but deliberately does not claim GT(M) equation replay:

```
python search/d972_b4_marity_gt_calibration_v1.py
python search/check_d972_b4_marity_gt_calibration_v1.py --selftest
```

Its producer/checker hashes are
`2c777be65c7fcd8a0f68c2f78a05334978fbd7ba3b9ad0b92f2a69400cdfb9e` and
`bf6bd03800bc97f38e629344be9e47a1dff1e7df8d78c68df50e9d7b74ed7540`.

## Versioned files and hashes

```
search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v4.g
53b61d6f948efe5d3d5b95a8a31b9bbf372e8be13a5dc3bed69ae9e55bfff7a4
search/check_d972_b4_marity_phaseb1_direct_v4.py
db301f8a4cea0cff36135506a207853d7f5af75579fc0fa1357227659fe02743
search/probe/b4_cal_v1/d972_b4_marity_ls_v1.g
979fbf34444d6f728b69942019f257bcde04800c7d48314917e37d97d5cc739b
search/check_d972_b4_marity_ls_v1.py
5763d190c340812c0b1b058fbabc0eb64928476d4381b7e1fc6c5fb6b2895284
search/probe/b4_cal_v1/d972_b4_marity_ls_v2.g
c23fa2abb0954f2fda129293282bf017371af3a10ece283b4387cec1ce89de60
search/check_d972_b4_marity_ls_v2.py
dadabc991c58b56b227882f7d704e3f280fe8d308dad064e8d37e811734283f
```

Python selftests passed for both LS versions and for the direct-v4 and
calibration checkers. No GAP result is claimed. Even if all 972 rows pass
both LS equations, that is only a local necessary-condition all-pass; it is
not a B3-gentle fibre proof or a global/cofinal B result.
