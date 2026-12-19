# Luna reply 156d — final re-audit after 156e

## Verdict: PASS

The two blockers recorded in the original 156d audit are closed in the
current v3 producer.  This is a static/lightweight audit only: no full q5
run, local GAP, git, GHA, commit, push, or dispatch was performed.

## B1 closure — common-word membership is enforced

For every ordered frozen row, the producer evaluates the common word in the
constructed tuple group, checks the frozen roof/key replay, and computes exact
membership in the Schreier section times the enumerated kernel
(`search/d972_b4_burau_fiber_v3.py:762-768`).  Crucially, line 769 now uses
`require(common_word_in_hprime, ...)`; a false membership value raises before
the row is scanned or included in a receipt (`:769-795`).  The row receipt
retains the checked boolean at `:786-789`, and calibration admission requires
that field to be exactly `True` for all 972 ordered rows (`:698-715`).

Thus the old “recorded but unchecked” defect is repaired: no candidate,
all-pass, or calibration receipt can be produced after a common-word H'
failure.

## B2 closure — q5 calibration admission is strongly bound

The q5 path computes the executing producer's source SHA and the accepted
q3/q4 file SHA values before admission (`:724-744`).  `calibration_ok` now
requires all of the following:

- exact schema/final/status/q/a, current source SHA, frozen word/artifact-row/
  target/tuple/semantic digests, semantic record, generator order, and A.18
  pair order (`:638-670`);
- exact roof/projection/H/H'/kernel/quotient orders and row count, plus the
  exact algorithm and common-word provenance (`:659-670`);
- complete presentation evidence: seed, closure/theorem flags, positive
  rounds and generator count, projected-section completeness, exact Schreier
  edge formula, kernel completeness, and no bounded/random search
  (`:672-696`);
- exactly 8 distinct serialized kernel elements and valid serialized kernel
  generators (`:688-697`);
- all 972 rows in order with exact frozen target key and word digest, exact
  row index, `common_word_in_hprime=True`, fiber size 8, defect counts 1 and
  7, serialized representative/matrix evidence, a digest-shaped fiber
  digest, and unique target keys (`:698-715`).

Invalid q3/q4 admission emits only `UNKNOWN_RESOURCE` and returns nonzero
(`:730-743`).  On successful q5 admission, both accepted calibration file
SHA256 values are embedded in `calibration_gate.accepted_receipt_sha256`
(`:744`, `:811-839`).

## Negative fixtures

The lightweight selftest exercises and rejects wrong schema, source hash,
duplicate key, incomplete evidence, wrong row index, wrong row count, and an
aggregate-only forged calibration (`:882-913`).  It emits
`D972_B4_BURAU_V3_NEGATIVE_FIXTURES_PASS` before the ordinary selftest marker
(`:914-916`).

## Checks and hash

Executed without a full calculation:

- `python -B -m py_compile search/d972_b4_burau_fiber_v3.py`: PASS.
- `python -B search/d972_b4_burau_fiber_v3.py --self-test`: PASS, with
  `D972_B4_BURAU_V3_NEGATIVE_FIXTURES_PASS` and
  `D972_B4_BURAU_FIBER_V3_SELFTEST_PASS`.
- Static field/path audit: PASS for all B1/B2 bindings and all seven required
  negative fixtures.

Current producer SHA256:

`0508555b22747eb9e4a8c614aba6ab7b4217e85e8c285f640c50f70906cb24ad`

Only this authorized reply was updated.  Remaining uncertainty is runtime
resource/time behavior of the exact 367,416-section, kernel, and 972-fiber
calculation; resource exceptions remain fail-closed as `UNKNOWN_RESOURCE`.
