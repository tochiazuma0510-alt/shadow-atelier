# Luna task 157as — construct the C2^6 B4 chief/A.18 bridge

## Role and scope

Act as Luna on the mathematical construction needed by the B4-B POWER_325
route.  Do not run local GAP, git, push, or GHA.  Do not modify any file except
`sol/luna_reply_157as_c2six_b4_chief_bridge.md`.

Read the following completely:

- `sol/luna_reply_157aq_first_chief_325_design.md`
- `sol/luna_reply_157ao_power_325_chief_induction.md`
- `docs/notes/d972_phase2b_nonsplit_report_v1.md`
- the producer/checker and receipts for `d972_phase2b_nonsplit_v1`
- the primary B4/A.18 definitions in the paper PDF, checking page images rather
  than relying on broken text extraction
- prior A.18/K(0,5)/PB4 bridge audits, especially every warning showing why the
  old raw-158 presentation is not a typed B4 quotient.

## Objective

Attempt the missing bridge; do not stop at restating that it is missing.

1. Start with the exact marked epimorphism `E -> PSL(2,8)` whose kernel is the
   irreducible `V=C2^6`, and the existing PB3 kernels `N_E <= N_S4`.
2. Using the paper's literal five coface/forgetful maps, define candidate B4
   objects `K <= H` by exact pullback/intersection formulas.  State the ambient
   groups, direction of every map, marking, and normality.  Reject any formula
   that is merely the old raw-158 normal closure.
3. Prove, or isolate the minimal missing lemma for, `K <= H <= M_B4` and the
   paper's isolated typing.  Use primary propositions only with their real
   hypotheses.  Determine whether finite intersections/pullbacks preserve the
   required isolated status here.
4. Compute on paper the relative kernel `H/K`.  Decide whether it is one chief
   `F2`-module, a subdirect submodule of `V^5`, or must be refined further.
   Give the exact maps defining it and a chief filtration stable under the
   marked B4 action.  Do not guess its dimension.
5. Write the complete linear A.18 obstruction/correction complex for one
   elementary-abelian layer: correction variables, two hexagon rows, literal
   five-coface pentagon derivative, relation syzygies, gauge boundaries, and
   the quotient in which `beta_y` lives.  State the induced action `T_y` and
   prove the crossed-cocycle power identity in that exact quotient.
6. Determine the finite exponent query.  If actual action orders cannot yet be
   derived, give a lossless algorithm to derive them from the typed quotient.
   Explicitly test the proposed candidate set `{2,3,4,7,9}` versus the safe
   fallbacks `{2,4,6,14,18}` at theorem level; label every conditional.
7. End with one exact verdict:
   - `C2SIX_B4_CHIEF_BRIDGE_CONSTRUCTED_ON_PAPER`
   - `C2SIX_B4_CHIEF_BRIDGE_NEEDS_ONE_LEMMA: <minimal lemma>`
   - `C2SIX_ROUTE_NOT_A_SINGLE_B4_CHIEF_CELL: <exact obstruction>`

If the bridge is constructed, provide an implementation-ready finite manifest
and a bounded Luna producer/checker task.  If one lemma is missing, state it as
an explicit theorem with all quantifiers, not as “typing/A.18 remains”.

No B4-B claim is permitted until the resulting typed cell actually passes the
325 gate and the cofinal induction is completed.

