# Luna reply 172 — bounded full-E4 orbit preflight repair v2

Status: `UNKNOWN_INPUT:FOX_CANARY` (fail-closed).  This is a bounded raw
bridge/preflight only; it is not a correction-orbit result.

## Inputs and execution

The producer authenticated the full q3 artifact and predecessor APIs, rather
than using the v1 missing-record inventory.  The q3 artifact has 26 nonempty
signed F2 words with digest
`08d11c68dcbacc1b81e5e2732eedcbc41df82a16c8a0f97dfbbb13d6accee24f`; its
artifact SHA is
`3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72`.
The authenticated bridge reconstructed E4, the 31-context/46-alias registry,
the 6,318+104+19 expanded signed-word roster, and all 11 raw PB4 rows through
`pure_relations(4)`/`fox_gradient_without_sections`.  Every PB4 row had value
identity and `D1=0`.  The fresh g760 input had length 760, exponent sums zero,
and digest
`518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d`.

Commands (serial, bounded; no full prefix/orbit, GHA, git, or parallel run):

```text
python -B search/d972_r07_full_e4_joint_orbit_preflight_v2.py
python -B search/d972_r07_full_e4_joint_orbit_preflight_v2.py
python -B crosscheck/check_d972_r07_full_e4_orbit_preflight_v2.py
```

Both producer runs emitted `UNKNOWN_INPUT:FOX_CANARY`, with
`records=26 roster=6441 pb4=11 fox_pairs=36 mutations=17`.  The second run
was byte-identical to the first certificate.  The independent checker emitted
`D172_V2_CHECK_PASS` and the same terminal.

## Genuine toy and mutation evidence

The replacement toy is a finite nonabelian marked `S3`, acting by coordinate
permutations on the nontrivial `F3^3` module, crossed with `F3^2` cocycle
coordinates.  It enumerates the image by Cayley BFS, computes the complete
identity-G fibre, independently enumerates all normal-relator conjugacy
columns, and compares sets.  Results are:

```text
image order                 486
identity-G fibre             81
normal-orbit columns       1458
normal-orbit span            81
unconjugated span            27
exact equality             True
strict load-bearing         True
```

The checker recomputes this toy with a different generator/order route and
does not import the producer.  The executed mutation harness caught all 17
mutations: source/artifact pin, signed record letter, layer/ordinal, E4
inverse, PB4 coefficient, seven Fox convention/serialization fields, four
toy fields, and a forbidden global terminal.  Each mutation was passed to the
same local semantic validator and records its caught message; no fixed
`PASS_*` status was used.

## Fox canary boundary

The target6 formula is independently derived with the recorded convention
`corrected_minus_base` and the exact substitutions `(X0,Y0)`, `(X0,Z0)`, and
`(Y0,Z0)`.  The deterministic actual sample reached 36/101 pairs: 35
`gamma_edge` rows and one `q0_relator` row.  It stopped at the first literal
mismatch, q0 ordinal 17, relation length 30, empty conjugator.  The receipt
does not promote this to a theorem and does not fabricate same-context
additivity after the failed gate.

## v111 diagonal context provenance

The certificate pins and carries `sol/proof_r07_filtered_actual_orbit_homotopy_v111.md`
(SHA-256
`08dd631a074329257507bafa50c813100341bfff70127655064bee940af83014`).  It
preserves the three literal target bindings (registry IDs 1, 2, 3 and their
canonical E4 blobs) and the operator data:

```text
Delta = registered simultaneous context-conjugation operators on the stacked
        seven evaluation blocks
Lambda = F3[Delta]
A_delta((i,e)) = (i, delta_i * e)
K_z = Ann_{F3[Delta]}(z)
```

The actual diagonal image order, its `O3`/normal-Sylow data, and the return
involution action were not reconstructed in this bounded task: all are
explicitly `UNKNOWN_NOT_COMPUTED`/not reconstructed.  No `K_z` solver was
added, and no bare `B a=z` was promoted.

## Exact output pins and claim boundary

The four authorized v2 files are:

```text
search/d972_r07_full_e4_joint_orbit_preflight_v2.py
crosscheck/check_d972_r07_full_e4_orbit_preflight_v2.py
search/certs/d972_r07_full_e4_orbit_preflight_v2_20260827.json
sol/luna_reply_172_r07_full_e4_orbit_preflight_repair_v2.md
```

The producer/checker/certificate SHA-256 values at report time were recorded
by `Get-FileHash`/SHA-256:

```text
producer  2f4d84988a134f5de75ce7c0a79cf6b1c409367c33750fa7c99bc98cda449626
checker   12159c443e1c45a8e6308b6f34c12dac0e4921a6d0afad506d5f6185f27e3d0a
certificate c8284b97f4dfb0a6332c55b19bc5a55946ef150278ed5ca3e9fb2af1c1591c1b
reply     (computed after this write; parent handoff records it)
```
The certificate itself contains byte/SHA pins for every consumed immutable
input.  No existing v1/v109--v111 file, CLAIMS, workflow, or artifact was
changed.

Required boundary statements:

v1 toy/checker promotion rejected by Sol audit

full-E4 raw bridge and canaries are bounded preflight, not a correction

positive target6 at one universal relation-module layer is not literal A18

no cofinal lift / fake / Ihara witness declared
