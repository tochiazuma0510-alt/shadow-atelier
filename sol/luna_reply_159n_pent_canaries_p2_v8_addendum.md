# Luna 159n/159o producer addendum v8 — receipt-syntax repair

## 0. Outcome

GHA v7 run `32650001325` at commit `43e7d7d3` reached every mathematical
gate through the complete p=2 actual-charming+onto enumeration, but it did
not emit a receipt and therefore is not a producer terminal.  The full job
log identifies the exact cause at effective-source line 1039:

```text
Syntax error: := expected
      identity:"gamma4(G) G^2 = G^2 because gamma2(G) <= G^2",
```

The field in the frozen v5 receipt constructor was missing `=`.  Because this
diagnostic occurred in a nested GAP `Read`, the existing generic runner
returned workflow success even though parsing stopped immediately after
`PENT159N_P2_V7_PHASE WRITE_RECEIPT`.  There was no
`RECEIPT_WRITTEN`, no final marker, and no receipt artifact.

I froze v8 as an exact-count one-token repair.  Its only effective semantic
patch is `identity:` to `identity:=`; quotient construction, literal Dpap
order, exhaustive universes, gates, and all destructive controls are
unchanged.  Until an authoritative v8 receipt closes, the status is:

```text
PENT159N_P2_V8_DISPATCH_READY_NOT_RUN
V7_MATH_GATES_GHA_OBSERVED_ONLY_NO_PRODUCER_RECEIPT
```

## 1. V7 observations and claim boundary

The following are observations from the v7 GHA log, not promoted receipt
claims:

| datum | v7 observation |
|---|---:|
| Q2 | order 128, class 3 |
| Q3 | order 512, class 3 |
| Q4 | order 67,108,864, class 3 |
| maps | 4 deletions and 5 cofaces descend |
| marked F2-to-PB3 image | order 128 |
| complete commutator instrument | universe 8, nonzero 4 |
| A.5 native full-twist gate | pass |
| actual gate | `N_ord=4`, 512 raw pairs, 8 survivors |
| nonzero actual survivors | 0 |

The v7 run log is 6,551 bytes with SHA-256
`a3d93f8e7ca8295d387efebf11f5e67712d256f2c24d7f35cd8434649f9b4c3f`.
The full job log is 134,871 bytes with SHA-256
`a6b33c3af0f5a6addcc59114b07baf2a010d1993db9576469ed3623ecc692082`.
The workflow conclusion alone is explicitly rejected as a semantic pass.

## 2. V8 fail-closed construction

V8 authenticates the frozen v7 outer source and reconstructs its already
pinned generated wrapper without executing the invalid v7 effective source.
It then versions paths, schema, namespaces, and markers, inserts exactly one
receipt-field patch, and requires deterministic hashes at every generated
source layer:

| generated file | bytes | SHA-256 |
|---|---:|---|
| v7 bootstrap source for v8 | 10,786 | `0133195af813b8b264c9680b04b14b83f11a4269bcc3fa351b410a18c7e8e9e3` |
| reconstructed v7 generated wrapper | 15,470 | `fc4fc99605ae135cefd52cb59f81aed2dc9d0dec4761fbdad9865fd77005bc14` |
| v8 generated wrapper | 15,791 | `f15999b5d7249cfe84b69a0dc4e51ad1e16244a6144ace64e8efc9c88d0f3141` |
| v8 mathematical effective source | 47,495 | `8be94c1ea3bb1524201a69348b28333ddfcd1435cf8cb7aa62a28195b49537ec` |

The one-token replacement requires exactly one old occurrence.  Any count
drift stops before computation.  After the nested effective-source `Read`,
the outer wrapper additionally requires the in-memory closed-write state,
reads the receipt back, checks its byte count and SHA-256, and only then emits
`PENT159N_P2_V8_OUTER_FINAL_PASS`.  This makes the masked v7 exit mode visible
even if a future nested parse diagnostic again returns control to the caller.

## 3. Exact dispatch and acceptance contract

No workflow edit is required or authorized.

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_p2_v8.g
preamble: <empty string>
out_dir: ci/out
timeout_min: 180
with_pquot_packages: true
```

The semantic output must be
`ci/out/d972_pent_interleave_canary_p2_receipt_v8_20260824.json`.
Acceptance requires all ordered markers in the v8 manifest, including:

```text
PENT159N_P2_V8_RECEIPT_WRITTEN
PENT159N_P2_V8_FINAL_MARKER
PENT159N_P2_V8_OUTER_FINAL_PASS
```

The broker must reject the run if `run.log` contains `Syntax error:`,
`Syntax warning:`, `Unbound global variable`, or `Error,`, if any generated
hash differs, or if the downloaded receipt byte count/SHA-256 does not match
the closed-write marker.  Workflow success by itself is insufficient.

## 4. Frozen selective-publish bundle

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_p2_v8.g` | 8,983 | `7b00c22889511e94586550e7ba9068c5dcbd898da43c246492079108731d07da` |
| `search/certs/d972_pent_interleave_canary_p2_prereg_v8_20260824.json` | 4,583 | `c20a1f494ac4e02324e08b425a2b6026772b2d62a61d2b0003f768a30477b747` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v8_20260824.json` | 6,822 | `d4c052bd45773cff998c27109d5430f40e801dca3be5bf8dddad4c56ce218502` |

The preregistration and manifest parse as JSON and their immutable-input pins
match the workspace files.  Local GAP remains blocked before startup by the
known Win32 `couldn't create signal pipe, Win32 error 5`, so no local result is
claimed.

## 5. Routing and firewall

If v8 closes the already observed p=2 blind gated subset, the 159o addendum
requires a separate bounded p=3 instrument/gated producer before any depth
stop.  That stage is feasible in the same Linux `gap-run` lane but requires a
separate versioned source, preregistration, manifest, and receipt.  No p=2
result is generalized to every class-3 prime and no result automatically
names K2.

The remaining p-specific M containment, K1/D4p intersection isolation and
diamond argument, complete row36 fibre, and CLAIM-COVER layer remain deferred.
The producer/checker firewall was preserved: no checker source, verdict, or
report was opened or imported.  This child performed no git operation, GHA
dispatch, workflow edit, es7ops call, main Sol reply edit, or mutation of
v1-v7.
