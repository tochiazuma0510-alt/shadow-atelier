# Sol(max) Task691 — final audit of producer prepare envelope F668-1--7

Audit the cumulative producer after Task690 against F668-1 through F668-7,
using the accepted slice audits Task675/677/679/687/689.  Write only
`sol/sol_reply_691_audit_r07_task690_prepare_envelope.md`; no code/GHA/git or
200 MB replay.

Run bounded serial syntax/selftest/static checks.  Confirm the new canonical
HEAD/body validator and all ten envelope mutations are live, the five record
mutations close rank/attempt/FIFO/actor-order coverage, exact counters and
pair totals have correct meanings, serialized body bytes are dropped before
blob streaming, and elapsed/peak-RSS reporting is honest on this platform.
Check no accepted prior slice regressed.  Do not judge the deliberately
pending actual row-lead scan or independent checker, and request no unrelated
hardening.

End exactly `PASS_PREPARE_PRODUCER_ENVELOPE` or
`FAIL_PREPARE_PRODUCER_ENVELOPE`, with `verified=false` and no v220 numerator
change.
