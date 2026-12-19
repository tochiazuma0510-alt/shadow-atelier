# Luna 159g Heisenberg producer reply

## 1. Producer-only terminal

`K_H=M∩N_0`, with

- `M=K^(9)∩N_S4`, and
- `N_0=pi^(-1)(F2^3 gamma_3(F2))`

was processed through the full B3-gentle contract of `sol/sol_reply_159_iv.md` §11.4.

The producer observation is `B3_SURVIVES_IN_NAMED_K`, but the only current terminal is

`UNKNOWN_PENDING_INDEPENDENT_CHECKER`.

This is candidate producer output, not cross-checked and not Lean verified. It makes no B3-witness, genuine, B4, all-refinement, or 648/IDX3 claim.

## 2. Sign discipline

The structural preregistration set `survival_or_death_sign=UNSET_AT_STRUCTURAL_PREREGISTRATION`. Neither the Q8 result nor the dihedral prediction was used as an input or as an expected count. The producer had no assertion for the eventual number of joint GT rows, source rows, empty fibres, or the fibre histogram; all were measured after the structural gates closed.

The single permitted positive one-stage token is therefore only the measured `B3_SURVIVES_IN_NAMED_K`, pending independent replay.

## 3. Exact Heisenberg and marked-joint structure

The pinned model is the one in `search/week3-L-explorer.g`:

`(a,b,c)(A,B,C)=(a+A,b+B,c+C+aB) mod 3`, with `x=(1,0,0)`, `y=(0,1,0)`.

The producer proved by finite enumeration:

| item | observed |
|---|---:|
| `|H3|` / marked generated order | 27 / 27 |
| `|[H3,H3]|` | 3 |
| exponent | 3 |
| paper commutator anchor | `[x,y]=(0,0,1)` |
| `theta^2`, `tau^3`, all-pair homomorphism checks | pass |
| explicit `G9×H3` coordinate universe | 78,732 |
| marked subgroup `<((Gx,Hx),(Gy,Hy))>` | 78,732, exactly the coordinate universe |
| kernel of projection to `G9` | 27, exactly `{1}×H3` |
| kernel of projection to `H3` | 2,916, exactly `G9×{1}` |
| joint derived normal closure | 2,187 = 729×3 |
| joint abelianization order | 36 |
| marked `x,y` orders / `K_ord` | 18, 18 / 18 |

Thus the joint structure is proved as the full marked direct product `J_H=G9×H3`; it was not assumed. The accompanying no-common-quotient proof uses `|G9^ab|=4`: a nontrivial common quotient with the 3-group `H3` would give a nontrivial 3-group quotient of `G9`, hence a `C3` quotient, impossible from the abelianization.

Combining the solvable `J_H` with simple perfect `PSL(2,8)` gives the split roof

`F2/(K_H)_F2 = J_H × PSL(2,8)`

of order `78,732×504=39,680,928`. The map to `M_F2` has kernel/order ratio exactly 27, hence is strict. The raw universe is

`18×39,680,928 = 714,256,704`.

The charming candidate universe is

`12×(2,187×504) = 13,226,976`.

## 4. Full predicate and all reductions

The producer directly evaluated all `12×2,187=26,244` charming candidates in `J_H` through (3.10), (3.11), and the exact onto test. Onto was decided by explicit generation in both factors plus the proved no-common-quotient lemma.

| joint-component stage | count |
|---|---:|
| (3.10) fail | 23,328 |
| (3.11) fail after (3.10) | 2,592 |
| generation fail after both hexagons | 0 |
| full `GT(J_H)` pass | 324 |
| total | 26,244 |

All 3,024 PSL predicate records were used; the 54-row settled artifact was only an ordered calibration and never a membership filter. Exact per-`m` Cartesian accounting over the full 13,226,976 charming candidates gave:

| full source stage | count |
|---|---:|
| (3.10) fail | 13,040,352 |
| (3.11) fail after (3.10) | 183,708 |
| generation fail after both hexagons | 0 |
| full `GT(K_H)` pass | 2,916 |
| total | 13,226,976 |

Every one of the 2,916 `GT(K_H)` rows was materialized. Formula (3.60) was then applied to every source row, without early stop, against the freshly reconstructed and accepted 972-row `GT(M)` target roster:

| `CLAIM-COVER-1` item | observed |
|---|---:|
| unique source rows | 2,916 |
| evaluated reductions | 2,916 |
| targets accounted | 972 |
| empty targets | 0 |
| fibre histogram | `{3: 972}` |
| fibre entries | 2,916 |

No settled filter and no charming post-filter was used.

## 5. Coverage, representative independence, and mutants

`CLAIM-COVER-1` binds the structural preregistration, raw universe, 26,244-row joint candidate trace, joint/source/target rosters, all reduction pairs, the complete 972-entry fibre vector, both split-roof proofs, and the full predicate accounting by SHA-256.

Representative-independence canaries passed on all 27 H3 elements for `x^3`, `y^3`, `[x,y]^3`, `[[x,y],x]`, and `[[x,y],y]`; `m→m+18` preserved every reduction target.

Executed mutants rejected:

- a spurious `C3` fibre product in place of the marked direct product;
- collapsing the H3 centre;
- using group order 27 as `N_ord` (mutant `K_ord=54` versus 18);
- flipping the H3 cocycle sign without changing the marking;
- importing a Q8/dihedral outcome sign;
- dropping one central H3 `f` candidate;
- settled-only membership, charming post-filtering, source omission/duplication, and target/reduction key flips.

During development the `gamma3_cx` representative canary correctly caused `STATE_STOP`: the test word had used `c` where `c^-1` was required. The word was repaired, `gamma3_cx` and `gamma3_cy` were both added, and all final runs closed cleanly.

## 6. Immutable artifacts and rerun

| path | bytes | SHA-256 |
|---|---:|---|
| `search/b3_gentle_heisenberg_source_producer_v1.py` | 54,908 | `9ad64b37a13946eedbaf0e9caff8f17c57ce2f64b4941fc422f063d5e5f042c5` |
| `search/certs/b3_gentle_heisenberg_joint_preflight_v1_20260823.json` | 1,441,029 | `c2d013667fab008520c6224dc21bf37c9a2b36afbffa651264b984d219a391fa` |
| `search/certs/b3_gentle_heisenberg_execution_manifest_v1_20260823.json` | 9,027 | `d65bbca6c4d792111f38a1c618578507038a89af6f92e5a94380f20f3448c5b1` |

Rerun:

```powershell
python -m py_compile search/b3_gentle_heisenberg_source_producer_v1.py
python search/b3_gentle_heisenberg_source_producer_v1.py
Get-FileHash search/certs/b3_gentle_heisenberg_joint_preflight_v1_20260823.json -Algorithm SHA256
Get-FileHash search/certs/b3_gentle_heisenberg_execution_manifest_v1_20260823.json -Algorithm SHA256
```

Two consecutive final producer runs returned identical receipt and manifest hashes. Runtime was about 5.3–5.7 seconds locally.

## 7. Separation and first missing datum

No checker source was opened or imported. The checker author must receive only the immutable receipt and execution manifest named above and must not import the producer or its helpers.

First missing datum:

`INDEPENDENT_CHECKER_REPLAY_OF_MARKED_DIRECT_PRODUCT_FULL_PREDICATE_AND_FIBRE_VECTOR`.

No git, GHA, workflow, es7ops, or external-state action was taken.

The exact generated bytecode `search/__pycache__/b3_gentle_heisenberg_source_producer_v1.cpython-313.pyc` (68,390 bytes) was removed after an absolute resolved-path check; no other cache entry was touched. It is disposable and can be regenerated by Python.
