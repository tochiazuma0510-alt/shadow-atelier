# Luna task 157l — matrix common-word/H' runtime failure root cause and repair

Role: Luna implementation/root-cause investigator. Do not run local GAP, dispatch GHA, or perform git operations.

Allowed writes only:

- `search/d972_b4_burau_matrix_v1.g`
- `search/check_d972_b4_burau_matrix_v1.py`
- `.github/workflows/d972-burau-matrix-v1.yml`
- `sol/luna_reply_157l_matrix_commonword_repair.md`

## Runtime evidence

Hardened GHA run `32046542833` failed both q3/q4 calibration jobs. q4 reached exact `H`, `H'`, `K`, then stopped with:

`Error, matrix56: common word outside H' row 2`

The earlier pre-contract q5/a4 runs nevertheless reported all-pass. Those results are not admissible until this mismatch is resolved.

## Required investigation

1. Reproduce the failure by static/small Python reasoning if possible; do not launch local GAP.
2. Independently inspect all 972 frozen signed representative words. Compute free-group exponent sums and determine whether each literal word is in `F2'`, or only its roof coset has a commutator representative.
3. Audit signed-word evaluation order/orientation in the GAP matrix producer against the frozen word artifact, roof projection, `paperprod` convention, and the independent checker. A q3/q4 calibration failure may be an evaluator-order bug rather than a mathematical nonmembership.
4. Determine the exact semantic object that the fiber must enumerate: elements of `H'` above the target key, not an arbitrary coset built from an `h0` outside `H'`.
5. If a roof-kernel correction is required to choose an `H'` representative, construct it exactly and prove the enumerated coset is the full fiber. Do not merely remove the membership gate.
6. Repair producer/checker/workflow as necessary. Retain the honest source/evidence contract and add a negative self-test for the discovered failure mode.
7. Explain whether the old q5/a4 result (all 972 rows, fiber 15000, identity count 20) remains mathematically meaningful, becomes invalid, or can be transformed into the corrected fiber result without rerunning.

Run only static/Python self-tests, compile/help, YAML parse, hashes, and `git diff --check`; no full GAP campaign. Write a fail-closed verdict and exact line pins to the specified reply.

