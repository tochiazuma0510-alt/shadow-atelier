# A.18 Lochak--Schneps convention repair: v3

## Finding

The v2 equation-count repair was still mathematically unusable: archived
`f_word` rows are in the paper/prepend convention, whereas the v2 producer
evaluated them with GAP's native right product. The same reversal was missing
from the tau and left-hand-side formulas. Therefore v2 is retained as a
versioned negative-convention fixture and no v2 result is used.

The v3 producer/checker uses the exact paper-to-GAP conversion:

```
paper tau(y)=y^-1*x^-1       -> GAP X^-1*Y^-1
paper f*x^m                  -> GAP X^m*f
paper theta(g)^-1*g          -> GAP g*theta(g)^-1
paper tau(h)^-1*h            -> GAP h*tau(h)^-1
paper tau(h)^-1*x*y*h        -> GAP h*Y*X*tau(h)^-1
```

`D972LS3E` prepends each word letter (`z := generator*z`), so a paper word
`[a,b]` is represented by GAP `b*a`. Both equations of Corollary 1.8 (1.16)
are evaluated for every one of the 972 rows, with both tested elements and
both lossless witnesses exported. The receipt remains fail-closed:
`typed_target_required=true`, `terminal_allowed=false`; LS failure is not a
global B4 conclusion and LS all-pass would not prove a fibre lift.

## Files and GHA commands

```
.\gap.ps1 search\probe\b4_cal_v1\d972_b4_marity_ls_v3.g
python search/check_d972_b4_marity_ls_v3.py --receipt ci/out/d972_b4_marity_ls_v3.json
python search/check_d972_b4_marity_ls_v3.py --receipt ci/out/d972_b4_marity_ls_v3.json --replay
```

Selftests (no GAP group construction):

```
$env:D972_B4_MARITY_LS_V3_SELFTEST="true"
.\gap.ps1 search\probe\b4_cal_v1\d972_b4_marity_ls_v3.g
python search/check_d972_b4_marity_ls_v3.py --selftest
```

The checker selftest includes noncommuting permutation canaries proving that
the native-order v2 expressions and the v3 reversed expressions are distinct;
it specifically checks the tau reversal and `X^m*f` versus `f*X^m` direction.

## Frozen inputs and status

The v3 checker pins the same source and word archives as v2:

```
d972_b4_p2_magnus_input_v2_20260816.json
c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
d972_b4_word_key_artifact_v1_20260816.json
564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

No local GAP run or LS receipt was produced. A parent-side PSL component
preflight is not a substitute for this Q0 receipt. No terminal, global, or
cofinal B4 claim is made.

## SHA-256

```
search/probe/b4_cal_v1/d972_b4_marity_ls_v3.g
d1704591157b612dd3d77619a03950099105dc648c7f67e1d404dd6ff386442f
search/check_d972_b4_marity_ls_v3.py
20a60e5edc8647f452394bac281eff48048df5c06b6f903e7b58787a9d75c10d
```

Python v3 selftest and bytecode compilation are the only executed checks in
this turn.
