# Luna 162: full-pair return restriction diagnostic v3

Date: 2026-08-26  
Role: Luna / standalone finite linear-algebra diagnostic  
Grade: `RAW_IDENTITY_PASS; QUOTIENT_REDUCER_UNKNOWN`

## Binary diagnosis

The prescribed left-module action was implemented as

```text
(T_p z)(h) = p z(p^-1 h p),
delta(v)(h) = h v - v.
```

For `p=row36`, `p^3=row27`, the direct raw identity was checked for all 58
constructed `Z^1(H,V)` basis cocycles and all 81 elements `h` of `H`:

```text
T_p^3 z(h) - z(h) = delta(z(p^3))(h)
RAW_IDENTITY = PASS (58 * 81 checks, A9)
```

Thus the failure in v2 is not a raw product/conjugation convention failure.
No lossless `(z,h)` failure witness exists for this branch because every raw
comparison passed.

## Quotient-reducer diagnostic

The independent RREF reconstruction returned the following ranks for A9 (the
same raw dimensions were obtained for A12):

```text
rank(Z^1 basis)       = 58
rank(B^1 basis)       = 43
rank([B^1 | complement]) = 58
dim H^1(H,V)          = 15
```

The first-step quotient reduction of transformed cocycles `T_p z` did not
produce a certified `[B^1|H^1]` coordinate solution in the current reducer;
the earlier canary therefore reported `rank(U^3-I)=9`.  I did not silently
replace that residual with a guessed coordinate vector.  A complete
lossless per-basis membership/residual ledger was not completed within the
local budget, so the quotient-reducer branch is recorded as `UNKNOWN`, not as
a mathematical failure of the Q-action.

Consequently the requested downstream verdicts remain fail-closed:

```text
dim im(K^2(P0,H;V) -> K^2(R,D;V)) = UNKNOWN
rank(d2_left)^+ = UNKNOWN
rank(d2_left)^- = UNKNOWN
```

The report does not claim the addendum's zero restriction, nor does it claim
a counterexample.

## Pins and independence

The sole computational artifact was

```text
search/certs/d972_b4_word_key_artifact_v1_20260816.json
bytes = 176474
SHA-256 = 564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

The P0 table, both explicit field-outer maps, the 49-dimensional tensor
module, H cocycle spaces, and cyclic D cocycle spaces were rebuilt directly.
No addendum matrices/hashes, prior runner, GAP, GHA, git, credentials, Lean,
or heavy full run were used.  Scratch remained in TEMP.
