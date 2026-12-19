# Luna 159n/159o producer addendum v5 - bounded corrected p=2 launch

## 0. Outcome

The successful v4 GHA calibration (run `32647100171`, commit
`c8e3bc8dd734d788f8ab9f80773c8503f352c0bf`) closed the NQ portability and
direct-pc stage-0 gate: the authenticated NQ 2.5.11 source built and loaded,
and the direct F2 quotient had order 128 and nilpotency class 3.

I therefore froze a separate v5 producer for the bounded p=2 finite stage.  It
does not wait for the row36/diamond layer.  Its first unmeasured datum is the
return of the marked PB4/D4_2 direct NQ call and descent of all four deletion
maps.  Until an authoritative receipt exists, the scoped status is:

```text
PENT159N_P2_V5_DISPATCH_READY_NOT_RUN
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
```

## 1. Direct marked-quotient construction

The source builds fresh recursive Fadell-Neuwirth presentations of PB3 and
PB4 and independently replays every relator through the faithful Artin action.
For each of F2, PB3, and PB4 it calls the same NQ identical-law input

```text
identical relators: u^4, Comm(u,v)^2
class bound: 3
```

through

```text
NqCallANU_NQ
  -> NqInitFromTheLeftCollector
  -> NqPcpGroupByCollector
  -> NqPcpElementByWord(nqrec.Images)
```

This returns the ordinary marked images without invoking the
`U := Subgroup(fp_group, ordinary_generators)` path that caused the v1 coset
enumeration stop.  The additional NQ implementation pin is
`gap/nqpcp.gi`, SHA-256
`dc751b35a3106a30f7cf7d670187584c4f01db0c7b6323c469226a68965ad7e1`.

The runtime receipt is required to include exact pc power and conjugation
relations, marked coordinates, original pure-braid relators and their identity
images, lower-central factor sizes, Jennings/Zassenhaus series sizes, five
cofaces, four ordinary deletions, and the marked F2-to-PB3 inclusion.  No Q3 or
Q4 order is preregistered.

## 2. Frozen paper convention and exhaustive universes

The source evaluates paper products using the repository's right-action rule:
paper `f1*...*fk` is native GAP `fk*...*f1`.  It fixes

```text
Dpap = phi12_3_4^-1 * phi1_2_34^-1
       * phi234 * phi1_23_4 * phi123
     = RHS^-1 * LHS.
```

The five A.18 contexts are independently reconstructed from slots 0 through 4
as `phi234`, `phi12_3_4`, `phi1_23_4`, `phi1_2_34`, `phi123`.  All six PB4
marks and all four deletion tables are explicit.

For the instrument, a marked BFS covers all 128 Q2 elements.  Every measured
derived-subgroup element is selected exactly once by its pc coordinates.  Its
short BFS word is adjusted only by killed fourth powers until its two literal
integer exponent sums are zero.  Thus each instrument representative is an
integral free commutator word, not merely an element that becomes derived
after quotienting.  Every Dpap row must lie in gamma3 and pass all four exact
deletions.  The receipt binds the full histogram, nonzero image set, canonical
first nonzero, Dpap-image subgroup, degree-3 deletion-kernel order, and a
coverage digest.

The actual gate is separate.  It enumerates every

```text
m in 0..N_ord-1  x  every one of the 128 Q2 elements
```

and applies, in order, the unit condition, derived condition, the two literal
gentle hexagons (3.10) and (3.11), and exact onto generation.  The full trace,
all rejection reasons, sequential gate counts, survivor list, survivor defect
histogram, and no-omission/no-duplicate digests are required.  Only a gated
survivor with nonidentity Dpap is labelled an actual charming witness.

## 3. Destructive controls

V5 actively requires a noncommuting discriminator for the superseded residual

```text
phi123*phi1_23_4*phi234*(phi12_3_4*phi1_2_34)^-1.
```

It also requires distinct finite discriminators for LHS/RHS inversion and a
slot-1/slot-3 coface swap.  Exact table equality rejects strand renumbering
drift and deletion omission.  The correct native tau word is pinned as
`X^-1*Y^-1`; `(X*Y)^-1` must change at least one second-hexagon decision (or
fail to descend).  The original `gamma4(G)G^2` proposal is recorded only as
`ORIGINAL_W2_REJECTED_EXPONENT2_COLLAPSE`.  Identity-only coverage, charming
without onto, and omitted/duplicate rows all stop before the final marker.

## 4. Exact Linux dispatch contract

No workflow edit is needed or authorized.

```text
workflow: .github/workflows/gap-run.yml
script: search/d972_pent_interleave_canary_p2_v5.g
preamble: <empty string>
out_dir: ci/out
timeout_min: 180
with_pquot_packages: true
```

The expected new semantic artifact is

```text
ci/out/d972_pent_interleave_canary_p2_receipt_v5_20260824.json
```

along with `ci/out/driver.g`, `ci/out/run.log`, and the versioned v4 NQ
configure/make/path/hash artifacts listed in the manifest.  Acceptance
requires no `Syntax error:` or `Error,` diagnostic and every ordered marker
through:

```text
PENT159N_P2_V5_RECEIPT_WRITTEN
PENT159N_P2_V5_FINAL_MARKER
```

The existing generic workflow does not enforce v5-specific markers, so a
nominal workflow conclusion without those two markers is not a semantic pass.

## 5. Frozen selective-publish bundle

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_pent_interleave_canary_p2_v5.g` | 42,108 | `4be7bb2cac38c718240a5333b50c358f0de5b7b15d5993d4241b442a16be5d0c` |
| `search/certs/d972_pent_interleave_canary_p2_prereg_v5_20260824.json` | 5,518 | `12b8e284c4b9a85e5eba95b3ea946738d59f849c5ad2f138b5d4dac60773fed3` |
| `search/certs/d972_pent_interleave_canary_p2_manifest_v5_20260824.json` | 7,003 | `001f0f881fb71c3c8ee173dd3dd08a64a32b3d181ac3b16436aa002f0a8688a2` |

The manifest and preregistration parse as JSON.  Local GAP did not run: even a
parse-only attempt stopped before GAP startup at the already known Win32
`couldn't create signal pipe, Win32 error 5`.  Thus these files contain no
invented p=2 measurement.  The manifest is preflight-only; the runtime receipt
is deliberately absent until GHA.

## 6. Deferred routing and firewall

V5 deliberately defers p-specific M containment, the K1 intersection
isolation/diamond proof, complete row36 fibre materialization, and
`CLAIM-COVER-PENT-CANARY-2`.  The proposed shortcut using full invariance of
D4_p and intersection isolation will be independently replayed before it is
used in a later receipt.

If the complete p=2 commutator instrument or the exact p=2 gated subset is
blind, the corresponding p=3 stage must be run and reported separately.  No
p=2 result is generalized to all class-3 primes, and no result automatically
names K2.

The producer/checker firewall was preserved: no task checker source, checker
verdict, or checker report was opened or imported.  This child performed no
git operation, GHA dispatch, workflow edit, es7ops call, main Sol reply edit,
or v1-v4 mutation.

