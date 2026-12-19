# Luna 162 — r07 p2/p3 joint literal word producer v1

Date: 2026-08-25  
Role: Luna mechanical producer  
Evidence grade: **candidate**; independent checker required

## 1. Result

The bounded producer completed.  With the frozen contracts
`P2R00004` and `P3R00023`, put

\[
d=w_2^{-1}w_3,\qquad w_{23}=w_2d^a.
\]

Direct evaluation in the relation-complete targets gave

- \(o_2=\operatorname{ord}(\Phi_2(d))=2\), with source/coface orders
  `[2; 2,2,2,2,2]`;
- \(o_3=\operatorname{ord}(\Phi_3(d))=9\), with source/coface orders
  `[9; 9,9,9,9,9]`;
- the balanced CRT solution is \(a=-8\), since
  \(-8\equiv0\pmod2\) and \(-8\equiv1\pmod9\).

Thus the materialized word is

\[
\boxed{w_{23}=w_2(w_3^{-1}w_2)^8}.
\]

Its freely reduced signed-word data are frozen in
`explicit_word.signed_xy` of the receipt:

- length: `616`;
- SHA-256 of the canonical signed list:
  `3680e8bcbac37747467175454b082485b2ae296f1fb05244435d8f44979d4e90`;
- exponent sums: `(108,-36)`;
- `m=0`.

## 2. Same-word direct replay

The producer reconstructed all four public pc collectors from the pinned
canary records and evaluated the 616-letter word itself.  It did not identify
words merely by source-quotient coordinates.

| gate | direct result |
|---|---|
| coarse mark | `G36=[[4,0],[32,0],[0,0]]`, PSL identity |
| source values | `Q2=[0,0,0,0,0,0,0]`, `Q3=[0,0,0,0,0,0,0]` |
| ten coface values | all five zero in rank-26 `Q4,p=2`, and all five zero in rank-26 `Q4,p=3` |
| hexagon `theta(f)*f` | identity in `A`, `Q2`, and `Q3` |
| hexagon `f*tau(f)*tau^2(f)` at `m=0` | identity in `A`, `Q2`, and `Q3` |
| printed A.18 | `F*E*C*B^-1*A^-1=1` at both primes |
| charming | exponent sums vanish modulo 36 (hence also modulo 4) |
| onto factor replay | generated orders `(23328,504,128,2187)` for `G36, PSL2(8), Q2, Q3` |

The source-order bookkeeping is `|Gamma2|=47,029,248` and
`|Gamma2 x Q3|=102,852,965,376`; the final direct-product step uses the frozen
no-common-quotient Goursat input from the paper proof.

## 3. Frozen artifacts and reproduction

- Producer:
  `search/d972_r07_p2_p3_joint_literal_producer_v1.g`
  - bytes: `20313`
  - SHA-256:
    `598ffdf8fb185e92209da5ac4c59f0d187381e3e22b1e916ab32676203dee3f5`
- Receipt:
  `search/certs/d972_r07_p2_p3_joint_literal_receipt_v1_20260825.json`
  - bytes: `10568`
  - SHA-256:
    `22d9927e49c5ed7d1a0ae6f73628024c835ae0e6527e90e498c83d65e69e5ba5`

Reproduction command:

```powershell
.\gap.ps1 search\d972_r07_p2_p3_joint_literal_producer_v1.g
```

Observed wall time was about 8 seconds.  The run used no NQ, network, git, or
GHA operation.  The terminal marker is

```text
D972_R07_P23_V1_FINAL PRODUCER_CANDIDATE_CHECKER_REQUIRED
```

## 4. Boundary

This receipt is a producer candidate for one fixed finite joint canary.  It is
not independently checked or Lean-verified and makes no arithmetic,
representative-independence, all-972, or cofinal-ladder promotion.
