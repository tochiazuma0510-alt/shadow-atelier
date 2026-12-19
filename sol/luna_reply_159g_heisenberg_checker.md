# Luna reply 159g — Heisenberg-mod-3 source gate independent checker

## 0. Result

The helper-disjoint independent check is **PASS** for the single named source

\[
K_H=M\cap N_0,
\qquad
M=K^{(9)}\cap N_{S4},
\qquad
N_0=\pi^{-1}(F_2^3\gamma_3(F_2)).
\]

I independently reconstructed the marked finite quotient, replayed the full Def.3.1 / Prop.3.6 / Def.3.7 predicate, materialized every source and target row, and applied (3.60) to every source row.  All 972 target rows have exactly three source lifts:

```text
GT(K_H) source rows       2,916
evaluated reductions      2,916
GT(M) target rows           972
fibre histogram          {3: 972}
empty fibres                    0
```

Therefore the only positive terminal emitted is **`B3_SURVIVES_IN_NAMED_K`**.  The result is `cross_checked=true` and **`verified=false`**: this is not a Lean certificate.  No fixed-negative/fake token and no 648/IDX3 promotion is emitted.

## 1. Author separation and immutable handoff

I did not open or import the new Heisenberg producer source or any new producer/search helper.  Before the handoff I built and self-tested the checker solely from frozen public inputs.  After the producer completed, I received and opened only these two immutable producer outputs:

| input | bytes | SHA256 |
|---|---:|---|
| `search/certs/b3_gentle_heisenberg_joint_preflight_v1_20260823.json` | 1,441,029 | `c2d013667fab008520c6224dc21bf37c9a2b36afbffa651264b984d219a391fa` |
| `search/certs/b3_gentle_heisenberg_execution_manifest_v1_20260823.json` | 9,027 | `d65bbca6c4d792111f38a1c618578507038a89af6f92e5a94380f20f3448c5b1` |

The checker hard-pins both path/byte/hash triples before interpreting the payload.  It also checks the manifest-to-receipt pin, author-separation boundary, structural preregistration, pending producer terminal, mirrored CLAIM-COVER-1 block, row joins, and canonical producer digests.  The producer path recorded in the manifest was treated only as opaque metadata and was not opened.

## 2. Independent marked-quotient derivation

The c2q checker uses coordinates \((a,b,k)\in(\mathbb Z/3)^3\) with

\[
(a,b,k)(a',b',k')=(a+a',b+b',k+k'-a'b),
\]

and marked elements \(x=(1,0,0)\), \(y=(0,1,0)\).  It directly obtains

\[
[x,y]=(0,0,1),\qquad z=(xy)^{-1}=(2,2,2),
\]

\(|H_3|=27\), \(|H_3'|=3\), exponent 3, \(\gamma_3(H_3)=1\), and `N_ord=3`.  The older Week-3 coordinate convention with cocycle `+a*b'` was not imported as arithmetic: all 729 multiplication pairs were checked through the explicit bridge `k=e-a*b`.  Its 36 L01 rows were used only as an independent convention calibration.

Every nontrivial quotient of the 3-group \(H_3\) has a \(C_3\) quotient, whereas \(G_9^{ab}=C_2^2\).  Thus \(G_9\) and \(H_3\) have no nontrivial common quotient.  Explicit marked generation confirms the full direct product

\[
J_H=G_9\times H_3,\qquad |J_H|=2916\cdot27=78{,}732,
\]

and rejects the spurious order-26,244 `C3` fibre-product mutant.  The normal closure of the marked commutator gives

\[
J_H'=G_9'\times H_3',qquad |J_H'|=729\cdot3=2{,}187.
\]

Because `J_H` is solvable and `PSL(2,8)` is nonabelian simple/perfect of order 504, their marked joint image is also a direct product.  Hence

\[
|F_2/(K_H)_{F_2}|=78{,}732\cdot504=39{,}680{,}928,
\]

\[
|[F_2/(K_H)_{F_2},F_2/(K_H)_{F_2}]|
=2{,}187\cdot504=1{,}102{,}248.
\]

Finally,

\[
K_{\rm ord}=\operatorname{lcm}(18,3,9)=18,
\]

so the raw universe and internal charming stage account for

\[
18\cdot39{,}680{,}928=714{,}256{,}704
\]

raw members and

\[
12\cdot1{,}102{,}248=13{,}226{,}976
\]

charming candidates.  This accounting is exact factorization; it does not pretend to be an explicit 714-million-row loop.

## 3. Full predicate and complete reduction roster

The standalone H3 window has nine raw `(m mod 3, central f)` rows: six pass and three fail the unit stage.  For the joint `J_H` component, all `12*2187=26,244` charming candidates were replayed through both hexagons and onto:

| joint stage | count |
|---|---:|
| h10 fail | 23,328 |
| h11 fail | 2,592 |
| pass | 324 |

Each of the 108 K9 rows has exactly three H3-central lifts.  Independently, all 3,024 PSL candidate records were replayed over GF(8), yielding pass 54, h10-fail 2,640, and h11-fail 330.  The ordered 54-row artifact was checked against that full pass set and was never used as a membership filter.

Combining the component predicates gives, over all 13,226,976 charming candidates:

| full-source stage | count |
|---|---:|
| h10 fail | 13,040,352 |
| h11 fail | 183,708 |
| generation fail | 0 |
| pass | 2,916 |

The checker independently generated the producer's deterministic `derived_ordinal`, joint IDs, row hashes, source IDs, and compatible PSL ordering.  The resulting 324-row joint roster, 2,916-row source roster, 972-row target roster, and 972-entry fibre vector equal the receipt exactly.  Every advertised roster/fibre/reduction digest was also recomputed from canonical JSON and matched.

CLAIM-COVER-1 is consequently closed by the independent checker for this gate: all raw members are accounted by exact factorization, all 26,244 joint candidates are evaluated, all 2,916 source reductions are materialized, and all 972 targets are accounted.

## 4. Destructive controls and terminal separation

The following fail-closed controls all passed:

- source omission, duplication, reduction-target flip, target-key flip, H3-central coordinate flip, and paper-`m` shift;
- spurious `C3` Goursat correlation, collapsed H3 center, `|H3|=27` substituted for `N_ord=3`, dropped charming unit, and dropped charming commutator;
- onto confused with the complete predicate, settled-only filtering, early stop, or charming post-filter;
- all 729 old/new H3 coordinate bridge products and the `[x,y]=+1` orientation anchor;
- noncommuting L01 word reversal (30 changed rows), sigma1/sigma2 swap (34), and inverse-result convention (34);
- PSL word reversal, sigma1/sigma2 swap, and inverse convention (96 stage mismatches each);
- representative changes `m -> m+18` and central-coordinate representatives;
- positive survival versus a synthetic empty-fibre fixed-negative route.

The synthetic empty-fibre control routes only to `B3_FAKE_FIXED_TARGET`; it neither collides with the positive token nor promotes to a bulk-648 token.  The actual fibre vector has no empty entry, so the positive named-`K_H` token is warranted without any IDX3 inference.

## 5. Reproduction and artifacts

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python crosscheck/check_b3_heisenberg_source_census_v1.py --self-test-only
python crosscheck/check_b3_heisenberg_source_census_v1.py `
  --receipt search/certs/b3_gentle_heisenberg_joint_preflight_v1_20260823.json `
  --manifest search/certs/b3_gentle_heisenberg_execution_manifest_v1_20260823.json
```

The successful full run emitted:

| artifact | bytes | SHA256 |
|---|---:|---|
| `crosscheck/check_b3_heisenberg_source_census_v1.py` | 80,641 | `62e7668512a24b98eed68cddf79a49112a7cffc1642df070716790ac359b8784` |
| `crosscheck/verdicts/b3_heisenberg_source_census_v1_20260823.json` | 11,496 | `0ddbfe3013cf2c1e11d305986651102913fd169fb828be5d31bd56e91f75550e` |

The verdict records `first_missing_datum=NONE_FOR_GATED_NAMED_K_H_FULL_FIBRE`.  This closes only the finite named-`K_H` source gate.  It does not establish an arithmetic witness, genuineness, B4 compatibility, all-refinement coverage, the 648 ruling, or Lean verification.

Only the designated checker, verdict, and this report were created or changed.  No git, GitHub Actions, workflow, producer, shared Sol reply, or es7ops action was used.
