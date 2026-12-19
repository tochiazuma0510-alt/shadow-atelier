# Luna 159n/159o producer addendum v9 — final receipt-field repair

## Outcome

GHA v8 run `32650825593` at commit `e7a4cb0f` correctly failed at the new
outer receipt-state gate.  The v8 identity-field repair parsed, and the next
exact diagnostic was:

```text
Syntax error: := expected at effective v8 line 1040
      PB4_quotient:"(C2)^6", ...
```

A regex audit of the frozen v5 receipt constructor found exactly two malformed
record-field tokens: `identity:` and `PB4_quotient:`.  V8 fixed the former;
v9 preserves that fix and changes only the latter to `PB4_quotient:=`.  No
mathematical input, quotient, map, Dpap convention, exhaustive universe,
actual gate, or control changes.

Until a v9 receipt closes, the terminal remains:

```text
PENT159N_P2_V9_DISPATCH_READY_NOT_RUN
V7_V8_MATH_GATES_GHA_OBSERVED_ONLY_NO_PRODUCER_RECEIPT
```

## Frozen bundle and dispatch

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_p2_v9.g` | 9,397 | `5c3c0c854b750e8162a3f3e648000f6c43771f669bfc7388eafdc99ec89128ba` |
| `search/certs/d972_pent_interleave_canary_p2_prereg_v9_20260824.json` | 3,973 | `85086d71711cbd0fd905d338a63e7387f7f64aec68719ed172356c7198362b78` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v9_20260824.json` | 6,394 | `da156b1256b640fd00a693ea42de1899a93d7f3ba16a1d00ba81f9bb3da072ea` |

Generated pins are:

| generated file | bytes | SHA-256 |
|---|---:|---|
| v7 bootstrap source v9 | 10,786 | `18b83d62fbfddaf474d48eda77a323c5b131f6633eb8dd1eb1c6aa9676643b1e` |
| reconstructed v7 wrapper | 15,470 | `fc4fc99605ae135cefd52cb59f81aed2dc9d0dec4761fbdad9865fd77005bc14` |
| v9 generated wrapper | 15,971 | `d36191bec066d26ac83bb488d78b122259a92dc529e4ea3cc187e9e916e1659e` |
| v9 mathematical effective source | 47,496 | `1d020d26a7aedb34a6b2d5732b0d95e36cc13b7c2a5e0424209d012d1695643d` |

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_p2_v9.g
preamble: <empty string>
out_dir: ci/out
timeout_min: 180
with_pquot_packages: true
```

Acceptance requires the receipt artifact and all markers through
`PENT159N_P2_V9_RECEIPT_WRITTEN`, `PENT159N_P2_V9_FINAL_MARKER`, and
`PENT159N_P2_V9_OUTER_FINAL_PASS`, with no syntax/error diagnostic.  Workflow
conclusion alone remains insufficient.

If the receipt confirms the already observed p=2 gated blindness, a separate
bounded p=3 instrument/gated stage is required before a depth stop.  No p=2
result is generalized across primes and K2 is not auto-named.

The checker firewall was preserved.  No checker source, verdict, or report was
opened or imported.  This child performed no git operation, GHA dispatch,
workflow edit, es7ops call, main Sol reply edit, or mutation of v1-v8.
