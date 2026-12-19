# Luna task 156e — repair the two v3 audit blockers

Read `sol/luna_reply_156d_burau_v3_audit.md` and repair only the identified
fail-closed defects in:

- `search/d972_b4_burau_fiber_v3.py`

Write only `sol/luna_reply_156e_burau_v3_repair.md`.  Do not create a workflow,
run a full calculation/local GAP, commit, push, or dispatch.  Lightweight
Python tests are allowed.

Required repairs:

1. Every one of the 972 common-word tuple evaluations must be required to lie
   in the exactly constructed H' before a row or terminal receipt is accepted.
   Recording a boolean is insufficient.  Keep the exact roof/key replay gate.
2. A q=5 unlock must strongly authenticate both q=3 and q=4 receipts.  Require
   the exact v3 schema/final marker/status/q/a; current producer source SHA256;
   all frozen word/row/target/tuple/semantic digests; generator and A.18 order;
   exact complete-presentation evidence flags/counts; 972 ordered unique target
   keys and row indices; exact calibration orders/counts; and every complete
   size-8/one-identity fiber.  Bind the accepted calibration file SHA256 values
   into the q=5 receipt.  A minimal/forged JSON with only aggregate fields must
   fail.
3. Add lightweight negative fixtures for wrong schema, source hash, duplicate
   key, incomplete evidence, wrong row index/count, and aggregate-only forged
   calibration.  Keep all resource/candidate/UNKNOWN semantics unchanged.

Run `py_compile`, `--self-test`, the new negative fixtures, and `git diff
--check`; report the final source hash and exact modified files.
