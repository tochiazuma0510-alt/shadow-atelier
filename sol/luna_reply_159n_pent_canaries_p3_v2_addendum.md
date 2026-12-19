# Luna 159n/159o producer addendum — separate p3 v2 canary

## Outcome and grade

The versioned p3 v2 producer completed in the unchanged Linux `gap-run`
workflow:

```text
run: 32653488263
commit: 248cc7d1c0421edcb6bf16db29361941d9080a29
workflow conclusion: success
producer terminal: PENT159N_P3_ACTUAL_CHARMING_SENSITIVE__P3_COMPLETE
```

This is a prime-local producer/GHA result. No independent p3 checker result was
opened or imported, so the measurement is not reported as cross-checked.

The immutable downloaded outputs are:

| artifact | bytes | SHA-256 |
|---|---:|---|
| `ci/pent159n_p3_v2_artifacts_32653488263/d972_pent_interleave_canary_p3_receipt_v2_20260824.json` | 5,203,497 | `51d1bd649182b951fb7bed363f11eb854ad8d4ab824b87b1cc670c90ab253e56` |
| `ci/pent159n_p3_v2_artifacts_32653488263/run.log` | 7,893 | `8cc5c1e759f6233b536ac9e45ba939f22c36c1d01b2a49061557c6c4c7b95d9b` |
| `ci/pent159n_p3_v2_artifacts_32653488263/d972_pent_interleave_canary_p3_math_effective_v2.g` | 54,203 | `986533bf179e9352fe54471b082994f06981282b895edf16491c7f4c7891dabe` |

All three byte counts and hashes were recomputed after download. The generated
source matches its preregistered hash. The run log has all receipt/final/outer
markers and none of `Syntax error:`, `Syntax warning:`, `Unbound global
variable`, or `Error,`.

## Prime-local quotient and map measurements

The source used the literal class-3 Zassenhaus law

```text
D4_3(G) = G^9 gamma2(G)^3 gamma4(G)
identical relators: u^9, Comm(u,v)^3
class bound: 3
```

through the authenticated NQ 2.5.11 direct record/collector API. It did not
construct the fp-source subgroup responsible for the earlier coset explosion.

| quotient | order | class | pc generators |
|---|---:|---:|---:|
| `Q2 = F2/D4_3(F2)` | 2,187 | 3 | 7 |
| `Q3 = PB3/D4_3(PB3)` | 19,683 | 3 | 9 |
| `Q4 = PB4/D4_3(PB4)` | 2,541,865,828,329 | 3 | 26 |

All four ordinary deletion maps, all five cofaces, and the marked F2-to-PB3
map descended. The deletion-table digest is
`b7e8853eb88802ffec3fe83fc86af42543bfd41519f884c1e0045b471086fa0a`;
the coface-table digest is
`8e303b82fe4494cfbffbac689efbaa08d5d44ff2f34e5a0a1576cc0c8f345366`.

## Complete commutator instrument

The complete derived subgroup of Q2 has order 27. Every element was evaluated
exactly once using an integral exponent-sum-zero representative.

| datum | measured value |
|---|---:|
| instrument rows | 27 |
| nonidentity defects | 24 |
| distinct nonidentity defect classes | 8 |
| integral Dpap image order | 9 |
| degree-3 four-deletion kernel order | 9 |

The defect histogram is identity with multiplicity 3 and eight nonidentity
classes with multiplicity 3 each. Every defect passed all four deletions and
lay in the degree-3 deletion kernel. Coverage pins:

```text
Q2 BFS: b26e499d3b3d4330d5d14c97497f6346852e0827c5190fcee75e04148e55113d
instrument: bcff8c57369fd1081393c653725df529072ab4cf89984e6ec25e7cf58cbb475b
```

The canonical first nonzero instrument row is:

```text
f_coords = [0,0,0,0,0,0,1]
f_word = [1,1,2,-1,-2,-1]
defect_coords = [0,0,0,0,0,0,0,0,0,0,0,0,2,0,1,0,0,0,2,0,0,2,1,0,0,1]
```

This establishes producer-observed algebraic sensitivity on the complete p3
commutator over-universe. It is kept separate from the actual charming+onto
gate below.

## Complete actual-charming and onto gate

The preregistered universe was every pair with `m in 0..8` and every one of the
2,187 Q2 elements: 19,683 pairs with no omission or duplicate. Sequential
counts were:

```text
raw 19683
unit 13122
derived after unit 162
literal hexagon (3.10) 54
literal hexagon (3.11) 18
onto 18
```

All 18 survivors were evaluated by the same literal Dpap implementation. Six
had identity defect and twelve had nonidentity defect. The survivor histogram
is identity with multiplicity 6 and two nonidentity classes with multiplicity
6 each. Coverage pins:

```text
full gate: d0ec2da9fb571bdb79bb68e9224218d23b67e88a3f41fec2eb4d292cfe865800
survivors: 1ed429269580275c85d4e28ace3f283793fdd8b0687f6d13e92d912d6fcbd7dd
```

The first producer-observed nonzero actual survivor is:

```text
m = 2
f_coords = [0,0,0,0,0,2,0]
f_word = [1,2,1,2,-1,-2,-2,-1]
defect_coords = [0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,2,0,1,1,0,2,1,1,0,2,1]
```

Thus the bounded p3 window is producer-observed sensitive on its separately
gated finite charming+onto subset. This does not assert a profinite genuine
element and is not promoted beyond the exact finite quotient and marking.

## Actual-five-coface destructive control

The arbitrary S3 example remained calibration-only. The complete control
replayed every one of the 2,187 Q2 words through all five literal cofaces and
tested all ten pairs among the factors `[A^-1,B^-1,C,E,F]` on the same row.

| control count | measured value |
|---|---:|
| literal/reversed residual-distinct rows | 1,944 |
| residual-commutator-nonidentity rows | 972 |
| rows with a noncommuting coface-factor pair | 1,944 |
| rows satisfying both required predicates | 1,944 |
| total noncommuting factor pairs | 18,792 |

The first accepted control row has
`f_coords=[0,0,1,0,0,0,0]` and
`f_word=[1,2,1,1,2,1,2,2]`. All ten factor pairs are noncommuting on that row;
the receipt records each factor coordinate, pair label/position and commutator
coordinate, plus the literal and mutant residual coordinates. These are raw
p3 producer measurements and do not settle the still-pending independent p2
aggregate comparison.

## Frozen source bundle and dispatch

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_p3_math_v1.g` | 52,396 | `ecc6a10befc8b37c627a90f29588b7ff4c992f31384642aa22a0fe4d76608c49` |
| `search/d972_pent_interleave_canary_p3_control_overlay_v2.g` | 5,131 | `3accef86d2e20105eb767b8309d8dd1e6972f90294ecc63bb669cb3954e3c7f3` |
| `search/d972_pent_interleave_canary_p3_v2.g` | 13,489 | `2287d5d53c3a5be82b8af384b83a080dc817ce8570bdf77b61afcb2fdf65fc74` |
| `search/certs/d972_pent_interleave_canary_p3_prereg_v2_20260824.json` | 6,888 | `16434b7b7210e5381f97abc348c25e38021d8b9188d395f78c637af0e2ca1123` |
| `search/certs/d972_pent_interleave_canary_p3_manifest_v2_20260824.json` | 7,552 | `536f5b084ff43cb49ee3cb46c605261cd0ed8e62b43e94b3cf4db1ed278496a0` |

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_p3_v2.g
preamble: <empty string>
out_dir: ci/out
timeout_min: 180
with_pquot_packages: true
workflow GAP heap: 12g
receipt runtime_ms: 42105
```

The p3 receipt pins p2 v10 run `32652710118` only as the immutable
producer/GHA routing trigger and explicitly records `p2_trigger_crosscheck_closed=false`.
No p2 value is imported into the p3 group computation.

## Scope boundary, next datum, and firewall

P2 and p3 remain separate prime-local measurements. The p3 positive result is
not generalized to every class-3 prime and does not automatically name K2.
The p-specific M containment, K1/D4p isolation and diamond argument, complete
row-36 fibre, and `CLAIM-COVER-PENT-CANARY-2` remain unexecuted in this bounded
stage.

The first missing datum is an independent nonimporting checker verdict for the
p3 receipt. Until that closes, the exact scoped terminal is:

```text
PENT159N_P3_ACTUAL_CHARMING_SENSITIVE__P3_COMPLETE
PRODUCER_GHA_OBSERVED__INDEPENDENT_P3_CROSSCHECK_PENDING
```

The producer/checker firewall was preserved: no checker source, verdict, or
checker report was opened or imported. This child performed no git operation,
GHA dispatch, workflow edit, es7ops call, main Sol reply edit, or mutation of a
previously frozen p2/p3 version.
