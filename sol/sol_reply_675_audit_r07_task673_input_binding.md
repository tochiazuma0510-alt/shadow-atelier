# Sol(max) Task675: Task673 F668-1 input-binding audit

## Verdict

`verified=false`

The narrow F668-1 input-binding slice passes.  This does not promote the
Task666 terminal: F668-2 through F668-7 remain pending and were not audited.
No code, GHA, git, workflow, artifact, or v220 state was changed; the first-rung
numerator remains `1/6`.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | 11,618 | 117 | `5c2be10897ee043846a050f6211e0e7a5d73dd820ca36d606bdb96f970170b9a` |
| `sol/luna_task_673_r07_grade2_prepare_input_binding_slice.md` | 1,680 | 33 | `dea0c9747739b9c22dd52c978b318ef4e4d1ed43e195b60fdade013a98ac36d8` |
| `sol/luna_reply_673_r07_grade2_prepare_input_binding_slice.md` | 931 | 19 | `2eba9d5647cd68abcbf4a1792e4d92697751e82c1d3f48acd1f2213d80ffa8d8` |
| pinned grade1-v4 source | 144,552 | 3,326 | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |

## Exact binding checks

- An AST literal comparison found candidate `INPUT_PINS` exactly equal to the
  pinned grade1-v4 `INPUT_PINS`: the same 18 keys and the same 18 SHA-256
  values, with no missing, extra, or changed entry.
- `local_input_receipt()` iterates only those literal pins, reads each path
  below the repository root, recomputes and requires its pinned digest, and
  constructs exactly `{bytes,sha256}` from the local bytes.  All 18 local
  digests passed and the reconstructed receipt is exactly the fixed body's
  manifest.
- `validate_input_binding()` requires whole-dictionary equality of
  `input_manifest` with that locally reconstructed receipt.  Consequently its
  exact key set and every receipt shape, byte count, and digest are fixed.  It
  separately requires
  `input_manifest_sha256 == SHA256(canonical_json(local_receipt))`.
- `fixed_dimensions()` is exactly the grade1-v4 value: four ordered character
  labels, the three ordered coupled monomials, source widths
  `6048/18144/72576`, physical grade width `24192`, and physical lower widths
  `8064/8068`.  The helper requires whole-dictionary equality and separately
  requires `paired_lower_presentation_complete is True`.
- The former loop over body-declared filesystem paths is absent.  Production
  line 87 calls `validate_input_binding(b, local_input_receipt())`; body content
  can no longer select repository inputs.

## Live fixtures and fixed body

Selftest builds the real local receipt, accepts its baseline, then sends all
six mutations through the same `validate_input_binding` called by production:
missing pin, swapped pin receipts, extra manifest entry, wrong dimension,
wrong canonical manifest SHA, and false presentation-complete.  All six were
rejected and selftest reported `input_binding_mutations=6`.

I canonical-parsed the fixed 15,398,340-byte prepare body and called only the
binding helper with the independently reconstructed local receipt.  It passed
all manifest, digest, dimension, and completeness comparisons.  No one of the
188,958,668 blob bytes was opened or replayed.

Bounded external-cache `py_compile` and selftest both exited zero.  Static call
census found one production call and the baseline-plus-mutation-loop fixture
calls to the same live helper, and zero body-directed input-path loops.

F668-2 through F668-7, including blob receipt typing, ordered origins/packets,
expression/DAG validation, file hardening, their remaining fixtures, and final
counter/memory reporting, are explicitly outside this verdict.

PASS_INPUT_BINDING_SLICE
