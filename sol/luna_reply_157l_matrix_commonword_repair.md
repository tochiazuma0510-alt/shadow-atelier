# 157l matrix common-word/H' repair audit

## Verdict

PASS for the fail-closed repair.  The hardened q3/q4 stop was detecting a
wrong semantic premise, not a signed-word evaluation-order error.  The
producer now treats the frozen signed word as a roof/key binding and obtains
the fiber representative independently inside `H'`; it still fails closed
if that exact representative or its projection is invalid.  No GAP, GHA, or
git operation was run.

## Root cause

The frozen artifact has 972 rows.  Independent free-group abelianization of
the literal two-generator words gives nonzero exponent pairs for 956 rows.
In particular row 2 has exponent pair `(-4,-8)` (and signed length 18), so
that literal word cannot be in `F_2'`: a commutator subgroup word has zero
abelianization.  The remaining 16 zero-pair words are only necessary-condition
survivors; this audit does not infer literal membership from zero pair.

Thus the former producer test `D972Mcommon in D972MHP` was invalid.  These
artifact words are representatives used to bind the frozen roof/key; they are
not all literal representatives of the derived subgroup.  The removed test
was the direct cause of `common word outside H' row 2`.

The evaluation orientation is not the cause.  GAP's
`D972MWordEval` multiplies positive letters left-to-right and inverses
negative letters; the independent Python `eval_word` does the same
`pprod(out, power)` order.  Every row passes direct roof replay and the
stored-key roof replay in the checker self-test.  The `paperprod`/roof
convention therefore agrees; only the membership assumption was wrong.

## Exact corrected fiber

For each row the producer evaluates the source word only to obtain its roof
and checks that roof against the frozen key (`search/d972_b4_burau_matrix_v1.g:151-153`).
It then computes

`h0 := PreImagesRepresentative(D972Mpip, D972Mroof)`

and fail-closes unless `h0` is in `D972MHP` and projects back to exactly the
target roof (`:154-156`).  With `K = Kernel(D972Mpip)`, whose elements are
enumerated exactly, the row fiber is `h0*K` (`:157-167`).  Because `h0` is in
`H'`, `K` is the kernel of the faithful roof projection restricted to `H'`,
and the projection image is gated as the full roof derived image, this is the
full set of `H'` elements above that target roof—not an arbitrary coset built
from the frozen word.  The receipt now states this explicitly at `:181` via
`source_word_role`, `common_word_provenance`, and `fiber_reconstruction`.

The checker requires that source-role metadata at
`search/check_d972_b4_burau_matrix_v1.py:558-560`, independently replays all
972 roof/key pairs, validates the supplied `h0` matrix as an `H'` element with
the target roof, and enumerates the reconstructed kernel/coset.  It does not
silently reinterpret the literal source word as an `H'` element.

## Negative regression

The checker self-test now computes all 972 free-abelianization pairs and
requires row 2 to remain `(-4,-8)` with exactly 956 nonzero pairs
(`search/check_d972_b4_burau_matrix_v1.py:763-768`).  This is a real frozen
artifact regression against restoring the invalid literal-word/H' gate, not a
fabricated matrix fixture.

Observed static checks also confirm that the old `common word outside H'`
gate is absent, while the exact `PreImagesRepresentative`/membership/
projection gate remains present.

## Historical q5/a4 result

The pre-contract q5/a4 receipt is a historical candidate only:

`status=UNKNOWN_BURAU_SPECIALIZATION_ALLPASS`, `row_count=972`,
`kernel_order=15000`, row 2 `fiber_size=15000`, with identity/nonidentity
counts `20/14980`.  Its text says `h0 matrix times enumerated
kernel_generators`, so the numbers may be numerically related to the intended
`h0*K` fiber.  However, it has no current `source_word_role`, algorithm
evidence, or exact-kernel canary, and was not independently checked under the
repaired source/evidence contract.  It therefore cannot be promoted or
transformed by bookkeeping; a fresh producer run and independent receipt
check are required.  The historical all-pass remains UNKNOWN/candidate, not a
cross-checked result.

## Static evidence

Commands run:

```text
python -m py_compile search/check_d972_b4_burau_matrix_v1.py
python search/check_d972_b4_burau_matrix_v1.py --self-test
git diff --check
```

The Python compile and self-test passed:

```text
D972_B4_BURAU_MATRIX56_SOURCE_WORD_ROOF_ONLY_NEGATIVE_PASS row=2 exponent=(-4,-8) nonzero=956
D972_B4_BURAU_MATRIX56_CHECKER_SELFTEST_PASS
D972_B4_BURAU_MATRIX56_CHECKER_FINAL_MARKER status=PASS
```

`git diff --check` reported only pre-existing trailing whitespace in
`search/probe/wac_v1/scan_out.txt` (lines 11-15), outside this task's allowed
files.  Final SHA-256 values for the repaired files are recorded below after
the reply was written:

- `search/d972_b4_burau_matrix_v1.g`: `77b63ac227464ed514019ffecd366359423853a078894230cbc174b911503467`
- `search/check_d972_b4_burau_matrix_v1.py`: `724f5cae07b1e99c30185c425e9860078c7185e3398b4239623a7876d11fe4d3`

