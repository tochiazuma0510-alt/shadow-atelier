# Sol(max) Task677: Task676 F668-2 typed-blob audit

## Verdict

`verified=false`

The narrow F668-2 typed-blob slice passes.  This does not promote the Task666
terminal: the nondeterministic race fixture and F668-3 through F668-7 remain
outside this audit.  No 200 MB replay, code edit, GHA, git, workflow, artifact,
or v220 change was performed; the first-rung numerator remains `1/6`.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | 15,026 | 162 | `b90b5d50a404e494dfe1555112e9be47f2520931b27e9a2c87f547121754a4a9` |
| `sol/luna_task_676_r07_grade2_prepare_typed_blob_slice.md` | 1,646 | 33 | `8a2ea74514eb40983ad6d45a6d24015e0506227f302ce83fa0bd50340a74a70e` |
| `sol/luna_reply_676_r07_grade2_prepare_typed_blob_slice.md` | 1,283 | 25 | `f9c8d3b8c2172062f156cb3376302d9a010db32d1e924ca57ec07f78cec25a1f` |
| accepted Task675 reply | 3,540 | 66 | `76e4ea7d3496ef7b3aa151ab07c7338f8ca15e01940e84d16cc90b552141fcbe` |

## Exact typed dispatch

`ingest_prepare` calls `authenticate_prepare_blobs` once at line 144.  A
bounded call-recording pass over the fixed body metadata, with the blob
validator replaced only by a recorder, produced exactly these 13 calls in
order:

| family | calls | expected rows | expected width |
|---|---:|---|---:|
| residual | 1 | `1` | 24,192 |
| old lower | 4 | `505,503,503,503` | 6,056 |
| old lifted grade | 4 | `505,503,503,503` | 72,576 |
| packets | 4 | `8232,8232,8232,8232` | 18,144 |

These are the four static production call sites at lines 102, 105, 106, and
107 expanded over the fixed four old blocks and four packets.  Every actual
receipt in the fixed body has the corresponding rows, width, and exact byte
count `rows*(width/4)`.

## Production validator

The shared validator at lines 76--100 enforces:

- exactly the six keys `file,bytes,sha256,rows,width,encoding`;
- plain, non-boolean integer expected dimensions and receipt rows, width, and
  byte count; positive width divisible by four;
- equality with the typed expected rows/width and exact byte arithmetic;
- encoding exactly `base3-four-trits-per-byte`;
- a safe basename matching the content-addressed ASCII form and the same
  lowercase 64-hex digest in both filename and receipt;
- initial exact file size, serial 1 MiB reading to EOF, SHA-256 equality, and
  rejection of every packed byte above 80;
- unchanged size, `mtime_ns`, and file identity (`st_ino`) after the scan.

The loop retains only the current chunk and hash/count state.  The validator
has no data return or accumulation path, so blob contents are not retained.
The deliberately nondeterministic concurrent-replacement fixture is reported
as `SKIPPED_NONDETERMINISTIC`, exactly as allowed by Task677; the live
before/after gate itself remains present.

## Live mutation coverage

`blob_fixture` invokes the same `validate_blob_receipt` used by production:
one accepted baseline and one loop call site covering all 11 mutations.  The
selftest reported `blob_mutations=11`.  Static inspection confirms the
mutations and their live rejection branches:

1. missing receipt key;
2. boolean receipt rows;
3. non-integral receipt width;
4. wrong encoding;
5. escaping/unsafe filename;
6. wrong typed row expectation;
7. wrong typed width expectation;
8. short file;
9. trailing byte;
10. wrong digest;
11. packed byte 81.

The first seven reach exact shape/semantic gates, short/trailing data reach
the size/EOF boundary, wrong digest reaches the streaming SHA gate, and byte
81 reaches the streaming canonical-byte gate.  None is a toy validator.

## Task673 regression and bounded checks

Task673's literal 18-pin `local_input_receipt`, whole-manifest/canonical-SHA
binding, exact fixed dimensions, and presentation-complete gate remain
unchanged.  The fixed prepare body passed that same live binding helper, and
selftest again reported `input_binding_mutations=6`.

- External-cache `py_compile`: PASS.
- Producer selftest: exit 0, `blob_mutations=11`,
  `blob_race_mutation=SKIPPED_NONDETERMINISTIC`, and
  `input_binding_mutations=6`.
- Fixed-body metadata-only typed-call census: PASS, 13 calls; no blob opened.
- Static call census: one production dispatcher, four typed production call
  sites, and baseline-plus-loop fixture calls to the same validator.

F668-3 through F668-7 and the actual packed-row lead scan are explicitly not
decided here.

PASS_TYPED_BLOB_SLICE
