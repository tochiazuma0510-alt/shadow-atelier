# Luna task 152 — B3-only checkpointable shard adapter

Role: Luna implementation.  Do not run local GAP.  Do not edit workflows or
perform git operations.

Audit the untracked sharded-v3 files against the currently running, frozen
B3 D972 v2 campaign.  Produce a B3-only, generic-`gap-run.yml` compatible
adapter that can run independent finite shards on GHA without any B4 typed
promotion input.  It must:

* preserve the exact v2 worker/target/calibration/source digests and the
  correct paper multiplication convention;
* partition a pre-registered finite cell or candidate range with a complete,
  non-overlapping shard ledger and an independently checked merge contract;
* never call a local GAP process and never require a new workflow YAML;
* distinguish `A_WITNESS_CANDIDATE`, `EXHAUSTED_THIS_FINITE_SHARD`, timeout,
  and malformed/incomplete receipts; finite exhaustion is never B;
* avoid the existing v3 adapter's impossible B4 hardening gate and any mixed
  B3/B4 terminal claim;
* state exactly how a DMTCP checkpoint artifact can seed the first shard if
  possible, and otherwise give a fresh deterministic shard start.

Reuse existing files only where their bytes are sound; create new versioned
files for semantic changes.  Run only Python/static tests.  Report to
`sol/luna_reply_152_b3_shard_adapter_v2.md` with exact dispatch commands and
hashes.

