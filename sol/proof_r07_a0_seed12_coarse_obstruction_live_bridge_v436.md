# R07 A0 seed-1/2 coarse obstruction: live-owner bridge (v436)

Author: Sol / 2026-09-02

Status: a bounded independent bridge from Fable's coarse functional to the
actual frozen rank-43 owner state.  This closes Fable's `GAP-1` and
`GAP-P5` for that state.  The global seed-1/2 conclusion also uses the paper
proof of Theorem B in `sol/fable_reply_r07_a0_paper_closure_v1.md`; its
separate errata (`sol/fable_reply_r07_a0_paper_closure_v1_errata.md`,
SHA-256
`20588380b7b77cc5648a101dac76d9e2c0a82534f8d27a7af64fe6df4c70ce1d`)
leaves Theorem B and this restricted obstruction unchanged.  Its
finite centrality input independently passed Task535
(`SEED1_CENTRAL_C3_AUDIT_PASS`, reply SHA-256
`e1e9ed1a2362aee1a09b3dd0723809ebb375cb7abed9e570132acbace185d71c`).
This note does **not** claim
A0 MEMBER/NONMEMBER, COMMON, a compatible lift, a fake, or an Ihara witness.
`verified=false`.

## 1. Frozen inputs

The producer-side functional is the 12-key coarse functional
`lambda_c` in

```text
scratchpad/a0_paper_coarse_dual_v1.json
bytes   5,097
sha256  470fd52cf6849fa041dcf35e0f7234fcc4395f9044c9004b3bd609b82a302ac7
```

It is pulled back to the live PB3 quotient coordinates by

\[
 \lambda_{\rm phys}(Q,1,b,r)=
 \lambda_c(\kappa(r)),\qquad
 \lambda_{\rm phys}=0\ \hbox{on all other keys}.             \tag{1.1}
\]

In the exact v12 ABI a PB3 `b` key is

```text
51 | 01 | 002a | 62 3a | <36 permutation bytes> | <4 pc bytes>.
```

Thus (1.1) is evaluated without importing the owner or Fable's Python
implementation: decode the hex key, require block 1 and label `b`, discard
the final four pc bytes, and table-lookup the first 36 bytes among the 12
one-line permutations.  This is precisely the 324-key pullback: after the
central `z3` quotient there are 27 physical pc representatives over each
coarse key.

The live state is

```text
C:/Users/81905/AppData/Local/Temp/
  a0-profile-33391325650-d356d095c0564a4c90c19a637dddee9f/
  d972_r07_a0_actual_dual_weight_profile_v1_output.checkpoint
bytes   695,382,832
sha256  bc129172ad2471c5daebeb3d821f963b01c750febc3fcd606cedd8bde3032594
```

The checker streamed this JSON with `ijson 3.5.1`; no physical row table was
materialized and no owner/helper routine was imported.

## 2. Direct live pairings

For a public sparse row `[[key_hex,coefficient],...]`, the checker computed

\[
 \langle\lambda_{\rm phys},v\rangle
   =\sum_k \lambda_{\rm phys}(k)v_k\pmod 3.                  \tag{2.1}
\]

The complete output was:

```text
coarse dual support                 12
retained physical rows              43
nonzero retained-row pairings        0
retained-row pairing vector          [0, ..., 0]  (43 entries)
retained-row nnz min/max        512 / 127,629
retained-row nnz total        1,813,674
target nnz / pairing          7,788 / 1
remainder nnz / pairing      40,723 / 1
source count                         43
source family                         DIRECT_CORRECTION only
source seed indices                   1,2,...,43
all sources retained                  true
wall time                             10.50 s
```

The rank-43 state was constructed by attempting all 44 identity columns.
Seed 44 is empty and the retained basis consists exactly of the 43 listed
identity sources; no six-action row was retained.  Therefore the direct
pairing proves, for the actual frozen base span (V_0),

\[
 \lambda_{\rm phys}(V_0)=0,
 \qquad \lambda_{\rm phys}(T)=1.                            \tag{2.2}
\]

This is stronger than relying on Fable's reconstruction of the identity
roster: it tests the actual stored reduced basis.  The absence of a retained
six-action row also discharges the factual part of `GAP-P5`; independently,
such rows have PB4 support only and are killed by (1.1).

## 3. Consequence for the rank-143 lane

The accepted rank-143 checkpoint

```text
d972_r07_a0_actual_tau_free_rank_ladder_v11_output.checkpoint
bytes   126,377
sha256  dff9cb181ae40abfac23ccba1b7c819ad353ecbec3825e5922e944dbe4b41b4c
```

contains exactly 100 added sources, and every record has

```text
kind=correction, seed_index=1, coordinate=0,
exact_exponent_pair=[72,0].
```

Fable's Theorem B proves identically, not by a truncated orbit search, that
the H1/H2 coarse part of every conjugate of seed 1 vanishes and that its only
surviving normalized-exponent image is `e_N1`.  The functional (1.1) has no
`N` support.  Hence it kills all 100 added rows.  The same theorem makes the
seed-2 H1/H2 rows zero already (and (1.1) also ignores `e_N2`).  Combining
this with (2.2) gives the exact paper consequence

\[
 \boxed{
 T\notin V_0+D+
 \operatorname{span}_{\mathbf F_3}
 \{r_1(\delta),r_2(\delta):\delta\in\Delta\}.}              \tag{3.1}
\]

Thus no continuation confined to seed 1, or to seeds 1 and 2, can finish
A0.  The 100 rank rises were genuine span growth inside a coarse-blind
layer, not progress toward killing the surviving coarse class.

After (2.2) was obtained, parent Sol submitted cancellation of the still
running seed-1-first workflow `33630254997` (head
`22eec63821ec4b64e5030b7a48dcb28480c910e8`).  The executable does contain
later seeds, but after every rank rise its restart rule returns to seed 1;
all accepted post-prefix rows observed in this run were therefore seed-1
rows.  Reaching a later seed would first require exhausting a seed-1 orbit
whose enumerated upper bound is 119,042,784.  No result from the cancelled
run is adopted here.

## 4. The new exact A0 floor

The correction roster now splits as

```text
coarse-invisible: 1,2,5--13,15,44
coarse-visible:   3,4,14,16--43                    (31 seeds)
```

Only the second set can remove the class detected by
`lambda_phys`.  The next load-bearing test is therefore the full
`Q0=Delta/Gamma`-module membership

\[
 \pi(T)\stackrel{?}{\in}\bar C,\qquad
 \dim \bar C\le |Q_0|+1=1,469,665.                          \tag{4.1}
\]

This is an exact finite floor, not the old seed-1 prefix search.  A NO result
in (4.1) implies exact A0 NONMEMBER.  A YES result must return a coarse
correction; the remaining problem then lies in the pc3 plus PB4 layers.
Completeness of the proposed 31-seed/19-relator generator presentation and
the cheapest exact solver are the subject of Task536; (4.1) has not yet been
executed.

```text
FABLE GAP-1 (live rows/target bridge):       CLOSED, bounded independent replay
FABLE GAP-P5 (actual V0 roster):             CLOSED, 43 identity rows; no action row
SEED-1 CENTRAL C3 FINITE INPUT:              CROSS-CHECKED / TASK535 PASS
CURRENT RANK143 SEED-1 LANE:                 PAPER-OBSTRUCTED / STOPPED
SEED-2 ADJOINED LANE:                        PAPER-OBSTRUCTED
COARSE-VISIBLE SEEDS:                        31
COARSE FLOOR:                                DEFINED, NOT YET DECIDED
A0 ACTUAL COMMON:                            0/1
COMPATIBLE LIFT / FAKE / IHARA:              NOT DECLARED
verified:                                    false
```

`R07_A0_SEED12_COARSE_OBSTRUCTION_LIVE_BRIDGE_V436`
