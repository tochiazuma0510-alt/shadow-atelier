# Luna Task676 — close F668-2 typed blob-receipt slice

Continue the Task673 producer and implement only F668-2.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_676_r07_grade2_prepare_typed_blob_slice.md`.  No checker,
workflow, proof, git, GHA, download, or parallel Python.

Translate—not import—the grade1-v4 `_plain_int` and exact typed
`validate_blob_receipt` semantics.  Replace the generic receipt loop by 13
typed calls with these required dimensions:

- residual: 1 row, width 24,192;
- old lower: ranks 505/503/503/503, width 6,056;
- old lifted grade: the same ranks, width 72,576;
- four packets: 8,232 rows, width 18,144.

Require the exact six-key receipt shape, plain integer rows/width/bytes,
positive width divisible by four, encoding
`base3-four-trits-per-byte`, safe content-addressed basename, exact expected
bytes, before/after size+mtime+file identity stability, serial SHA-256, exact
EOF, and `byte<=80`.  Do not retain blob contents.  Preserve Task673 input
binding and all other existing gates.

Use tiny temporary files through this exact production validator to red-light
wrong key shape, boolean/inexact dimensions, wrong encoding, unsafe filename,
wrong typed rows/width, short/trailing content, bad digest, byte 81, and a
changed-file condition if deterministically fixtureable.  Report skipped race
mutation separately.  Run serial py_compile/selftest and one real prepare
replay.

End the reply `READY_FOR_NEXT_F668_SLICE` on success or `NOT_READY` on a
concrete failure.  F668-3--F668-7 and actual row-lead scan remain pending;
candidate only, `verified=false`.
