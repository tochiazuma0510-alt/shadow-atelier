# Luna Task673 — close F668-1 input-binding slice only

You are Luna.  Continue the rejected Task666 producer, but implement only the
first independently testable repair slice from F668-1.  This is deliberately
smaller than Task671.

Modify only `search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_673_r07_grade2_prepare_input_binding_slice.md`.  No other edit,
git, GHA, download, checker, workflow, or parallel Python.

Translate—not import—from the pinned grade1-v4 source:

- all exact 18 `INPUT_PINS`;
- the exact dimension constants and `fixed_dimensions()`;
- `_plain_int` and `_validate_input_binding`.

During `ingest_prepare`, independently construct the canonical 18-entry local
receipt by reading those exact repository paths, require each byte/hash pin,
require exact equality with `body.input_manifest`, require its canonical hash
equals `body.input_manifest_sha256`, require
`body.dimensions == fixed_dimensions()`, and require
`paired_lower_presentation_complete is True`.  Remove the unsafe loop that
accepts whatever paths the body declares.  Preserve all existing Task666
gates and output, without claiming F668-2--F668-7 closed.

Add bounded live helper fixtures for: missing/swapped input pin, extra manifest
entry, wrong dimension, wrong manifest SHA, and false presentation-complete.
These fixtures must call the same new input-binding function used by real
ingest.  Run serial `py_compile`, selftest, and the real local prepare replay.

End the reply `READY_FOR_NEXT_F668_SLICE` only if all pass; otherwise
`NOT_READY`.  Candidate only; do not promote the Task666 terminal, and state
F668-2 through F668-7 remain pending.
