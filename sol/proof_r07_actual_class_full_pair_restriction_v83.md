# Actual R07 class through full-pair restriction v83

Author: Sol / 2026-08-25

Status: the functorial implication proved below is a paper-proof theorem.
Its application to the frozen field-outer module uses a finite restriction
calculation which is now quarantined at `UNKNOWN`: the first independent
replay failed the mandatory quotient-action canary (U^3=1), as recorded
in `sol/audit_r07_full_pair_restriction_quarantine_v84.md`.  The failure is
not a disproof of the candidate zero map.  The literal R07 A.18 residual
has also not yet been proved to satisfy the binding predicate in Section 2.
`verified=false`.  No compatible cofinal lift or Ihara witness is declared.

This note answers the phrase "identify the actual class" precisely.  It does
not mean selecting a promising vector in an abstract cohomology group.  It
means proving that the residual of the fixed common word

\[
 F_{07}^{\mathcal C}=F_{\rm arith}u_{07},
 \qquad \chi_{07}=[x,y][y,z]^{-1},
\tag{1.1}
\]

is represented by one specified relative cocycle, and that restriction of
that cocycle is exactly the cyclic obstruction already used in the literal
successor equation.  Once this comparison is proved, the cyclic
field-outer obstruction is forced to vanish by the full-pair calculation.

## 1. Three classes which must not be identified by notation alone

At one abelian chief edge let \(V\) be the active kernel.  There are three
a priori different objects.

1. The normalized Brunnian obstruction of v72 is

   \[
   o_{\rm Br}(F)=[\beta(F)+\mathscr P(c_0)]
   \in Z^{\rm rel}_3/\mathscr P(\ker E).
   \tag{1.2}
   \]

2. For an index-three pair \(H\lhd P\), a full-pair relative class is

   \[
   \Omega(F)\in K^2(P,H;V)
   :=\ker\bigl(H^2(P,V)\longrightarrow H^2(H,V)\bigr).
   \tag{1.3}
   \]

3. For the cyclic pair

   \[
   (R,D)=(\langle r\rangle,\langle r^3\rangle),
   \qquad R/D\simeq C_3,
   \tag{1.4}
   \]

   the v78 obstruction is

   \[
   \omega(F)=[\beta_{\rm cyc}(F)]\in
   K_{\rm cyc}(V):=
   \frac{\ker J\cap J^6V}{J^8V},
   \qquad J=r-1.
   \tag{1.5}
   \]

There is no valid argument of the form "all three measure the same
pentagon, hence they are equal."  They live in different quotient spaces.
The comparison maps and the literal order conventions are load-bearing.

## 2. The actual-class binding predicate

Fix the multiplication side, the two printed hexagons, the printed-order
five-coface A.18 word, the chosen correction section, and the return
involution.  Say that a chief edge satisfies
`PAIR-A18-BIND(F;P,H,R,D,V)` when the following five statements have been
proved.

**B1 (actual action).**  The action of the actual coarse shadow on the
chief kernel factors through the displayed \(P\)-module \(V\).  The
subgroups \(H\lhd P\) and \(D\lhd R\leq P\) are the literal subgroups
used in the shadow, not isomorphic replacements.

**B2 (literal cocycle).**  Linearizing the actual common-word residual of
the two hexagons and ordered A.18 pentagon gives a normalized inhomogeneous
two-cocycle

\[
 z_F:P\times P\longrightarrow V,
 \qquad dz_F=0.
\tag{2.1}
\]

This is the arity/coface linearization, not the left-Fox presentation
complex.

**B3 (relative nulling).**  A displayed one-cochain \(a_H:H\to V\)
satisfies

\[
 z_F|_{H\times H}=da_H.
\tag{2.2}
\]

Thus \([z_F]\) defines the particular class

\[
 \Omega(F):=[z_F]\in K^2(P,H;V).
\tag{2.3}
\]

**B4 (cyclic comparison).**  Restricting the same cocycle and the same
nulling datum to \((R,D)\), then applying the fixed cyclic periodic
resolution comparison, gives exactly the literal v78 numerator:

\[
 \operatorname{cmp}_{R,D}\bigl([z_F|_{R\times R}]\bigr)
   =[\beta_{\rm cyc}(F)]
   \in (\ker J\cap J^6V)/J^8V.
\tag{2.4}
\]

Every inverse, coface order, conjugation, and return sign used in (2.4)
must be replayed.  Equality merely up to dimension or eigenspace is
insufficient.

**B5 (correction materialization).**  If
\(\beta_{\rm cyc}(F)=J^8u\), the fixed word section sends \(u\) to a
transition-kernel word \(w(u)\) and literal replay proves

\[
 \operatorname{Def}(Fw(u))=1
\tag{2.5}
\]

at this layer, without changing the R07 mark, the two hexagons,
charmingness, the already settled quotients, or the required onto gate.

B1--B4 identify the actual class.  B5 turns class vanishing into an
actual word correction.  Keeping B5 separate is essential: a zero class
without an admissible representative is not yet a successor lift.

## 3. Full-pair exclusion theorem

### Theorem 3.1 (FULL-PAIR-ZERO-IMAGE KILLS THE ACTUAL CYCLIC CLASS)

Assume B1--B4.  If the natural restriction map

\[
 \operatorname{res}_{(R,D)}^{(P,H)}:
 K^2(P,H;V)\longrightarrow K^2(R,D;V)
\tag{3.1}
\]

has zero image, then

\[
 \omega(F)=0\in K_{\rm cyc}(V).
\tag{3.2}
\]

Equivalently,

\[
 \beta_{\rm cyc}(F)\in J^8V,
\tag{3.3}
\]

so there exists \(u\in V\) with

\[
 J^8u=\beta_{\rm cyc}(F).
\tag{3.4}
\]

If B5 also holds, \(w(-u)\) is a literal one-step correction (with the
sign changed if the fixed right-multiplication convention requires it).

#### Proof

By B3, the actual cocycle determines \(\Omega(F)\) in the source of
(3.1).  The zero-image hypothesis gives

\[
 \operatorname{res}_{(R,D)}^{(P,H)}\Omega(F)=0.
\]

The normalized-bar to periodic-resolution comparison is a cochain map and
hence induces a map on relative cohomology.  By B4 its value on this
restricted class is \(\omega(F)\), proving (3.2).  Definition (1.5) says
that the zero class is precisely membership in \(J^8V\), which proves
(3.3)--(3.4).  B5 then supplies the word and the literal replay. \(\square\)

### Corollary 3.2 (NO COORDINATE HUNT ON THE CYCLIC FIELD-OUTER LINE)

Under the hypotheses of Theorem 3.1, the actual common-word residual can
never occupy the nonzero cyclic return-even line, even when that line is
nonzero abstractly.  It is therefore wrong to search that line for an
Ihara counterexample before testing B1--B4.

This conclusion does not require the full relative group
\(K^2(P,H;V)\) to vanish.  A large full-pair kernel may survive while its
entire restriction to the cyclic pair is zero.

## 4. Application to the frozen roof field-outer module

For the frozen module

\[
 V_{\rm mix}=\operatorname{Ind}_{B}^{PSL(2,8)}W_2
\tag{4.1}
\]

with the explicit field-outer action, v81 and
`sol/luna_reply_162_field_outer_full_pair_return_addendum_v1.md` give the
finite candidate statements

\[
 5\leq\dim K^2(P_0,H_0;V_{\rm mix})^+\leq8,
 \qquad
 4\leq\dim K^2(P_0,H_0;V_{\rm mix})^-\leq7,
\tag{4.2}
\]

and, for

\[
 (R,D)=(\langle row36\rangle,\langle row36^3\rangle),
\tag{4.3}
\]

\[
 \operatorname{im}\left[
 K^2(P_0,H_0;V_{\rm mix})
 \longrightarrow K^2(R,D;V_{\rm mix})
 \right]=0.
\tag{4.4}
\]

The producer/addendum says that the target has dimension two with return
signs \((1,1)\), and that the induced map on the only surviving
\(E_\infty^{1,1}\) term is the zero matrix.  The first independent replay
reconstructed several raw dimensions but failed (U^3=1) before this map
was typed.  Thus (4.4) is presently `UNKNOWN`, not cross-checked.  If a
repaired independent checker confirms (4.4), Theorem 3.1 will say:

> if the literal R07 A.18 residual satisfies B1--B4 for this frozen pair,
> its cyclic field-outer class is zero and the equation \(J^8u=\beta\)
> has a solution.

This is stronger than knowing that some abstract classes vanish, but it is
not yet the desired successor.  The presently missing finite receipt is a
lossless construction of \(z_F,a_H\) and the equality (2.4) for the actual
R07 word.  The presently missing word receipt is B5.

## 5. Relation to the inverse-limit lift

Theorem 3.1 is a local actual-class gate inside v82; it is not a substitute
for v82.  At every abelian chief edge one needs the following order.

\[
\begin{array}{c}
\text{literal residual}\ 
\xrightarrow{\mathrm{B1--B4}}
\text{actual relative class}\ 
\xrightarrow{\text{zero image / contraction}}
\text{zero obstruction}\ 
\xrightarrow{\mathrm{B5}}
\text{admissible word correction}.
\end{array}
\tag{5.1}
\]

The v82 natural operator then makes these materialized corrections
compatible under base change.  At a later edge one may not reuse
\((P_0,H_0)\) without proof: one must construct an actual
\(H_n\lhd P_n\), prove \([P_n:H_n]=3\), and supply its nulling datum.
This is the remaining all-stage occurrence/typing problem.

Nonabelian chief edges are separate.  They still require nonemptiness of
the finite accepted set with the same marking, residual-support, and onto
constraints.

## 6. Finite literal anchors and exact frontier

The 616-letter word

\[
 w_{23}=w_2(w_3^{-1}w_2)^8
\tag{6.1}
\]

has canonical signed-list SHA-256
`3680e8bcbac37747467175454b082485b2ae296f1fb05244435d8f44979d4e90`.
The independent GHA replay at run `32808165839` ended in
`R07_P23_JOINT_LITERAL_INDEPENDENT_PASS__FINITE_SCOPE`: the same word has
the exact R07 coarse mark and passes the literal two-hexagon/five-coface
relations in the frozen p=2 and p=3 canaries.  This is a finite
cross-checked anchor, not a cofinal lift.  It has not been losslessly
identified with the projection of the abstract profinite word (1.1), so it
defines a concrete finite branch rather than an authenticated finite
component of that particular profinite construction.

The next finite actual-class experiment must use that exact signed word (or
a losslessly proved equivalent word) and must not replace it merely by a
row key.  Its required output is one of:

1. a typed B1--B5 correction at the next relative Frattini layer;
2. a typed nonzero actual class, which kills only that prefix;
3. a type mismatch or resource-bounded `UNKNOWN`.

The current witness frontier is therefore

```text
FINITE SAME-WORD p2/p3 LITERAL ANCHOR:       CROSS_CHECKED
FULL-PAIR -> CYCLIC RESTRICTION ZERO:        QUARANTINED UNKNOWN
ACTUAL B1--B4 CLASS BINDING:                 OPEN
B5 ADMISSIBLE WORD MATERIALIZATION:          OPEN
ALL-STAGE BINDING / NATURALITY:              OPEN
NONABELIAN ACCEPTED-SET TOTALITY:             OPEN
COMPATIBLE COFINAL R07 LIFT:                 NOT YET CONSTRUCTED
IHARA WITNESS:                               NOT DECLARED
```

The point of this note is that the field-outer cyclic survivor is no
longer an unexplained abstract obstruction.  It has been reduced to one
auditable comparison receipt, B1--B4; if that receipt binds it to the full
pair, it must vanish.
