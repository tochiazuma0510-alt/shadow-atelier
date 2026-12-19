# Luna task 157bc — exact generic Burau decision of all 972 universal norms

Act as Luna.  This is now the highest-priority B4-B lane.  Implement and run
an exact, lightweight decision procedure for the 972 canonical pentagon norm
words using the newly proved faithfulness of the generic Burau
representation of `B4`.

Primary theorem already page-audited in
`sol/luna_reply_157c_b4b_burau_faithfulness.md`: arXiv:2607.05283v1 proves
the unreduced Burau representation

```text
B4 -> GL4(Z[t,t^-1])
```

is faithful.  Do **not** invoke cofinality of finite specializations.  Use
faithfulness only to decide equality of individual B4 words exactly.

## Canonical input and word

Bind `search/certs/d972_b4_p2_magnus_input_v2_20260816.json`, including its
schema, all 158 relators, canonical rho, 972 roof words/keys, and frozen
digests.  Independently reconstruct the six-generator norm

```text
rho^4(j(f)) rho^3(j(f)) rho^2(j(f)) rho(j(f)) j(f)
```

for every roof row.  Require the established norm digest
`ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e`.
Do not import the old norm constructor or checker.

Lift the six canonical generators to `PB4 <= B4` in the exact order

```text
X12=s1^2
X13=s2*s1^2*s2^-1
X14=s3*s2*s1^2*s2^-1*s3^-1
X23=s2^2
X24=s3*s2^2*s3^-1
X34=s3^2.
```

Implement the generic unreduced 4x4 Burau matrices over exact sparse Laurent
polynomials in `Z[t,t^-1]`.  Gate the representation by both braid relations,
far commutativity, exact inverses, the six pure-generator formulas, and the
full twist `Delta4^2=(s1*s2*s3)^4`.  Record the precise left/right matrix
convention; identity/centrality conclusions must be invariant under the
chosen faithful convention.

Because `K(0,5)=PB4/<Delta4^2>`, decide a lifted word `w` as follows:

1. Compute its six-coordinate `PB4^ab` exponent vector.
2. If the six entries are not a common integer `k`, it is nonidentity in
   `K(0,5)`.
3. If they are all `k`, compare the exact Burau matrix of `w` with that of
   `(Delta4^2)^k`.  Faithfulness makes equality equivalent to centrality,
   hence to identity in `K(0,5)`.

An identity in `K(0,5)` is automatically identity in the further quotient
`U_M`; a nonidentity in `K(0,5)` is **not** an A witness because the 140
additional relators may still kill it.

## Independence and output

Create only:

- `search/d972_b4_generic_burau_v1.py` (producer),
- `search/check_d972_b4_generic_burau_v1.py` (independent checker; no imports
  from the producer or old norm helpers),
- `sol/luna_reply_157bc_generic_burau_norm_decision.md`.

Both programs must have mutation-rich selftests.  The checker must rebuild
all 972 norms and all Burau matrices independently, verify every lossless
coefficient dictionary, and reject omitted/duplicated rows, evaluation-only
evidence, a reversed rho orbit, a wrong center power, and forged aggregate
counts.  Run both locally with Python only; no local GAP, Git, GHA, or
workflow edit.

If and only if all 972 words are proved central in PB4, explain carefully
whether the already-audited universal presentation semantics promotes this
to the required universal pentagon identity and exactly which remaining
gates, if any, separate it from 325 actual ML lifts / B4-B.  Do not claim the
final theorem merely from a matrix aggregate.

End with one of:

```text
ALL_972_K05_IDENTITIES_BY_FAITHFUL_BURAU
SOME_NORMS_NONCENTRAL_IN_K05_U_M_UNDECIDED
BLOCKER_GENERIC_BURAU_DECISION: <exact issue>
```
