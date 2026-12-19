# B3 shard adapter v3 audit and repair

## Verdict

The v2 adapter is suitable only as a resumable producer, not as an
independent finite certificate.  Its ledger records hashes and derived status
bits, but not the candidate/shadow envelopes.  The v2 checker consequently
never opens or replays the payload that supposedly justifies
`A_WITNESS_CANDIDATE` or `COMPLETE_NO_A`.  A forged payload with the expected
envelope status can therefore pass the checker.  This is a real soundness gap,
not merely a missing diagnostic.

The versioned repair is:

* `search/d972_dovetail_b3_shard_adapter_v3.py`
* `search/check_d972_dovetail_b3_shard_adapter_v3.py`
* `search/d972_dovetail_b3_shard_gap_run_v3.g`

The v3 ledger embeds the complete candidate and shadow envelopes and records
the task, candidate and shadow artifact paths plus byte hashes.  The checker
opens all three files, compares each file with the embedded envelope, checks
the task digest, replays cursor/radix bindings, and derives the row status
from the payload.  It rejects a mutation of a payload flag, a zero-fiber list,
the target-key digest, an artifact, or the ledger chain.

This remains a finite B3 shard result.  It cannot establish global B, and the
worker's `payload_sha256` is retained only as a producer claim: the frozen v2
worker hashes GAP's pre-JSON payload text, which cannot be reconstructed from
the parsed JSON without changing that worker.  The v3 checker therefore uses
the exact artifact bytes plus explicit payload consistency checks and does not
pretend that this claim is an independently recomputed proof.

## Findings and exact fixes

1. **Wrapper variables.**  In v2, `D972_B3_SHARD_BUNDLE` and
   `D972_B3_SHARD_OUT` do flow into the Python command, but the wrapper has no
   artifact-root contract and does not record the effective paths.  A custom
   output outside the two workflow upload roots can silently disappear from
   CI artifacts.  v3 uses the explicit preamble variables
   `D972_B3_SHARD_BUNDLE_V3`, `D972_B3_SHARD_OUT_V3`, and
   `D972_B3_SHARD_ARTIFACT_ROOT_V3`.  Python writes
   `d972_b3_shard_artifact_manifest_v3.json` below the latter and refuses an
   output directory outside it.  The manifest names bundle, output, receipt,
   ledger and state paths.  The wrapper overwrites only its exact status file;
   it does not use the v2 broad `rm -f` preamble.

2. **GAP invocation.**  v2 invokes the bare `gap` executable.  That is valid
   on the Linux `gap-run.yml` runner, but it is not the repository's Windows
   `gap.ps1` route.  v3 selects `powershell.exe -File gap.ps1 worker.g` on
   Windows and `gap -q --quitonbreak worker.g` on POSIX.  The receipt records
   `v3_invocation` as `repository-gap.ps1` or `direct-gap`.  The generic GAP
   wrapper is intentionally a Linux CI driver; it calls Python and does not
   claim that PowerShell syntax is portable.

3. **Mode, task and radix.**  The v2 worker checks the task file digest and
   environment mode, but its receipt does not bind every task radix/cursor
   field.  v3 requires the receipt cursor to equal the task's three indices,
   and compares all emitted worker radices with the task radix after the
   worker naming conversion
   `marked_orbit_count = lift_pair_count` and
   `extension_class_count = automorphism_pair_count * defect_count`.  The
   independent checker repeats this from the plan and flat index.  Campaign,
   input, manifest, worker and cell-material identities are checked at both
   producer and checker boundaries.

4. **Payload replay.**  v2 derives `zero_fiber`, `isolated`, `exact_972_fibers`
   and `target_key_count` from a parsed shadow payload, hashes the file, then
   stores only those bits.  Its checker trusts those bits and never reads the
   payload.  v3 stores both envelopes, requires candidate accepted-count and
   advancement consistency, requires the candidate's structural gates, and
   checks the shadow target count, the v1 recipe's sorted-key/LF-terminal
   target-key-order digest, zero-key/index
   lengths and domain, and fiber-vector length.  Row status and every row bit
   are recomputed by the checker.  These are certificate-boundary checks, not
   a reimplementation of the finite group theorem; the independent checker
   still reports `UNKNOWN_NOT_GLOBAL_B`.

   There is also a v2 field-location defect: the frozen worker emits
   `accepted_count` inside `payload`, whereas the v2 adapter reads it from the
   envelope root.  v3 accepts it only from the root when present and otherwise
   binds it to `payload.accepted_count`, then applies the same rule in the
   independent checker.

5. **Suffix merge.**  v2 requires the final `flat_stop` to equal
   `cell_count`, but it silently labels a complete suffix beginning at
   `source_flat > 0` as full-cell exhaustion.  v3 carries `coverage_start` in
   both the merge manifest and each plan, checks equal count/index, half-open
   contiguity and final end coverage, and returns
   `EXHAUSTED_THIS_FINITE_CELL` only for `coverage_start == 0`; otherwise it
   returns `EXHAUSTED_THIS_FINITE_SUFFIX`.  Neither result says anything about
   the unsearched prefix or global B.

## DMTCP checkpoint -> trusted `cell.json` handoff contract

The `.dmtcp` process image is not itself a mathematical cell certificate.  A
SHA-256 of an image proves only which opaque bytes were used.  The extractor
must restart that exact image, replay the source export, and emit a lossless
handoff before the adapter is allowed to read `cell.json`.  The minimum v3
object is:

```json
{
  "schema": "d972-dovetail-b3-cell/v3",
  "campaign_id": "d972-roof-A-semidecision-v2",
  "universe_id": "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2",
  "input_digest": "<fixed manifest input digest>",
  "source": {
    "run_id": "<nonzero decimal run id>",
    "commit_sha": "<commit>", "workflow": "<workflow/job>",
    "checkpoint_manifest_sha256": "<sha256 of sorted lossless image manifest>",
    "images": [{"path":"<relative image path>","sha256":"<64 hex>","size":0}],
    "dmtcp_version": "<version>", "generation": "<generation>",
    "extraction_tool_sha256": "<tool digest>",
    "extraction_status": "CHECKPOINT_RESTART_AND_SOURCE_REPLAY_PASS"
  },
  "source_state_sha256": "<state bytes digest>",
  "source_material_sha256": "<canonical source material digest>",
  "handoff_sha256": "<canonical handoff digest>",
  "source_flat": 0, "checkpoint_cursor": 0,
  "logical_outer_cursor": 0,
  "k": 0, "h_index": 0, "relator_count": 0, "aut_count": 0,
  "kernel_table": [], "q_relators": [], "target_keys": [],
  "table_identity": "<sha256(canonical({k,h_index,table}))>"
}
```

The actual handoff must additionally satisfy: `target_keys` has exactly 972
unique strings; table and relator lengths equal `k` and `relator_count`;
`checkpoint_cursor == logical_outer_cursor == source_flat`; every listed image
exists with the stated byte size and SHA; and the source state/material
digests are over the exact lossless bytes/canonical material used to populate
the object.  The extractor must publish the sorted manifest and its digest,
not infer a cursor from a heartbeat or a stale status file.  Missing provenance,
failed restart/replay, an image mismatch, or a cursor mismatch is
`UNTRUSTED_CELL_HANDOFF` and is terminal for this finite run.  The v3 adapter
implements these fail-closed checks before loading the plan.

## Merge item contract

Each v3 merge item must contain `plan`, `state`, `ledger`, `artifact_root`, and
the trusted v3 `cell` path.  `artifact_root` is the output directory relative to which
the row's `task_path`, `candidate_path`, and `shadow_path` are resolved.  A
merge manifest has schema `d972-dovetail-b3-merge/v3`, a numeric
`coverage_start`, and a shard list whose plans share the same cell/table and
radix identities.  The workflow must upload both the configured `out_dir`
and `ci/out`; the emitted artifact manifest is the authoritative bridge when
those roots differ.

## Checks performed

Only Python AST parsing and the two versioned self-tests were run:

```text
B3_SHARD_ADAPTER_V3_SELFTEST_PASS payload_replay=required suffix=typed
B3_SHARD_CHECKER_V3_SELFTEST_PASS envelope_payload_artifact_merge
```

No GAP process, local finite-group calculation, DMTCP restart, or CI dispatch
was run.  Thus the implementation is cross-checker-ready but not a claim that
the finite B3 campaign has been executed.
