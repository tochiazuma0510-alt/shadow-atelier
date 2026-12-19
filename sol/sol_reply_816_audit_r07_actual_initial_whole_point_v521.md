# Task 816 Sol(max) hostile audit — actual initial whole-point v521

## Verdict

**PASS, conditional on the explicitly open finite receipts.**  The word
identity and the source-constructor argument in v521 are correct.  In
particular, the actual initial whole point is

\[
 W_0=\operatorname{Compose}(G,C_{A0}),\qquad
 w_0=\operatorname{red}(g_{760}c_{A0}),
\]

and the present `C_1` is only a correction prefix.  V521 neither drops
`g760` nor promotes the accepted grade-one root to full A0.

This is not yet an unconditional actual base certificate.  Among the files
commissioned here there is no finite receipt which binds the exact
760-letter word having canonical SHA-256
`518f09820b8d7baee6b58ebf366cebf7b02a9a945cd1350cf8c701a4e6bc2b4d`
to the marked row-36/R07 value.  Therefore (2.2), `Rel(DeltaG)`, and all
conclusions depending on that leaf remain conditional on the narrow binding
receipt specified below.  V521 itself correctly leaves that replay open in
§5; I do not promote its “accepted shelf binding” sentence into a receipt.

Subject to that receipt and the stated return/source-tag serialization,
v521 **does remove a separate post-A0 base-source membership search**.  It
does not remove the search/acceptance of the full A0 correction itself, nor
the finite source-grade, side, normalized, return, or reduction replays.

`verified=false`.

## 1. Exact input receipts

I read the instruction and every commissioned file in full, in the specified
order, including every numbered section.  The following hashes were computed
from the bytes read.  Every file has zero CR bytes and no UTF-8 BOM.

| input | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `sol/sol_task_816_audit_r07_actual_initial_whole_point_v521.txt` | 2,358 | 44 | `f65fca64f64cb0b21212287d44784c2105201687ac83433f513b1fd30d483068` |
| `sol/proof_r07_actual_initial_whole_point_return_factorization_v521.md` | 7,821 | 238 | `b9207afc3381102549bb177b74338cd1d3c8131f8e446f610ff07f8106e9cdfa` |
| `sol/proof_r07_conservative_source_exactification_v520.md` | 12,338 | 337 | `1e87fa041f3c7d6436cb0ef6074dca669e90560bb5671c92b755932a7aea4238` |
| `sol/proof_r07_recursive_affine_return_source_lift_v519.md` | 10,905 | 325 | `35e36239a811d866b07dfcda350919cd661d0ef158be7f2c413fdd53b2a5d10a` |
| `sol/sol_reply_807_audit_r07_recursive_affine_source_v519.md` | 10,872 | 294 | `e2aa329c9e0b553f65cdfd7967f7518eda6429b7a875cee857acc7f060924a34` |
| `sol/proof_r07_affine_return_whole_point_newton_v517.md` | 12,474 | 362 | `4e845a72ab2dd001c2aa8995d9f4e481f63bb6903058a8c6630ddb32662b72bf` |
| `sol/sol_reply_805_audit_r07_affine_return_newton_v517.md` | 11,875 | 304 | `f3a758717dbae46f46aa8a828a7305e50a078b7fabb5146da291afc9d25112ff` |
| `sol/proof_r07_return_midpoint_psl_cycle_onto_v77.md` | 26,639 | 861 | `cbf137f6449c8e7a0cf6d0bd47f75ffd45563110176dcf78c8723a8f9e65b8ab` |
| `sol/proof_r07_a0_batch_positive_to_task193_a2_carrier_v416.md` | 6,918 | 178 | `b3960f4b4900b823fdae614effec29661d24caca1e47b51d4249ac8477082e5a` |
| `sol/proof_r07_normal_closure_reached_dag_relative_owner_v511.md` | 11,993 | 319 | `082e31f7a4d85a96b8c278f5a7dc21fdb478421ca4be7e2844593961abb81227` |
| `sol/sol_reply_639_audit_r07_task625_success_artifact.md` | 10,104 | 226 | `b48fe4bfb43aedb76c9109e2ca73e7a9de323687c69c64807e74f3ad62db0a1b` |
| `sol/sol_reply_549_audit_r07_a0_order2016_literal_member_v1.md` | 13,003 | 303 | `a088d27203e2064ac8240b813fd15e905ec82633b93b829e89b4a073f111256c` |

## 2. Whole-point convention and the three roots

V521 §1 makes the necessary three-way distinction correctly:

1. `G=Lit(g760)` is the fixed carrier word;
2. `C_1=Compose(C_<1,C_T)` is the currently accepted correction SLP through
   precision one; and
3. `C_A0` denotes a future full A0 correction only after every remaining
   grade has an accepted literal MEMBER ancestry.

The right-update order in (1.3) agrees with v416 §§1 and 3:
`corrected_word=freely_reduce(g760 + correction_word)`.  V511 §4 and the
Task639 audit independently identify the current roots as 2,622 prior terms
followed by 3,317 selected update terms, and Task639 retains `A0=false`.
Task549 proves only its stated order-2016 MEMBER floor and expressly stops
before full A0.  Thus neither of those artifacts licenses replacing `C_A0`
by `C_1`.

The precision-one partial word `red(g760 word(C_1))` is legitimate as a
partial point, but is not the `W_0` required by the v504/v519 full-A0
recursion.  V521 states exactly that boundary.

## 3. Anti-involution order

The noncommutative order in v521 (3.1)--(3.3) is exact.  With the v511
convention

\[
 \operatorname{word}(\operatorname{Act}(P,T))
 =P\operatorname{word}(T)P^{-1},
\]

one has

\[
 m(\Theta_G(A))=g^{-1}\mathfrak r(a)g,
 \qquad m(\Delta_G)=g^{-1}\mathfrak r(g).
\]

Hence the displayed ordered product materializes as

\[
 a^{-1}g^{-1}\mathfrak r(a)g\,g^{-1}\mathfrak r(g)
 =a^{-1}g^{-1}\mathfrak r(a)\mathfrak r(g)
 =(ga)^{-1}\mathfrak r(ga),
\]

where the last equality uses the anti-order
`r(ga)=r(a)r(g)`.  No factor is commuted, and replacing that order by
`r(g)r(a)` would be wrong.  This is consistent with the corrected affine
right-update formula audited in Task805 and with v519/Task807.

The stray control byte already noted by Task807 in the typesetting of v519
(4.1) is not present in v521's three-child constructor and does not alter
this identity.

## 4. The exact missing `g760` carrier receipt

V77 §1 proves the implication needed after a carrier has been bound:
the registered return anti-involution fixes R07 and preserves its fibre.
Thus, if the exact word `g` satisfies
`Psi_0(g)=R07`, then

\[
 \Psi_0(g^{-1}\mathfrak r(g))=R07^{-1}R07=1.
\]

What the commissioned evidence does **not** contain is the premise for this
particular digest-bound word:

- v521 prints a length and canonical word hash, then asserts a shelf binding;
- v77 proves return stability of the abstract R07 fibre, but does not bind
  the 760-letter literal;
- v416 says that a future portable positive consumer must reconstruct `g0`
  from its pinned owner and compare the target row, so it is an interface
  theorem rather than the missing actual receipt;
- Task549 directly handles a fixed `g760` prefix in its finite replay and
  reports several occurrence/A-part and exponent facts, but does not bind
  v521's canonical word SHA to an explicit `Psi_0(g760)=R07`/row-36 output;
  and
- Task639 authenticates the correction DAG roots, not the base carrier.

The narrow missing object is therefore a fail-closed
`G760_R07_ROW36_CARRIER_BINDING` receipt containing at least:

1. the canonicalization convention and exact 760 letters, with SHA-256
   `518f...2b4d` recomputed from those letters;
2. immutable pins for the marked initial quotient/evaluator and its word
   multiplication convention;
3. a direct evaluation of those same letters to the exact encoded R07
   element, together with the exact R07-to-row-36 owner/key binding;
4. the pinned literal return construction and a direct or theorem-bound
   replay that `Return(G)` has the same coarse R07 value; and
5. authenticated `DeltaG=Prod(Inv(G),Return(G))` and returned-leaf DAG/word
   digests, with coarse values `1`, plus their fixed normalized/side tags.

Items 1--3 are the missing carrier binding itself.  Items 4--5 are the
finite serialization needed before `DeltaG` may actually be installed as a
typed roster leaf.  No orbit enumeration or membership search is involved.

Consequently v521 (2.2) is accepted as a correct conditional implication,
not as a presently closed artifact fact.

## 5. Conservative adjacency and no post-A0 reverse solve

Once the preceding receipt puts both `DeltaG` and its return in `U_0`, (2.4)
is exactly conservative.  If the old roster normally generates `U_0`, its
normal closure is contained in the enlarged one; conversely, every new leaf
lies in the normal subgroup `U_0`, so the enlarged normal closure is
contained in `U_0`.  The two are equal.  The leaves are source spellings,
not new physical generators.

Proposition 3.2 then genuinely avoids a reverse source-membership solve.
Given an already accepted, path-bearing, typed `C_A0`, the base discrepancy
is the literal tree

```text
Prod(Inv(C_A0), Act(Inv(G), Return(C_A0)), Rel(DeltaG)).
```

V511 permits the actor in `Act` to be any recorded ambient word, so `G`
need not itself lie in `U_0`.  Inverse, authenticated return, ambient
conjugation, and ordered product preserve the direct normal-kernel syntax.
The fixed last leaf has already been typed by the conservative roster
extension.  This produces the exact word
`w0^-1 r(w0)` without expressing it anew in the old roster and without
solving a physical MEMBER problem.

V519 §§3--5 constructs every later discrepancy from the preceding typed
records in the same way; v520's `RetypeZero` retains the identical literal
tree after an exact zero check in the actual source quotient.  Thus the
answer required by the commission is:

```text
SEPARATE_POST_A0_BASE_SOURCE_SEARCH_REQUIRED = NO
POST_A0_FINITE_STRUCTURAL_REPLAY_REQUIRED     = YES
FULL_A0_MEMBER_ITSELF_REQUIRED                = YES / OPEN
```

An optional normalized Schreier expansion into the old roster would require
the Task807 normalization `s(1)=1`, but v521's authenticated redundant-leaf
route does not require that expansion.

## 6. Type discipline, reductions, and physical/source separation

The type discipline passes only with the conditions v519--v521 explicitly
retain:

- `Return(C_A0)` needs an authenticated return-closed direct source;
- `Act(Inv(G),...)` uses ambient conjugation and normality only for the
  group-kernel component;
- normalized, side, boundary, and localization fields are separate records
  and do not follow from `Psi_0(DeltaG)=1`;
- `nu(C_A0)=0`, return compatibility, and the fixed `nu(DeltaG)=0` receipt
  are needed for the normalized tag of the three-factor product; and
- v521 (4.1) is a reduction-commutation schema conditional on fixed
  reductions for `G` and `DeltaG` and on the registered constructors
  commuting with reduction.  Its actual square remains to be replayed.

For the fixed return defect, a registered pointwise return invariance of the
normalized pair also forces its normalized value to zero: one has
`r(DeltaG)=G DeltaG^-1 G^-1`, so conjugation invariance and characteristic
three give `nu(DeltaG)=-nu(DeltaG)` and hence `nu(DeltaG)=0`.  The actual ABI
must nevertheless authenticate the hypotheses or replay that two-coordinate
value; it cannot be inferred merely from the coarse kernel equality.

V520 §2 correctly requires exact zero in the source quotient before
`RetypeZero`; an eleven-occurrence equality, endpoint equality, aggregated
physical zero, or a physical MEMBER result cannot replace that receipt.
Task805's FAIL of v517 was precisely this missing source-legality passage.
V519 plus Task807 and v520 repair it by retaining a word-bearing source tree
and checking its actual source grade.  V521 uses the repaired chain and does
not revive the v517 shortcut.

## 7. Full section boundary audit

- V521 §§1--5 pass as a conditional factorization and bounded handoff; §2 is
  not artifact-closed until the carrier receipt above exists.
- V520 §§1--5 correctly separate literal compilation, semantic filtration,
  conservative relator adjacency, exact same-tree retyping, and the still
  open finite receipts.
- V519 §§1--6 and Task807 §§1--7 give the correct recursive source tree and
  source-grade condition; their conclusions remain conditional on the base
  record and ordinary physical Newton hypotheses.
- V517 §§1--5 has the correct affine group formula, but Task805 §§1--7
  correctly rejects its original source-legality leap.  No v521 conclusion
  relies on that rejected leap.
- V77 §§1--8 supplies the abstract R07 return-fibre fact.  Its midpoint,
  cycle, split-onto, and local-to-witness criteria neither bind the literal
  `g760` nor produce a compatible lift here.
- V416 §§1--4 supplies the right-update carrier ABI only conditionally on a
  positive full-A0 object and explicitly requires a direct portable replay.
- V511 §§1--7 supplies normal-closure source syntax and distinguishes direct
  kernel ownership from stronger formation ownership and physical target
  equations.
- Task639's complete artifact sections accept only the selected grade-one
  correction parent and keep `A0`, `COMMON`, `FAKE`, `IHARA`,
  `cross_checked`, and `verified` false.
- Task549 §§1--7 accept only the stated order-2016 literal MEMBER and retain
  the full-A0 and downstream boundary.

No audited statement silently closes full A0 or
`PHYSICAL-JET-SATURATION`.  The compatible cofinal R07 lift, fake witness,
and Ihara witness remain unclaimed.

```text
HOSTILE_TERMINAL:                              PASS_CONDITIONAL
WHOLE_POINT_W0_EQ_COMPOSE_G760_CA0:            PASS
CURRENT_C1_IS_ONLY_CORRECTION_PREFIX:          PASS
ANTI_INVOLUTION_FACTOR_ORDER:                  PASS
G760_DIGEST_TO_R07_ROW36_BINDING:              OPEN_FINITE_RECEIPT
DELTAG_CONSERVATIVE_REDUNDANT_LEAF:             PASS_AFTER_BINDING
SEPARATE_POST_A0_BASE_SOURCE_SEARCH:            NOT_REQUIRED
SOURCE_GRADE/SIDE/NORMALIZED/REDUCTION REPLAY:  OPEN_FINITE_GATES
FULL_A0:                                       OPEN
PHYSICAL_JET_SATURATION:                       OPEN
COMPATIBLE_LIFT / FAKE / IHARA:                NOT_CLAIMED
verified=false
```

`TASK816_HOSTILE_PASS_CONDITIONAL_G760_BINDING_AND_SERIALIZATION`
