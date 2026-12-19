# Luna report: exact truncated Magnus lane (B4-A)

## Result

No terminal B4-A witness was found at degrees 2, 3, or 4.  The exact
two-sided truncated-algebra search is all-pass at those degrees, so its
proper status is `ALLPASS_GRADING_UNKNOWN`; this is not a B4 conclusion.
Degree 5 was attempted twice and hit the bounded wall-clock cap without a
receipt (`exit 124`, first cap 900049 ms, corrected-artifact cap 1800071 ms).
No d=5 JSON or stderr was produced and no worker process remained.  Thus d=5
is `UNKNOWN_RESOURCE`, not an all-pass result.

| d | monomials in T_d | ideal rank | quotient dimension | relator failures | rho^5 failures | norm defects |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 43 | 27 | 16 | 0 | 0 | 0/972 |
| 3 | 259 | 233 | 26 | 0 | 0 | 0/972 |
| 4 | 1555 | 1524 | 31 | 0 | 0 | 0/972 |

The lossless producer receipt is
[`d972_b4_magnus_ideal_v1_20260816.json`](../search/certs/d972_b4_magnus_ideal_v1_20260816.json)
(SHA-256 `25dfc4fe46268b9b41fa81ed68f50a3820a0a6e982780a376f3eadf34eda2f1d`).
The independent replay is
[`d972_b4_magnus_check_v1_20260816.json`](../search/certs/d972_b4_magnus_check_v1_20260816.json)
and reports `UNKNOWN_ALLPASS_CONTINUE` (checker exit 2 by design).

## Exact input and binding gates

The archived corrected word/key artifact passed the existing independent
checker.  Its canonical rows digest is `283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930`,
its file SHA-256 is
`564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9`, and
the frozen tuple digest is
`32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`.
The input snapshot is
[`d972_b4_p2_magnus_input_v1_20260816.json`](../search/certs/d972_b4_p2_magnus_input_v1_20260816.json)
(SHA-256
`caef3c6735678e1b87bc427791d4c96474d6a4c566d4078a8fafd89742c7d2c8`).
Its exact frozen digests are relators
`12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e` and
target keys
`9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`.

The initial downloaded GHA artifact had GAP's empty-list/string defect at
rows 1 and 892 (`""` instead of `[]`).  Those two rows were normalized only
while constructing a temporary input; the final receipt binds the corrected
archived artifact above, which contains proper empty lists.  Roof rows are
bound by exact `(target-key, F2-word)` pairs.  Duplicate words are allowed
(there are 486 distinct words among 972 rows); duplicate pairs are rejected.
The checker independently lifts F2 `v` to U_M generator 4 and includes the
regression `lift([1,2,-2])=[1,4,-4]`.

## Construction and soundness

For each d the producer uses

\[
 T_d=\mathbb F_2\langle X_1,\ldots,X_6\rangle /
       (\text{all monomials of length}>d),
 \qquad x_i\mapsto1+X_i.
\]

It evaluates inverses by the exact finite geometric series
`(1+X_i)^(-1)=sum_(k=0)^d X_i^k`, computes `E(r)-1` for every one of the
158 U_M relators, and closes the rows under every left and right monomial
multiplier.  The receipt records the complete row-space basis as hexadecimal
bitsets in the fixed monomial order (degree first, then lexicographic), so a
quotient basis is the complement of the recorded pivots.  Multiplication is
concatenation followed by truncation and row reduction; the six generator
matrices are left multiplication by the corresponding `1+X_i` residues.

The independent checker uses set-valued monomial polynomials and lowest-pivot
Gaussian elimination, rebuilds the entire two-sided ideal, proves mutual span
with every receipt basis, re-evaluates all relators, rho^5, and all 972 norms,
and replays the compact 36-point word/key model.

The finite-image implication is sound even though the Magnus kernel need not
be rho-stable.  A nonzero norm image under
`phi: U_M -> (T_d/I_d)^×` would already show that norm word is nontrivial in
U_M.  Since rho^5 is gated, the admissible rho-stable finite-index core is
`K = intersection_(i=0)^4 rho^i ker(phi)`, equivalently the kernel of the
diagonal map into `H^5`; it lies inside `ker(phi)`, so the same nontrivial
norm survives.  Here no nonzero image occurred through d=4.

## Reproduction

```powershell
python -B search/check_d972_b4_word_key_artifact_v1.py search/certs/d972_b4_word_key_artifact_v1_20260816.json
python -B search/d972_b4_magnus_ideal_v1.py --degree 2 --degree 3 --degree 4 `
  --input search/certs/d972_b4_p2_magnus_input_v1_20260816.json `
  --artifact search/certs/d972_b4_word_key_artifact_v1_20260816.json `
  --output $env:TEMP\d972_b4_magnus_receipt.json
python -B search/check_d972_b4_magnus_ideal_v1.py `
  --receipt $env:TEMP\d972_b4_magnus_receipt.json `
  --input search/certs/d972_b4_p2_magnus_input_v1_20260816.json `
  --artifact search/certs/d972_b4_word_key_artifact_v1_20260816.json `
  --output $env:TEMP\d972_b4_magnus_check.json
```

The corrected producer is
[`d972_b4_magnus_ideal_v1.py`](../search/d972_b4_magnus_ideal_v1.py), SHA-256
`b981b4a3844d7399044505352a04dc592b9c9e7597f1d25be9f60b318523744d`; the
independent checker is
[`check_d972_b4_magnus_ideal_v1.py`](../search/check_d972_b4_magnus_ideal_v1.py),
SHA-256 `047fb075d07e2e0e6f27c596f975fdf2a76ba0b3256e682b058ae18f71acf4c4`.

## Reassignment: finite-simple target covers v3

The canonical v2 finite-image lane is implemented in
[`d972_b4_gquotient_covers_v3.g`](../search/d972_b4_gquotient_covers_v3.g)
(SHA-256
`41d061c18a35e44b58693524cff45e2e21f5219df99d71b90693f856728e7503`).
Its closed numeric targets are PSL2(11), SL2(11), PGL2(11), PSL2(13),
SL2(13), M11, and PSL3(3), with expected orders 660, 1320, 1320, 1092,
2184, 7920, and 5616. Defect receipts retain schema
`d972-b4-finite-image/v2` for the independent checker; zero epimorphisms and
all-pass batches remain UNKNOWN.

The quote-free wrapper
[`d972_b4_gquotient_covers_selftest_v3.g`](../search/d972_b4_gquotient_covers_selftest_v3.g)
(SHA-256
`1e40f6a77248d8738a83a248a63254a645f8cfb9c485fb71163819c45245509e`) passed
the GAP constructor/order/permutation-copy selftest for all seven targets and
the canonical source, relator, roof, target-key, and rho digests. Reproduce:

```powershell
.\gap.ps1 search\d972_b4_gquotient_covers_selftest_v3.g
```

The run ends with `B4_GQ3_SELFTEST_FINAL_MARKER status=PASS`; no target
`GQuotients` enumeration was performed by this selftest.
