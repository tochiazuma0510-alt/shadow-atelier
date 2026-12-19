# Luna reply 157ag - Kummer C3 bit versus the power strategy

Date: 2026-08-18  
Scope: provenance and mathematical audit only. No implementation, local GAP,
git, push, or GHA was used.

## Verdict

```text
ARITHMETIC-A-NORMAL-INDEX3 = NOT ESTABLISHED
EXPLICIT-KUMMER-C3-CHARACTER = NOT IN CURRENT PROVENANCE
VARIABLE-ROOT-POWER CONSEQUENCE = CONDITIONALLY VALID
B4-A/B = UNKNOWN
```

The accepted records support a conditional Kummer degree/intersection
calculation and a conditional 972/324 cardinality pattern. They do not
publish a homomorphism chi:X -> C3 with A=ker(chi). Therefore normality of A
cannot be inferred from the current arithmetic construction.

## 1. What the accepted construction actually supplies

The canonical addendum defines

    K = Q(zeta_9),
    E = K(9th-root(a_mod9)),
    F = K(9th-root(b_mod9)),
    L_full = E(i),

and records the Kummer intersection size r and the degree formula

    [EF:K] = d_9 d_S4 / r,
    |A_arith| = [L_full F:Q] = 12 d_9 d_S4 / r.

These are the explicit formulas in
`docs/notes/triad972_canonical_addendum_v2.md:4-38`. The same addendum gives
the conditional roof fibre product

    GT(M_l) = GT(K^(l)) x_U GT(N_S4),
    |GT(M)| = 108*54/6 = 972,

at lines 74-99, and identifies the arithmetic image with the Galois group of
the displayed field at lines 100-108. Its difference formula at lines
110-120 is a degree calculation; it does not identify the arithmetic image
as a kernel in the abstract roof group.

The provenance ledger is stricter: C-972 says the cross-check covers the
scalar cardinality 972 only and explicitly excludes equality of shadow sets,
normal-form identity, and the marked direction (`provenance/CLAIMS.md:80-81`).
The independent r receipt records support([a])={2}, order([a])=9, but its P8
support-[3] precondition is false and its interpretation of d_9 in the roof
formula is withheld (`search/certs/triad972_r_measurement_v1_20260813.json:43-81`).
Thus even the numerical 324 branch is a conditional arithmetic-index input,
not an authenticated subgroup-and-character certificate.

The registered SINGLE-BIT statement is also conditional on the isolated roof,
the arithmetic index, and image-size theorem
(`docs/notes/triad972_grade_and_battle_plan_v1_1.md:88-100`). It says that a
reduction image has size 324 or 972; it does not say that the size-324 image
is normal.

The direct arithmetic-subgroup recovery audit is even more explicit: it
finds no authenticated 324-element subgroup, no arithmetic generator/list
bound to the D972 keys, and no lossless row-membership map. It also warns that
ambient `M_normal_in_PB3` and `BQ/M ~= S3` do not imply normality of the
arithmetic image or identify its coset action
(`sol/luna_reply_157ae_arithmetic_subgroup_recovery.md`, Verdict and
“Normality, core, and the C3/S3 question”). This is a direct fail-closed
block on treating the cardinality construction as a kernel certificate.

## 2. Why cardinality and fibre products do not imply normality

Assume for this paragraph all numerical hypotheses and write

    X = GT(M), |X|=972, |A|=324, [X:A]=3.

An index-three subgroup need not be normal. The fibre-product model fixes an
ambient common quotient U of order 6, but an order-18 arithmetic Goursat
quotient has an order-3 kernel. Order 18 does not make that kernel cyclic,
central, or abelian. The exact audit gives the abstract noncentral model
and its conclusion in `sol/luna_reply_152_c3_entanglement_v1.md:37-104`.

The newer Goursat audit states the same point directly: the roof counts give
the order-6 common quotient, while the order-18 arithmetic quotient and its
order-3 kernel require additional factor maps and an abelian/centrality proof
(`sol/luna_reply_152_b4_global_b.md:1333-1380`). No marked factor characters
or equality on the Ihara image are present there. The normal-image audit
therefore records `A_arith_NONNORMAL = UNKNOWN` and
`NORMAL_IMAGE_SHORTCUT = UNPROVED` (`sol/luna_reply_152_normal_image_shortcut.md:8-29,165-191,217-225`).

The finite C3 cohomology record does not close this gap. Its unique marked
index-3 cell is the exponent-mod-3 quotient in a specified PB3 relative
extension; it is not a supplied arithmetic character of the roof group X.
An A.18 extension character and the Kummer arithmetic relation are different
typed objects until a comparison map is proved.

Consequently, the phrase “the degree-three Kummer entanglement is the kernel
of a character X -> C3” is a proposed missing certificate, not an accepted
consequence of the current 972/324 data. The current terminal audit says
explicitly that no such C3 character or outside profinite element is present
(`sol/luna_reply_152_b4_global_b.md:1433-1447`).

## 3. Conditional normal-character theorem for moving powers

Now add the missing hypotheses explicitly:

1. X is an actual finite group and chi:X -> C3 is a surjective homomorphism;
2. A=ker(chi), so A is normal of index three; and
3. the roof multiplication used by the power plan is the multiplication in
   this same X.

For a in A and x outside A, chi(a)=1 and chi(x) is one of the two nonidentity
elements of C3. Hence chi(ax)=chi(x), and

    chi((a x)^n) = chi(x)^n.

A nonidentity element of C3 has nth power equal to 1 exactly when 3 divides
n. Therefore

    (a x)^n is outside A  iff  3 does not divide n.          (1)

This does not require choosing a right or left coset: the kernel is normal,
and the displayed homomorphism calculation is exact.

Suppose further that the full typed p=3 obstruction is exactly this quotient
character: an arithmetic lift forces its value to be zero, while an outside
roof has the nonzero value chi(x). Any power that annihilates this component
must have 3 dividing n, but (1) then puts (a x)^n in A. Thus no operation of
the form (a x)^n can both kill this exact quotient-character obstruction and
remain outside A.

The qualification “exactly” is essential. A p=3 A.18 class may vanish for a
different cohomological reason, or may map to C3 only after a nontrivial typed
comparison. Equation (1) alone does not identify an arbitrary p=3 residual
with the Kummer bit.

## 4. Does this identify the remaining p=3 obstruction?

Not from the accepted provenance. To identify it, one needs a finite typed
comparison with all of the following data:

* an authenticated X action and arithmetic subgroup A;
* a full A.13--A.18 correction complex containing the two PB3 hexagons, PB4
  pentagon, all five cofaces, syzygies, marking, onto/charming, and
  representative-independence cells;
* a quotient map from its p=3 obstruction space (or its obstruction
  cohomology) to the C3 character module;
* proof that an arithmetic lift maps to zero under this map;
* proof that the map is compatible with roof reduction, arithmetic prefixes,
  and every required base-change/cofinal transition; and
* a nonzero value on the proposed outside target.

The 152 joint-cocycle audit already warns that the three residuals are not an
ordinary single cohomology class until these typed cofaces and syzygies are
provided. The arithmetic character cannot be substituted for that missing
comparison. Even if chi is eventually constructed, it identifies only one
elementary p=3 component; other p=3 typed components and nonabelian chief
factors may remain.

## 5. Strongest fail-closed bifurcation

### 5.1 Nonzero typed component

Assume a finite typed refinement K has been authenticated, and there is a
comparison pi with

    pi([beta_K(y)]) = chi(R_(K,M)(y)) in C3,

where arithmetic lifts have pi([beta_K])=0 and vanishing of the full typed
obstruction is necessary for such a lift. Then an outside roof x with
chi(x) != 0 has no compatible arithmetic lift at K. A finite A certificate
can be issued as the exact empty-fibre statement

    R_(K,M)^(-1)(x) = empty,

provided the receipt contains the typed reduction, the class/comparison,
the full side-condition replay, and the finite refinement's isolated/settled
status. If the comparison is only an abstract map, or if it detects one
relation without proving lift soundness, it is not an A certificate.

This route does not require a power to preserve an outside target; it is a
direct finite obstruction to that target. It also does not prove that all 648
outside roof rows are nonarithmetic: it certifies only the rows and
refinements covered by the authenticated comparison.

### 5.2 Uniformly vanishing character component

Alternatively, suppose the chi component vanishes for every relevant target
on a genuinely cofinal power tower, with typed arithmetic-prefix compatibility
and full A.18 corrections at every stage. Then the Kummer C3 bit is not the
remaining obstruction on that tower. To obtain a B conclusion one still needs:

1. all elementary chief characteristics other than this component, including
   any additional p=3 classes, absorbed by the full typed complex;
2. all nonabelian centerless chief factors handled by a nonlinear extension
   theorem;
3. valid children over every repowered terminal, with marking,
   onto/charming, source/object, representative, and coface conditions;
4. finite prefix-stable path sets and a cofinal isolated refinement system;
5. an infinite compatible branch for every roof target, not merely one tower;
   and
6. the bridge from those branches to the intended profinite GT group rather
   than only a generalized or restricted inverse limit.

Uniform vanishing on one selected tower is therefore not a proof of B, nor
does it prove A is normal. It only removes one named component after all the
other gates are separately discharged.

## Final ruling

The supplied Kummer formulas explain how a degree/intersection calculation
could produce an index-three arithmetic subgroup. They do not supply the
marked quotient character on the roof, and the accepted 972/324 provenance
explicitly remains conditional/scalar. Under the additional normal-character
hypothesis, the outside-power equivalence (1) is exact and exposes a genuine
incompatibility between killing that exact C3 bit and staying outside.

The remaining p=3 obstruction is the Kummer entanglement bit only after the
typed A.18-to-character comparison is proved. The correct fail-closed status
is:

```text
KUMMER-C3-KERNEL = MISSING CERTIFICATE
NORMAL-INDEX3-A = UNKNOWN
NONZERO-C3-COMPONENT -> finite A certificate (conditional)
UNIFORMLY-ZERO-C3-COMPONENT -> B gates still required
B4-A/B = UNKNOWN
```
