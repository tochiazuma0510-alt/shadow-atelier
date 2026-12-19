# Task696 reply

Task693's two blockers are repaired without changing the accepted prepare
semantics.

1. `packed_first_nonzero` now validates every supplied byte before any early
   first-nonzero return. The live `[1,81]` counterexample rejects.
2. Each of the eight files reopened by `scan_old_rows` is now hashed and
   counted during the same sequential row reads used for lead extraction.
   EOF count and SHA-256 are compared to the typed receipt, with the existing
   before/after file-identity checks retained. There is no third pass or
   retained matrix.
3. The lead summary is one production helper shared with fixtures. The live
   duplicate produces rows `[0,1]`, count one, digest
   `c557517d6dc6bb786415d3467e8f04fba0d8084ef3b64c01ee3b5abf592e6bc6`,
   and false echelonicity. The coefficient-two input produces one bounded
   nonnormalization example and false echelonicity.

Serial `py_compile` and the full bounded selftest passed. The old-row fixture
now reports four rejection cases, one duplicate, and one nonnormalization.
The Task690 mutation matrix and prior gates remain unchanged.

The real serial replay passed in 6.347734400012996 seconds with peak RSS
296,259,584 bytes. Its 2,014-row census and four Task692/693 digests remain
exactly unchanged: global
`1be9a7a806fbb70f5d9825d865004b049d8c0d092a840a0c31ce951b4d5976ee`,
coefficient-one
`37b054b104688d71d9ee6f3bf356bc06a3e8915156b18ca22c68b86cdb3f91e1`,
duplicates
`37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`,
and local leads
`b770c161cf5e3628e0628367b1fd16f59008066dd3d2a361b29710514578f68a`.
Global echelonicity remains true.

Candidate only, `verified=false`. No block ingest, checker, workflow, generic
hardening, git, GHA, dispatch, commit, or push was used.

READY_FOR_SOL_OLD_ROW_REAUDIT
