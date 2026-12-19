# Task676 reply

F668-2 is complete in the Task673 producer. The generic blob loop was replaced
by thirteen typed calls to one production validator: residual `(1,24192)`, old
lower ranks `(505,503,503,503)` at width `6056`, old lifted grade at width
`72576`, and four packets `(8232,18144)`.

The validator requires the exact six-key receipt, plain integer dimensions and
byte count, positive four-divisible width, the exact base-3 encoding label,
content-addressed safe basename, exact typed byte count, stable size/mtime/file
identity, serial SHA-256, exact EOF, and packed bytes at most 80. Blob contents
are not retained.

Serial `py_compile` passed. The production-helper selftest passed with 11 live
rejections covering key shape, boolean/inexact dimensions, encoding, unsafe
filename, typed rows/width, short/trailing files, digest, and byte 81. The race
mutation was reported as `SKIPPED_NONDETERMINISTIC`. One real prepare replay
passed with terminal `TASK554_PREPARE_PRODUCER_INGEST_READY` and authenticated
188,958,668 bytes.

F668-3 through F668-7 and the actual row-lead scan remain pending. This is a
candidate only; `verified=false`, and no promotion is claimed. No checker,
workflow, proof, git, GHA, download, or parallel Python was used.

READY_FOR_NEXT_F668_SLICE
