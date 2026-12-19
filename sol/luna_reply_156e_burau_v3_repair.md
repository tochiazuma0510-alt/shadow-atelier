# Luna reply 156e — v3 fail-closed repairs

Modified exactly:

- `search/d972_b4_burau_fiber_v3.py`
- `sol/luna_reply_156e_burau_v3_repair.md`

Repairs applied:

1. Every replayed common word is now checked with the exact Schreier section
   and kernel, and execution fails immediately unless it lies in the computed
   `H'`.  The receipt records this checked fact as `true`.
2. q5 admission now authenticates q3/q4 receipts against the executing
   producer's SHA256, exact v3 schema/final marker/status/q/a, all frozen
   artifact/row/target/tuple/semantic digests, generator and A.18 orders,
   exact presentation evidence and counts, complete kernel evidence, ordered
   unique 972 keys/indices, exact calibration orders, and every size-8,
   one-identity/seven-nonidentity fiber.  Accepted q3/q4 receipt file SHA256
   values are embedded in the q5 receipt.
3. Selftest negative fixtures cover wrong schema, source hash, duplicate key,
   incomplete evidence, wrong row index, wrong row count, and aggregate-only
   forged calibration JSON.

Checks:

- `py_compile`: pass
- `--self-test`: pass
- negative fixtures marker:
  `D972_B4_BURAU_V3_NEGATIVE_FIXTURES_PASS`
- selftest marker: `D972_B4_BURAU_FIBER_V3_SELFTEST_PASS`
- authorized-file trailing-whitespace check: pass
- `git diff --check` was run; it reports only pre-existing trailing whitespace
  in unrelated `search/probe/wac_v1/scan_out.txt`.
- final producer SHA256:
  `0508555B22747EB9E4A8C614ABA6AB7B4217E85E8C285F640C50F70906CB24AD`

No local GAP/full calculation, workflow, git, commit, push, or dispatch was
run. Resource/candidate/UNKNOWN semantics were left unchanged.
