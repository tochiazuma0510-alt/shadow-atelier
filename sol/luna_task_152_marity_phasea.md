# Luna task 152 — M-ARITY phase A exporter

Role: Luna implementation.  Do not run local GAP.  Do not edit workflows or
perform git operations.

Implement the smallest versioned, GHA-ready phase that removes the presently
recoverable M-ARITY blockers described in
`sol/luna_reply_152_marity_assets_v1.md`:

1. freeze the four canonical strand-forgetting maps `p_i:PB4->PB3` with exact
   six-to-three signed generator images and a helper-independent Python
   checker;
2. add a GAP exporter which reuses the canonical K9/S4 construction to emit
   lossless `XM/YM` (and component) permutation images, orders, markings,
   relator replays, and a replayable named-intersection proof for
   `M=K^(9) intersect N_S4`;
3. keep `M` typed as a PB3 target and keep `C_M`/the future refinement typed
   separately—never set the stale `M_binding.B4_stable=true` field;
4. include selftests that need no GAP and an exact generic `gap-run.yml`
   dispatch recipe for the production export.

Do not pretend this phase supplies the missing PB4 `7^41` PC presentation or
972 full fibers.  Fail closed and label that next dependency exactly.  Write
the report to `sol/luna_reply_152_marity_phasea.md`.  Versioned implementation
files named in that report are in scope.

