# Luna 162: full-pair return restriction independent cross-check v2

Date: 2026-08-26  
Role: Luna / standalone finite linear-algebra checker  
Grade: `PARTIAL_REPLAY; TYPED_VERDICT_UNKNOWN`

## Terminal verdict

I re-derived and implemented the prescribed quotient action

```text
(p.z)(h) = p z(p^-1 h p),
```

for the left P-module and inhomogeneous convention
`z(hk)=z(h)+h z(k)`.  I also mutated both independent choices: the
conjugation direction (`p^-1 h p` versus `p h p^-1`) and the coefficient
factor (`rho(p)` versus `rho(p)^-1`).  The resulting quotient canary did not
pass: every tested orientation produced a nontrivial `U^3-I` (rank 9) on the
constructed H^1 quotient.  Since `p^3 in H` forces `U^3=1` on H^1, this is a
fail-closed implementation defect, not a mathematical conclusion.

Therefore the requested claims remain UNKNOWN:

```text
dim im(K^2(P0,H;V) -> K^2(R,D;V)) = UNKNOWN
rank(d2_left)^+ = UNKNOWN
rank(d2_left)^- = UNKNOWN
```

No zero restriction or `(0,1)` rank claim is promoted.

## Independent partial replay

Only the frozen word-key artifact was computationally loaded:

```text
search/certs/d972_b4_word_key_artifact_v1_20260816.json
bytes = 176474
SHA-256 = 564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

The standalone implementation rebuilt the 972-row product, P0, the maps
with generator images `(0,3,2)` and `(0,9,0)`, and
`V=W(phi_A) tensor W(phi_B)` from the stated nine-point affine actions.  It
did not import the addendum's runner, matrices, hashes, or any repository
cohomology helper.

For both `H_A9=<row4,row10,row326>` and
`H_A12=<row4,row11,row326>`, the independent raw linear algebra gave

```text
|H| = 81
dim B^1(H,V) = 43
dim H^1(H,V) = 15
dim H^1(D,V) = 14,  D=<row27>
rank[H^1(H,V) -> H^1(D,V)] = 3
```

The module-action homomorphism canary itself passed on the reconstructed
source products (`rho(xy)=rho(x)rho(y)`), so the unresolved failure is in the
cochain-level quotient-action implementation/convention rather than a
silently accepted matrix output.

## Why the canary is decisive

The extension quotient is `Q=P0/H=C3`, with representative `p=row36` and
`p^3=row27 in H`.  For the displayed action formula, the cube differs from
the identity by the action of an element of H; that action is a coboundary on
`H^1(H,V)`.  Hence a valid descended Q-action must have `U^3=I`.  The measured
`rank(U^3-I)=9` rejects the current implementation path, so its apparent
downstream E2 tests cannot establish the total restriction image.

No actual A.18 or K2-class statement is made.  No GAP, GHA, git, credentials,
Lean, or heavy full run was used; scratch code was confined to TEMP.
