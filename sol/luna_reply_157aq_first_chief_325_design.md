# Luna reply 157aq: first chief 325 design

## 0. Audit boundary and conclusion

I treated a reduction image as checked only when the source and target are
typed isolated objects, the reduction map is replayed, and every accepted
output is a genuine `ML(K)` element.  A roof count, a matrix residual, a raw
model image, or a recorded group order is not such an image.

There is currently no authenticated triple `K <= H <= M` for the D972 roof
with a checked chief-factor lift.  The nearest candidate is the noncentral
extension described in the Phase-2b notes:

```
V = C2^6,       E/V = PSL(2,8),
N_E = the isolated-preflight candidate,
K*  = K^(9) intersect N_E,
M*  = K^(9) intersect N_S4.
```

Here `V` is the proposed first elementary-abelian factor.  `N_E` and the
intersection candidate are useful construction targets, but they are not a
certified B4 `K <= H <= M` triple.  In particular, the missing middle object
and the exact typed map `ML(K*) -> ML(M*)` have not been supplied.  The
Phase-2b/2c reports explicitly leave the reduction-image measurement and the
finite-depth B recognition as UNKNOWN.

The binding artifacts used for this audit are:

| artifact | SHA-256 |
|---|---|
| `sol/luna_reply_157ao_power_325_chief_induction.md` | `ED1FB447C10268155084DB7A189EC8FFF26D7C2ED855365E6501E5FCECE0C1BC` |
| `sol/luna_reply_157am_primary_close_325_gates.md` | `56F1756F3F1B79C0BE05A09FB8F1E5243340ECC69F623C050AADEA20FACFDEEE` |
| `sol/luna_reply_157y_moving_power_norm.md` | `1C47C09303E965245FD71F144D6E7918CE4CB0E9148F11E0AF2FAFF7C24D0B97` |
| `docs/notes/d972_phase2_void_addendum_v2_1.md` | `4E9C77A1FDB2D61A10E9FE2716AD0E154C5AA12AD4FD11CB10CDE6AC58A2CD9D` |
| `docs/notes/d972_phase2b_nonsplit_report_v1.md` | `56F2465ED73C6299026C129FC70FCBE9EBBAB028342687D8A18D0E625E1E27E7` |
| `docs/notes/d972_phase2c_preflight_report_v1.md` | `EB560AE40C2DEACC4D0AEFA2D4488AE334DDC347D9427A1E1168E2D8475EA2E5` |
| `docs/notes/d972_phase2_cofinal_execution_v1.md` | `97998CAC97611F10065B463EFA8A417D5DA200B23DD39CA7A8B2BEED32DE847E` |
| `docs/notes/d972_phase2_design_v1.md` | `5DE886C7623AA137BB0B8EA6A1EA036FF3A295C25C01911C9BAA2871B87B787A` |
| `docs/notes/triad972_grade_and_battle_plan_v1_1.md` | `9A73CD2C830653FDDA42C6820FEB4A0580EC2067FAE3C328C0BDD231DB320DC2` |
| `docs/notes/d972_phase2b_nonsplit_prereg_v1_1.md` | `7F7E5FF21B01EF326567F1F166A7D21DEB14FF6D6BB70528A57832CB0FCF9D73` |

The primary theorem used conditionally is the isolated-object functor and
reduction result (2008.00066, Props. 3.7 and 3.11 as recorded in the 157am
reply), together with the 157ao POWER_325 implication.  Those propositions
do not certify the current Phase-2 measurements by themselves.

## 1. Inventory of the 972 windows

The noncentral `C2^6` window is the closest chief candidate: it has a named
normal elementary-abelian factor and the proposed `E/V = PSL(2,8)` quotient.
Its reported 972 is a raw/model roof result; the phase reports have
`reduction_image_formed = false` (or equivalent UNKNOWN state), so it is not
the required `ML(K*)` image.

The dihedral/intersection windows `K^(27) intersect N_S4`, `K^(81) intersect
N_S4`, and the cofinal-chain candidates are likewise preregistered raw/model
972 windows.  They provide candidate refinements, not authenticated chief
cells.  The Phase-2 void addendum also records that the old 324 branch is
unreachable in that raw roof model; this does not turn the 972 count into a
typed reduction image.

The central `C2/C4` and Magnus/residual windows are not accompanied in the
current typed-window inventory by all of: an isolated B4 object certificate,
an exact `ML(K)` reduction replay, and a full typed lift transcript.  Their
matrix or residual evidence therefore cannot furnish a 325 pass.  No current
window has produced 325 distinct canonical roofs after full typed replay.

Thus none of the existing all-972 windows closes a first-chief gate.

## 2. Exact elementary-abelian chief-cell data

For a genuine candidate `1 -> V -> E_K -> E_H -> 1`, with
`V = F_p^d`, the receipt must contain the following finite objects, not just
their orders:

1. A marked presentation of `ML(H)`, `ML(K)`, and the quotient, including the
   action `T_y: V -> V` for every source `y`, derived from the marked
   conjugation action and replayed independently.
2. The complete obstruction/correction complex: gauge `C0`, generator
   corrections `C1`, every PB3/PB4 relation row `C2`, every relation syzygy
   row, and its exact quotient `Q` after gauge and relation boundaries.  The
   two hexagons must be present as separate checked rows.  The five cofaces of
   the A.18 condition must be literal rows (with their actual component
   maps), not one aggregate residual or a copied defect value.
3. For each source, the marked correction tuple, the charming condition,
   heart/settled typing, onto condition, all PB3/PB4 relations, the two
   hexagons, five-coface A.18, syzygies, and representative-independence
   checks.  Its reduction to `ML(H)` and then to the roof must be replayed and
   compared with the source key.
4. The exact crossed norm in the full quotient, with the source-dependent
   exponent recorded:
   `N_n(T_y) beta = (1 + T_y + ... + T_y^(n-1)) beta = 0` in `Q`.
   The norm is a lift certificate only if the resulting corrected tuple passes
   all gates in item 3 and the reduction is the prescribed one.  A vanishing
   matrix residual alone is not a typed lift.

If `T_y` has order `d` over characteristic `p`, a multiple of `p*d` is a
candidate annihilator for the linear norm, but the receipt must still test
the exact source exponent and all side conditions.  The exponent must not be
chosen from an assumed arithmetic membership list.

## 3. Nonabelian chief factor

For a factor `S^t`, there is no valid linear crossed norm.  The smallest exact
replacement is a finite correction search over marked tuples in `S^t`, with
the conjugation action of the source, ordered transport through every
hexagon and every one of the five A.18 cofaces, and explicit nonlinear
equation checks.  Each accepted tuple must carry the full replay transcript,
the syzygy and representative-independence checks, charming/heart/onto
checks, and reduction to the source.  If this finite correction set or its
nonlinear equations are absent, the cell is UNKNOWN rather than a failed
linear norm test.

## 4. Roof-side finite query

The numerical query must consume the independently checked D972
multiplication/power-table receipt.  The checker must first bind each source
roof key by table multiplication, then test the exact residue classes supplied
by the power-spectrum receipt.  For each source `y`, test its recorded
source-dependent exponents modulo the relevant period; for an elementary
factor the period is a divisor of `p*ord(T_y)`, and the roof-preserving
period may require the lcm with `ord(y)`.  No numerical order is invented
here: the exact `ord(T_y)`, `ord(y)`, and residue classes are inputs from the
pending receipt.

The result set is
`Y = { canonical_roof(output) : output is a fully replayed ML(K) witness }`.
Only after all typed gates pass, duplicates are removed, and the canonical
keys are independently checked against the D972 table may the checker test
`|Y| >= 325`.  Under the 157ao hypotheses (`|ML(M)|=972`, arithmetic subgroup
of order 324, and valid isolated functorial maps), this is the prime-index
325 implication and yields the full image.  It does not by itself prove the
global B4-B statement.

## 5. Receipt and checker contract

The minimal receipt should be versioned as
`d972-first-chief-325/v1` and contain:

```text
source_manifest: hashes of the D972 table, candidate K/H/M, relators, and papers
objects: exact marked K <= H <= M definitions and isolated certificates
chief: V=F_p^d or S^t, action matrices/table, order and basis digest
sources: complete ML(H) source list and canonical digest
norm: exact per-source exponents/residue classes and correction quotient digest
outputs: one record per accepted ML(K) witness, including full typed witness,
         source key, correction data, exponent, reduction key, and roof key
gates: hexagon-1, hexagon-2, five A.18 cofaces, syzygies, marking,
       charming, heart/settled, onto, representative independence, reduction
result: sorted distinct canonical roof keys, count, digest
checker: independent replay version, table digest, and status
```

The checker must reject a missing isolated certificate, an untyped or
non-replayed reduction, a raw residual/matrix-only record, a missing A.18
coface, a duplicate/malformed roof key, a table mismatch, or a count below
325.  It must never infer arithmetic membership from the roof key.  The
`full_image` status is legal only after the complete typed replay and the
conditional `A <= I_K <= ML(M)` premises have both passed.

## 6. Minimal implementation task

The next bounded Luna implementation should create only these new versioned
files:

* `search/d972_first_chief_325_v1.py` - producer of the receipt;
* `search/check_d972_first_chief_325_v1.py` - independent checker;
* `search/certs/d972_first_chief_325_v1.json` - generated receipt;
* `sol/luna_reply_157ar_first_chief_325_run.md` - run report.

Inputs are the checked D972 multiplication/power table, the exact candidate
K/H/M manifest, the chief action and correction basis, the PB3/PB4 relators
and A.18 component maps, and the complete `ML(H)` source witness table.
Outputs are the receipt above plus deterministic selftest diagnostics.  The
producer must fail closed if any input bridge is missing.  The checker must
independently reconstruct the action, replay every typed witness, and verify
the roof keys; it may not trust producer aggregates.

The roof query itself is bounded (972 sources times the supplied residue
classes) and should be seconds to a few minutes.  Full correction and typed
membership replay is input-dependent and may require roughly 10--30 minutes
and moderate memory; the implementation should impose a hard CI timeout and
report UNKNOWN on timeout, not truncate the witness set.

This is a first-cell design only.  Global completion still requires the same
gate along a cofinal chief-refinement system and a finite-fibre compactness
argument.

NO_AUTHENTICATED_B4_CHIEF_CELL_YET: no isolated K<=H<=M with a checked ML(K) reduction image and full A.18 chief-lift certificate; closest C2^6 N_E candidate is UNKNOWN/raw-only.
