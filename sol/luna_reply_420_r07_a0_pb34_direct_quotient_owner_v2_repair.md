# Luna reply 420 — R07 A0 PB34 direct-quotient owner v2

Status: IMPLEMENTED / BOUNDED-GATES-PASS.  Task419 v1 remains NO-GO and was
not modified or dispatched.  The v405 addendum superseded the old shortlex
instruction and was incorporated before handoff.

Implemented in the four authorized outputs:

- `search/d972_r07_a0_pb34_direct_quotient_owner_v2.py`
  (`23848` bytes, SHA-256
  `1c028c1fb2b19cf15b4818ed5fe20b6df3ea90b321f1360eab29c10c7c7e5006`):
  task413-pinned bootstrap; corrected PB4 `z` prefixes, canonical kappa/H0
  representative and retained z^2 tau; occurrence-tagged 44-seed queue with
  four prefix-conjugated actors; occurrence ancestry; post-closure physical
  aggregation; v404 six-action support accumulator with `t=g*h^-1`; and
  atomic full-echelon checkpoint/resume state for both owners.
- `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v2.py`
  (`4695` bytes, SHA-256
  `f201ad2009d58e6e86a49dc679c45a96247b6cac3807539c5d977af39e3c5909`):
  helper-nonshared bounded replay gates for PB3/PB4 split, corrected Tietze
  prefixes, six action words/support orientation, tau canary and artifact
  claim boundary.
- `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v2.g`
  (`2722` bytes, SHA-256
  `cda08f9b5de4cecf9a95c77bd5af5455979d8c417e25ca9067fa264b10fb8ebe`):
  full producer/checker pins, live `tee` logs, checkpoint artifact path and
  fail-closed checker invocation.
- This reply file.

Bounded commands and results:

```text
python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v2.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v2.py
  PASS
python -B search/d972_r07_a0_pb34_direct_quotient_owner_v2.py --mode FIXTURE
  R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V2 FIXTURE_PASS
python -B crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v2.py --self-test
  R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V2_PASS wall_seconds=0.111579 gates=4
```

No heavy local production run, GHA dispatch, commit, push, workflow edit, or
v1 patch was performed.  The GHA production ceiling is configured at
`9000` seconds and `5.7 GB` RSS; there is no honest empirical wall-time
estimate without running the production selector.  The selector is
positive-first and fail-closed: until v403 strict positive replay or an
independent exhausted negative replay is executed, its terminal is
`UNKNOWN_RESOURCE`/`UNKNOWN`, with all fake/Ihara/lift/common-word claims
false.  The v405 occurrence queue itself has no arbitrary conjugator-length
cap; only resource limits can interrupt it.
