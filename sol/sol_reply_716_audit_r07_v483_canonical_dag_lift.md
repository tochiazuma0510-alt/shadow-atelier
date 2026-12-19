# Sol(max) Task716: v483 canonical P1-DAG degree-two lift audit

## Verdict

`PASS_WITH_TEXT_REPAIR`

The canonical lift theorem is mathematically sound after one finite wording
repair to Theorem 3.1 premise 3.  The old/new instruction order is
well-founded, the packed-echelon subtraction sign and normalization scale are
correct, truncation commutes with every raw-origin operation actually needed,
and the resulting 8,059 lifts force all 32,280 final defects to vanish through
degree one.  No circular dependence on v482, v453, or v474 was found.

The required repair is at
`sol/proof_r07_canonical_p1_dag_degree2_lift_v483.md:126-127`.  Replace

```text
the registered precision-two seed, actor and direct-slice arithmetic is
used in the raw-origin compiler of Section 2.
```

by the mathematically matching premise

```text
the registered precision-two seed, actor, and full filtered-word arithmetic,
including the associated-grade character-selector/byte-binding gate, is used
in the raw-origin compiler of Section 2; direct homogeneous slicing is used
only in Section 5 after the defect truncation through degree one has been
checked zero.
```

This is a text repair rather than a change to recursion (3.1): v483 Section
2.2 already specifies the correct full filtered `P_lambda` construction, and
Section 5 already postpones direct slicing to the correct stage.  With the
unrepaired premise, `direct-slice arithmetic` names an operation which Section
2 expressly does not use and omits the full filtered operation which it does
use.

This verdict is a conditional paper/static verdict only.  It does not accept
the five Task554 artifacts, perform either independent semantic replay,
construct any actual lift or defect, or decide grade two.  `verified=false`.

## Exact audited inputs

| path | bytes | LF | final LF | SHA-256 |
|---|---:|---:|:---:|---|
| `sol/sol_task_716_audit_r07_v483_canonical_dag_lift.txt` | `1682` | `32` | yes | `e611f365476239d75261615690a09145b9187c278122e3bd7925932e1b9cd239` |
| `sol/proof_r07_canonical_p1_dag_degree2_lift_v483.md` | `8383` | `226` | yes | `60b745781b5a10ada68445b852ca8c79958a8ac2ae2fb7a5b922275afbcc7393` |
| `sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md` | `7343` | `162` | yes | `f8a8684544bcc125c075b59ff793041906aa9bb53cfff0d223166a4894597a92` |
| `sol/proof_r07_grade1_to_grade2_split_presentation_handoff_repair_v451.md` | `8050` | `229` | yes | `3ec2d1351e16bf0fcde3abe8da346b8765b26c30796ff48e415c46ac51d933b4` |
| `sol/proof_r07_grade2_direct_character_slice_v453.md` | `3780` | `112` | yes | `41390912a33b94d3c185acf022edcd62d1a1dcd077049cb9f172eed89cf37a2e` |
| `sol/sol_reply_647_r07_task640_to_v474_grade2_launch_contract.md` | `37363` | `740` | yes | `def1be12d5c8337daf82c1f25427c936b2d5d55875cd27109d9487189c4e5cfb` |
| `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` | `145917` | `3499` | yes | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` |

The source file was used only for the two named recurrence functions as
translation evidence; it is not accepted implementation.

## F716-1: global order and dependencies are well-founded

The old ranks are

```text
505 + 503 + 503 + 503 = 2,014,
```

at global offsets `0,505,1008,1511`.  The new ranks are

```text
1,509 + 1,512 + 1,512 + 1,512 = 6,045,
```

at global offsets `2014,3523,5035,6547`; the terminal cursor is therefore
`8059`.  In each old block, a seed has no row dependency and an actor origin
uses an earlier old parent in that block.  Every old-node reduction index is
also earlier in that block.  In each new block, a packet leaf uses only the
already completed old region, while an actor origin and every reduction use
an earlier row of the same new block.  Processing the old region first and
then the four new blocks in their fixed order therefore gives a strict global
topological order.  A packet may use companions in all four old character
components without producing a backward edge, because all 2,014 old lifts
have already been sealed.

The corresponding loops in
`search/d972_r07_a0_first_rung_grade2_prebuild_v1.py:1749-1842` have the same
old-then-new traversal.  This supports the ordering claim but is not an input
to the proof.

## F716-2: sign and normalization scale are exact

For a stored offer `z`, packed echelon first forms

```text
z - sum_p c_p b_p
```

and then multiplies the nonzero remainder by its recorded scale
`sigma in {1,2}`.  Hence both authenticated P1 identity (1.1) and lift
recursion (3.1) must use

```text
scale_i * (raw(origin_i) - sum_{j<i} q_ij row_j).
```

There is no inverse-scale or plus-sign correction: in `F3`, the only
nontrivial normalization factor is `2`, and `2^-1=2`.  The translation source
subtracts coefficients at lines 1704-1708, 1765-1769, and 1824-1828, then
applies scale `2` at lines 1770-1771 and 1829-1830.  It therefore agrees with
v483 on the recurrence sign and scale.

## F716-3: every raw-origin truncation identity closes

Let `tau : M_{<=2} -> M_{<=1}` delete only the degree-two coordinates.  The
registered filtered arithmetic gives the four identities needed by the
induction:

```text
tau(seed2)       = seed1,
tau(T_t x)       = T_t tau(x),
tau(P_lambda x)  = P_lambda tau(x),
tau(sum c_i x_i) = sum c_i tau(x_i).
```

They are coefficient-truncation identities; no new equivariance assertion is
being smuggled in.

For an old projected-seed node, the first and third identities give (2.1).
For an old or new actor node, the second identity plus the already constructed
parent gives (2.1).  For a new packet node, write the complete old defect as

```text
r_o^2 = direct2(o) - sum_i q[o,i] tilde_b_i.
```

The v482 old-lower and direct-packet equalities, together with the induction
hypothesis on the old lifts, give

```text
tau(r_o^2) = (0 lower/Aux, (d[o,mu])_mu).
```

Thus its degree-zero/Aux part vanishes, but its degree-one part generally does
not.  On this pure degree-one associated-grade row, the full filtered word sum
restricts to the genuine character idempotent `e_lambda`, so

```text
tau(P_lambda r_o^2) = iota_lambda d[o,lambda],
```

byte-equal to the authenticated packet raw origin.  This is exactly the
remaining case of (2.1).  The packet/block equality is then used by the
authenticated new DAG reduction; no structural-rank receipt substitutes for
either byte equality.

## F716-4: full filtering and final direct slicing are correctly separated

Applying a direct homogeneous degree-two slice at a new packet leaf would be
wrong.  The leaf still carries the nonzero P1 packet above, and the full
filtered word action can send that degree-one input into degree two through
the filtered triangular term.  A direct slice of the existing degree-two
array would omit that contribution.  Therefore the packet leaf must use the
full `P_lambda`, as v483 lines 75-84 and the translation operation
`project_full_by_words` at lines 762-773/1804-1806 specify.

After all lifts are constructed, a final defect is different.  Its
precision-one truncation is proved zero first.  It is then a pure
associated-degree-two row, so v453 permits the direct 36,288-coordinate
character slice with all six monomials coupled.  The wording repair above
makes this already-correct logical separation explicit in the theorem's
premises.

There is one load-bearing warning in the legacy translation source.
`origin_full_lift` at line 1709 invokes `full_lower_zero(value)`, whose
definition at lines 895-896 requires the degree-one component itself to be
zero.  That contradicts the generally nonzero packet just established and
the later packet binding at lines 1807-1817.  This gate must not be copied
into a v483 implementation.  It is not a counterexample to the paper theorem:
the assigned source is translation evidence only, and v483 explicitly gives
the corrected mathematical construction.  No implementation is accepted by
this audit.

## F716-5: the 8,059 lift and 32,280 defect conclusions follow

Assuming the repaired premise, induction in increasing global row order is
complete.  If `tau(tilde_b_j)=b_j` for every `j<i`, then (2.1), linearity, and
the authenticated node identity give

```text
tau(tilde_b_i)
 = scale_i * (raw1(origin_i) - sum_{j<i} q_ij b_j)
 = b_i.
```

The base cases are seed leaves, so all 8,059 rows follow.  The stated
uniqueness is exactly recursive uniqueness relative to the fixed raw-origin
compiler and authenticated DAG; v483 correctly disclaims uniqueness among
all preimages under `tau`.

V482's 65,340 componentwise obligations plus its filtered resolution imply
the 44 global seed relations and all `4*8059=32,236` global actor relations.
Consequently, for the v483 lifts,

```text
tau(d_seed(s))
 = direct1(s) - sum_i seed_reduction(s,i) b_i = 0,

tau(d_actor(i,t))
 = T_t(b_i) - sum_j actor_reduction(i,t,j) b_j = 0.
```

These are exactly `44+32,236=32,280` defects.  This proves only their zero
degree-zero/degree-one/Aux truncation and authorizes v453 slicing; it does not
prove their degree-two slices vanish or that `rho2` is a member.

## F716-6: counts and packed ceiling are exact

The source degree-two component has

```text
4 characters * 6 tags * 2 components * 6 monomials * 504 PSL indices
  = 145,152 trits.
```

With four base-3 trits per canonical byte, one cached degree-two component is
`145152/4=36288` bytes, and

```text
36,288 * 8,059 = 292,444,992 bytes.
```

This is the exact append-only packed degree-two-component cache size, not a
total RSS or total-artifact promise; the separate precision-one backing,
indices, transcripts, mappings, and decoded scratch remain outside it.  The
8,232 old defect-origin count is independently
`4*44 + 4*2014 = 176+8056`, and the final-defect count above is exact.

Requiring every row's P1 truncation bytes, degree-two packed bytes and hash,
append offset, six-monomial order, ancestry binding, and EOF is sufficient for
the stated finite replay.  A cap before row 8,059 remains
`UNKNOWN_RESOURCE`, never a partial theorem instance.

## F716-7: no circularity and exact claim boundary

The dependency chain is acyclic:

```text
authenticated Task554 P1 DAG + independently replayed v482 semantics
  -> v483 canonical lifts and zero-through-P1 defects
  -> v453 direct slices for those final defects
  -> v474 targeted MEMBER/NONMEMBER computation.
```

V482 proves only P1 semantic relations and does not assume v483 lifts.  V453
is an associated-grade character-selector theorem and does not assume a
grade-two decision.  V483 uses it only after independently proving the final
defect is pure in degree two.  V474 consumes `lift2` and `defect_slice`; v483
does not assume either v474 terminal.  Hence there is no hidden use of the
desired grade-two membership result in constructing its source presentation.

The accepted boundary after the wording repair is therefore:

```text
P1 DAG -> canonical degree-two lift: PAPER-CLOSED, conditional
actual five-artifact P1 replay/checker: PENDING
actual 8,059-row lift replay:          PENDING
actual 32,280-defect replay:           PENDING
grade-two MEMBER/NONMEMBER:            PENDING
A0 / COMMON / cofinal / fake / Ihara:  NOT DECLARED
verified:                               false
```

The sealed reply receipt is reported out of band after writing this file;
embedding the file's own SHA-256 would be self-referential.
