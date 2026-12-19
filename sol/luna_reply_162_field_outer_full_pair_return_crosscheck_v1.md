# Luna 162: full-pair return restriction independent cross-check v1

Date: 2026-08-26  
Role: Luna / standalone finite linear-algebra checker  
Grade: `PARTIAL_INDEPENDENT_REPLAY; TYPED_VERDICT_UNKNOWN`

## Verdict

The frozen finite group, the two explicit maps, the two H-subgroups, and the
raw cyclic restriction spaces were rebuilt without importing the addendum's
code, helpers, output matrices, or hashes.  The following partial data agree:

```text
|P0| = 243
|H_A9| = |H_A12| = 81
dim B^1(H,V) = 43                 (both H)
dim H^1(H,V) = 15                 (both H)
dim H^1(D,V) = 14                 (both H)
rank[H^1(H,V) -> H^1(D,V)] = 3    (both H)
```

However, the independently implemented Q-action on the chosen H^1 quotient
failed its necessary C3 canary:

```text
rank(U - I)   = 9
rank(U^3 - I) = 9
```

for both candidates, whereas a genuine action of `Q=P0/H` must satisfy
`U^3=I`.  Therefore I do not promote the apparent downstream zero test to a
result.  In particular:

```text
dim im(K^2(P0,H;V) -> K^2(R,D;V)) = UNKNOWN
rank(d2_left)^+ = UNKNOWN
rank(d2_left)^- = UNKNOWN
```

The addendum's claimed total restriction image `0` is **not independently
cross-checked by this run**.  This is a fail-closed UNKNOWN, not a
counterexample.

## Frozen inputs and reconstruction

The only computational artifact loaded was

```text
search/certs/d972_b4_word_key_artifact_v1_20260816.json
bytes = 176474
SHA-256 = 564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

I independently decoded the frozen row keys and words, rebuilt the registered
GT product law, materialized `P0=<row1,row9,row656>`, and reconstructed the
two target maps from generator images

```text
phi_A: (row1,row9,row656) -> (0,3,2)
phi_B: (row1,row9,row656) -> (0,9,0).
```

The coefficient action used the stated

```text
W = augmentation(F3^9)/constants,
V = W(phi_A) tensor W(phi_B), dim V=49,
u_i=e_i-e_8 (i=0,...,6), u_0+...+u_7=0.
```

For each H, generator-cocycle equations were formed on all 81 H elements in
147 coordinates over `F3`; coboundaries and quotient complements were found
by an independent RREF.  For `D=<row27>`, the cyclic cocycle and coboundary
spaces were formed directly from `rho(row27)`.

## Failure boundary

The raw dimensions above are useful consistency checks, but they do not
determine the typed LHS map.  The unresolved issue is the precise cochain
convention for the Q-action induced by the non-split extension representative
`q=row36`: my candidate conjugation/coefficient conventions did not descend to
an order-three action on the computed H^1 quotient.  Since the E2
restriction map and the signwise transgression ranks require that canary, no
claim about either the total `K^2` restriction image or `(0,1)` left ranks is
made.

No actual A.18 or K2-class statement is made.  No GAP, GHA, git, credentials,
Lean, or heavy full run was used; the standalone runner was scratch-only in
TEMP.
