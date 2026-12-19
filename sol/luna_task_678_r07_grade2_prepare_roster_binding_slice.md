# Luna Task678 — close F668-3 character/origin/packet bindings

Continue the Task676 producer and implement only F668-3.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_678_r07_grade2_prepare_roster_binding_slice.md`.  No checker,
workflow, proof, git, GHA, download, or parallel Python.

Factor one production semantic validator, used by real ingest and tiny
fixtures, that requires:

- four old blocks and four packets in character order
  `[[0,0],[0,1],[1,0],[1,1]]`, with matching `character_index`, old-block
  character, and record character;
- exact old origin ranges `[0,2064]`, `[2064,4120]`, `[4120,6176]`,
  `[6176,8232]`, computed by a cursor rather than trusted literals;
- exactly 8,232 origins, each a dict with `id` equal to its list index, and
  recomputed canonical origin digest;
- every packet's ordered character, `origin_count=8232`, and
  `origin_sha256` equal to that recomputed digest before its already typed blob
  validation.

Preserve the Task673 and Task676 gates exactly.  Add live mutations for old
block swap/index/character, record character, origin range, origin id/digest,
packet swap/character/count/digest.  Run serial py_compile/selftest and one
real prepare replay.

End `READY_FOR_NEXT_F668_SLICE` or `NOT_READY`.  F668-4--F668-7 and actual
row-lead scan remain pending; candidate only, `verified=false`.
