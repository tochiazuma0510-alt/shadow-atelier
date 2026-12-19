# Luna reply 285 - actual A5/A6 fused slice compiler

## 1. Scope and status

The task285 commission was read in full. Only the five authorized task285
files were created. No Python, Node, GAP, GHA, git, or network command was
executed. The implementation is fail-closed and is **STATIC_BLOCKED**: the
actual six-receipt handoff required by Section 2 is not present in this tree.
No guessed predecessor ABI or fictional receipt field was introduced.

## 2. Files

```text
search/d972_r07_actual_a5_a6_fused_slice_compiler_v1.py
crosscheck/check_d972_r07_actual_a5_a6_fused_slice_compiler_v1.py
search/d972_r07_actual_a5_a6_fused_slice_compiler_gha_driver_v1.g
search/certs/d972_r07_actual_a5_a6_fused_slice_compiler_selftest_v1_20260828.json
sol/luna_reply_285_r07_actual_a5_a6_fused_slice_compiler_v1.md
```

The first four identities are recorded after the final edit; this reply is
reported out-of-band because its own digest is self-referential.

```text
producer  11419  e71c0605262fd419eee787f15714257ad9efef0d8891e10636129e9c58dc0290
checker    7557  3d3a72ac5d2c494e0ba17aaecf28ffd73fe35406204a8ca4dab8d0d58f6191ab
driver     5580  c579ea0d6cae549621dbf1aa7bfb79feab69823c47f9edfe546a690f5580325a
fixture     935  27d4ed782f7bc48905014c0634d1a3206ceee942d1720ef152eb8291fa97097d
reply       self-referential SHA intentionally omitted
```

## 3. Actual input contract and current ABI

The producer accepts only a supplied `d972-r07-actual-a5-a6-fused-slice-compiler/v1/input-manifest/v1`
with six role rows: task192, task193, task226, task227, task232, and task198.
Each row must bind receipt and attestation path, byte count, and SHA-256;
receipt JSON must expose its own `schema` and `terminal`, and the manifest
must mirror all twelve current predecessor source pins. The source pins are
read-only provenance and are not imported as receipts.

The checked-in current ABI fields were read from the existing predecessors:
task192 normalized v3 uses its sealed receipt/exactification fields; task226
uses `schema`, `status`, `terminal`, `self_digest_sha256`, `abi`, `u0`,
`u0_provenance`, and `w`; task227 consumes the typed `u0`/provenance and
target fields; task232 reports its task198-backed A4 receipt; task198 binds
its top-level `Delta0`, `bridge`, `evaluator`, receipt seal, manifest, and
attestations. The actual task232 receipt plus independent terminal and the
accepted task198 production receipt/manifest/attestations are absent. The
task232 handoff itself records A4 presentation input and closure as awaiting
accepted task198 / UNEXECUTED. Therefore no A5/A6 call is safe.

The six missing external handoffs are, separately: task192 receipt plus
production attestation; task193 receipt plus independent checker attestation;
task226 receipt plus verdict/binding; task227 receipt plus verdict/binding;
task232 receipt plus independent checker terminal; and task198 receipt plus
manifest plus producer/checker attestations. None is silently replaced by a
checked-in SELFTEST fixture or by a source-file hash.

## 4. Receipt shape and boundary

The static blocked receipt records `closure`, `slice`, and `a6` as
`NOT_STARTED`, with no M terms and all mathematical-claim flags false. It
does not claim d1/e1, a base point, joint closure, a slice, MEMBER,
NONMEMBER, a compatible lift, fake, or Ihara result. The checker is a
separate implementation and does not import the producer; it independently
checks the source pins and the static envelope. It never interprets a
STATIC_BLOCKED envelope as a mathematical terminal.

## 5. SELFTEST and mutation roster

The fixture is explicitly `production_input=false` and contains no production
receipt. The roster has separate owners for input digest, word binding, sign,
noncycle endpoint, A4 word/projection, anchor index, occurrence tag,
premature block sum, action parent, boundary coefficient, nullspace, target,
member ancestry, dual pairing, pair order, roof equality, M digest, terminal,
and checkpoint/resource grammar. The fixture is an envelope only and has not
been executed.

## 6. Final classification

```text
TASK285 IMPLEMENTATION:              STATIC_BLOCKED
ACTUAL SIX-PREDECESSOR ABI:           NOT SUPPLIED / NOT AUTHENTICATED
OCCURRENCE CLOSURE / POST-C SLICE:    NOT STARTED
A5/A6 ACTUAL MEMBER OR DUAL:          NOT COMPUTED
SELFTEST / PRODUCTION EXECUTION:      UNEXECUTED
COMPATIBLE LIFT / FAKE / IHARA:       NOT DECLARED
```

`TASK285_R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_STATIC_BLOCKED`
