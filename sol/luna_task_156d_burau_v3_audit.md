# Luna task 156d — adversarial audit of exact tuple/Schreier v3

Independently audit, but do not modify:

- `search/d972_b4_burau_fiber_v3.py`

Write only `sol/luna_reply_156d_burau_v3_audit.md`.  Do not run local GAP, a
full calibration/campaign, commit, push, or dispatch.  Lightweight static
checks and the built-in Python selftest are allowed.

Return strict PASS/BLOCKER for whether this producer is mathematically exact
and safe to wire to GHA as an independent low-memory route.  Audit at least:

1. tuple multiplication/inversion, permutation convention, finite-field
   arithmetic (especially GF(4)), Burau/A.18 literal blocks, common-word
   replay, and paper-convention defect against v2;
2. proof that the normal-closure loop actually equals `H'`, not a bounded or
   partially closed subgroup, and that all membership/order claims are exact;
3. proof that the projected Cayley traversal is exhaustive and the complete
   Reidemeister-Schreier relator set generates the full kernel; check signed
   edges, section orientation, relator formula, conjugation/normal closure,
   and termination without hidden caps;
4. proof that every one of the 972 fibers is a complete coset of the full
   kernel and no assumed q=5 order/count enters the verdict;
5. calibration binding, receipt/checkpoint integrity, hashes, unique target
   keys, candidate-only semantics, resource-stop behavior, and selftests;
6. practical asymptotic memory/time risks on a standard GHA runner.

Cross-compare critical formulas directly with v2 and cite exact file/line
locations.  Run `py_compile` and `--self-test` only.  If blocked, name the
smallest repair; do not patch it yourself.
