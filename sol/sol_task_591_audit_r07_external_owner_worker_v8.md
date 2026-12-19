# Task 591: independent adversarial audit of external-owner worker v8

Role: Sol(max), code/protocol/performance auditor only. Do not edit C/Python,
workflows, v220, Task565, or GHA. Read Task587, Luna587, Task584 and all three
v8 source files completely. Write only
sol/sol_reply_591_audit_r07_external_owner_worker_v8.md.

The local environment has no compiler, so this is a static audit plus any
small Python-only reference checks. Do not convert missing compiled evidence
into PASS. Decide whether the v8 trio is genuinely ready for exactly one
compiler-backed gate, and enumerate one finite repair if not.

Audit every Task587 requirement and especially the following suspected
load-bearing paths independently:

- C transactional UNKNOWN_RESOURCE on a genuinely new row: after emitting
  the response, prove it cannot fall through, normalize, allocate or mutate
  the basis; check allocation-failure cleanup and strict-warning compile
  plausibility.
- C hot-loop cost: identify repeated from-zero lead scans, per-trit division,
  per-pair tiny writes or per-offer allocation that would defeat the purpose
  at the audited 36,288/48,384 widths. Require only the obvious bounded
  lookup, monotone-cursor and buffered-response repair; reject unrelated
  optimization work.
- Python response reading: no per-response thread creation, no abandoned
  reader after a timeout, exact short-read looping, and no fixed production
  timeout contrary to v455. The checker itself must still fail finitely.
- Live and resumed ID rules; canonical primary/companion rows; exact
  first-lead normalization; checked durable writes; streaming offset and
  transcript parsing without retaining an offer-sized offset list or record
  list.
- Finalize must actually send CLOSE, validate the complete CLOSED header, EOF
  and exit status, and enforce origins complete plus
  offers = origin_count + 4*accepted and exhausted FIFO.
- Hard-kill resume: after a four-offer manifest and uncommitted offers 5--6,
  the resumed wrapper must skip the four committed campaign IDs rather than
  reoffer ID 1. Check cursor fields at exhaustion; no next field may be
  fabricated.
- Checker deadline must not use a blocking read whose timeout condition
  cannot run. STATS/CLOSE must check the expected status and reserved byte.
  Durable replay must compare pivot/lead/lc/scale and normalized rows, not
  only ID/status/reductions. Cap tests must query STATS after
  UNKNOWN_RESOURCE so hidden mutation is detected. Cover partial-header EOF
  and the terminal malformed/FATAL paths required by Task587.

Also check for any additional deterministic defect. Return exactly PASS,
PASS_AFTER_REPAIR, or FAIL. If repairable, give exact bounded v9 instructions
rather than redesigning the owner. Record byte counts and full SHA-256 hashes.
State explicitly whether a compiler/GHA gate or production integration is
authorized. verified=false.
