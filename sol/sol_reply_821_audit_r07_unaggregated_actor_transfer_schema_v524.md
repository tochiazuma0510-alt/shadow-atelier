# Task 821 Sol(max) hostile audit — unaggregated actor-transfer schema v524

## Ruling

`PASS_WITH_EXPLICIT_NARROW_REPAIRS`.

V524 repairs the two substantive type failures found in v523.  The eleven
occurrence/path states remain separate until the final map `alpha`, and a
connection map is evaluated only on the retained source instruction which
produced it.  The pure-transfer subtraction, its order, and the six-family
constructor ABI are mathematically sound as conditional statements.

The result is a useful finite refactoring and checker specification for the
v504 `PHYSICAL-JET-SATURATION` premise.  It is not a new proof that the
premise holds.  A selected transfer table, every constructor preimage, and
their all-refinement naturality are still hypotheses to be emitted and
replayed.

Two points must be made explicit before citation.  First, `C_hat_j` and
`T_j` must have the identical homogeneous source input/output sort and
filtration shift before `H_j=C_hat_j-T_j` is formed; all polynomial sums and
mixed-tree nodes must obey those sorts.  This is required later in v524, but
is not stated at the defining display (2.3).  Second, Section 7's indexed
`u_{0,n}` must be a compatible inverse-system member for an all-depth
conclusion.  A member at one finite A0 owner is not lifted upward by the
transfer table or by Newton iteration.  The exact amendments are given in
Section 7 below.

I read the Task821 commission and all seven commissioned inputs completely,
first line to last.  I made no implementation change, production/GHA run,
git operation, or external computation.

## 1. Unaggregated owner

The replacement of the prematurely aggregated target is genuine.  At each
owner the types are

\[
 e_n:U_n\to D_n^{\rm rel},\qquad
 \widetilde q_n:U_n\to\widetilde E_n,
 \qquad\alpha_n:\widetilde E_n\to L_n,
\]

with

\[
 \widetilde E_n=\bigoplus_{o=1}^{11}E^{\rm tag}_{n,o},
 \qquad q_n=\alpha_n\widetilde q_n=B_ne_n.
\]

Occurrence id, actor/path derivative state, moving prefix, inverse/sign
convention, filtration, side, boundary, and localization owner are retained
inside the summands.  Equal printed vectors do not identify source records.
Consequently the primitive block

\[
 \widetilde A_{j,n}:\widetilde E_n\to\widetilde E_n
\]

acts before `alpha_n`.  There is no displayed or used endomorphism of
`L_n`, and no claim that an action descends through `alpha_n`.  Individual
auxiliary-field blocks may be semilinear, but their restriction to
`k=F_3` is linear, which is the only scalar structure used by the theorem.

This repair is valid provided `E^{tag}_{n,o}` means the explicitly based
tagged state named in Sections 1 and 8, rather than the image quotient of an
untagged endpoint map.  Section 8 correctly requires those bases and pins in
the certificate, so this is an auditable datum rather than an assumed
descent.

The unaggregated commutator split is also well typed:

\[
 \widetilde q_n\widehat C_{j,n},\quad
 \widetilde A_{j,n}\widetilde q_n,
 \quad\widetilde K_{j,n}:U_n\longrightarrow\widetilde E_n.
\]

Equation (1.3) is required as a direct eleven-slot literal replay.  Applying
`alpha_n` only afterward recovers the printed physical equality.  Thus v524
does not reintroduce v523's unproved action on an aggregated target.

## 2. Map and composition type check

The displayed maps have the following actual uses:

| symbol | domain | codomain | permitted composition |
|---|---|---|---|
| `q_tilde_n` | `U_n` | `E_tilde_n` | followed by `A_tilde` or `alpha` |
| `A_tilde_j,n` | `E_tilde_n` | `E_tilde_n` | pure target replay only |
| `C_hat_j,n` | `U_n` | `U_n` | restricted to invariant `U_*n` |
| `T_j,n` | `U_*n` | `U_*n` | reusable source operation |
| `H_j,n` | `U_*n` | `U_*n` | reusable source operation |
| `K_tilde_j,n` | `U_n` | `E_tilde_n` | evaluated on an actual source record only |

Equation (2.2) has type `U_*n -> E_tilde_n` on both sides.  Invariance of
`U_*n` under `C_hat_j,n`, together with the declared endomorphism `T_j,n`,
makes (2.3) source-valued.  For a genuinely typed/filtered grammar, however,
ordinary membership in the total direct sum is not enough: the two summands
must have the same source output sort, side/owner, and degree shift.  Those
equalities are demanded in Sections 4, 6, and 8, but should be placed in the
definition of the transfer table so that (2.3) is intrinsically typed.

Proposition 3.1 uses only the endomorphisms `T_j` and `A_tilde_j`; it makes no
connection substitution.  Its statement is correct when `f` is an ordered,
well-typed homogeneous operator syntax (or when the operators have been
explicitly extended as sort-preserving blocks on the total direct sums).
Terms which are added must have the same endpoint sort and total degree.

Proposition 3.2 fixes the former `K` error exactly.  In the `H` case it uses

\[
 Q_n(H_{j,n}S)
   =\widetilde K_{j,n}(\llbracket S\rrbracket_U),
\]

where the argument lies in `U_*n subset U_n`.  It never writes
`K_tilde_j(Q_n(S))`, `K_tilde_i K_tilde_j`, or otherwise treats
`K_tilde_j:U_n->E_tilde_n` as a target endomorphism.  The induction is valid
because `T_j` and `H_j` return retained legal source records.  The text also
correctly disclaims every arbitrary target polynomial containing `K`.

For literal citation, a mixed-tree addition should be understood as an
ordered source product with coefficient two represented by inverse, carrying
one chronological word/DAG spelling.  Section 4 already requires that
spelling for every emitted row; it must not be replaced in an implementation
by an unordered collected coefficient vector.

## 3. Subtraction, order, semilinearity, and non-circularity

The algebraic subtraction is exact:

\[
\begin{aligned}
 \widetilde q_nH_{j,n}
 &=\widetilde q_n(\widehat C_{j,n}-T_{j,n})\\
 &=(\widetilde A_{j,n}\widetilde q_n+\widetilde K_{j,n})
   -\widetilde A_{j,n}\widetilde q_n\\
 &=\widetilde K_{j,n}.
\end{aligned}
\]

At the literal level the order is the commutator word followed by the inverse
of the selected pure-transfer word.  In `F_3`, coefficient two is `-1`, hence
that inverse, not a second unsigned copy.  No factor is commuted and no actor
tuple is reversed.  Subsequent actors are applied to the actual `T/H` source
output, so their path labels and semilinear blocks remain those of the
chronological record.

The filtration assertion is conditional but correctly located.  `T_j` must
have the same declared shift as the pure part of `C_hat_j`, and the direct
constructor rows must show the one-step gains.  Under those homogeneous
receipts, subtraction preserves the intended grade and `H_j` has the grade
of the paired connection.  Merely observing equality after `alpha` would not
suffice; v524 requires equality in all eleven tagged states.

There is no hidden use of the preimage being constructed.  Each `T_j` basis
column is selected first and its complete physical Fox value is replayed
directly against `A_tilde_j q_tilde`.  It is expressly forbidden to derive
`T_j` by choosing `H_j` or a connection preimage and rearranging the
commutator split.  Only after that independent positive column is fixed is
`H_j=C_hat_j-T_j` formed.  Allowing commutator constructors inside the
selected `T_j` word is harmless because its complete value, including every
connection contribution, must be replayed.

## 4. Six-family v504 constructor comparison

Section 4 contains all six required families and does not omit the path term
which invalidated earlier value-only arguments.

| v504 source | required term | v524 status |
|---|---|---|
| (3.5), relative commutator | `(p-1)r_x` and `(1-[p,x])dx`, with `(1-pxp^-1)dp` retained in the leading jet | present; later paired connections are typed `H` source steps |
| (3.6), fixed conjugation | fixed `g` transport and `(1-gxg^-1)dg` | both present; `dg` is explicitly nonerasable |
| (3.7), cube | ordered `(x-1)^2 dx` and the characteristic-three gain | present |
| (3.8), product | every child remainder and every chronological `(x_1...x_{i-1}-1)dx_i` | present |
| (3.9), inverse | `-x^-1 r_x+(1-x^-1)ell(x)` | present with side, order, and coefficient two |
| moving prefix | fixed-to-moving difference, derivative/path term, one-step gain, eleven distinct prefixes | present |

The per-row fields are also the correct positive ABI: constructor and
input/output sorts, degree/gain, selected coordinates in `U_*n`, complete
ordered literal ancestry, eleven direct replays before final aggregation,
side/boundary/localization owners, and reduction squares.  The left side is
evaluated from the literal constructor and the right side from the selected
mixed source tree.  A named “remainder preimage” without those coordinates
and replays is explicitly excluded.

Accordingly there is no missing constructor family or load-bearing path term.
But the table is a hypothesis, not a consequence of the pure-transfer table.
Supplying its selected rows is almost exactly v504 Definition 3.1's local
constructor-closure burden.  The `T/H` organization may make that finite
certificate smaller and more reusable; it does not prove that the rows
exist.

## 5. Reduction squares and the status of Theorem 6.1

For `m succeq n`, every displayed equation in (5.1) has the correct direction
and matching source/codomain:

- `rE q_tilde_m = q_tilde_n rU` maps `U_*m -> E_tilde_n`;
- `rL alpha_m = alpha_n rE` maps `E_tilde_m -> L_n`;
- `rE A_m = A_n rE` maps `E_tilde_m -> E_tilde_n`;
- `rU T_m = T_n rU` and `rU C_hat_m = C_hat_n rU` map
  `U_*m -> U_*n`; and
- `rE K_tilde_m = K_tilde_n rU` maps `U_*m -> E_tilde_n`.

The first two imply the aggregated square

\[
 r^L_{m,n}q_m=q_nr^U_{m,n}.
\]

Subtracting the `C_hat` and `T` squares gives (5.2) with the correct type:

\[
 r^U_{m,n}H_{j,m}=H_{j,n}r^U_{m,n}:U_{*,m}\to U_{*,n}.
\]

No `alpha A = A alpha` square is asserted or needed.  That omission is
intentional because there is no common actor on the printed aggregate.

For a literal-word certificate, the prose requirement that owner and ancestry
fields reduce must be read to include structural reduction of the word map
and literal evaluation, for example

\[
 r^D_{m,n}e_m=e_nr^U_{m,n},
\]

as well as the displayed residual squares.  This should be added to the ABI
list rather than left implicit; otherwise (5.1) alone controls target
records but does not certify that their attached legal source words are the
reductions of one another.

Theorem 6.1 is valid with those types.  Structural induction chooses the
emitted row for each of the six constructors, Proposition 3.1 handles pure
ordered factors, Proposition 3.2 handles interleaved paired connections on
their source prefixes, and (5.1)--(5.2) makes the induction simultaneous
over the registered cofinal system.

It does not derive an all-refinement table from one owner.  Its hypothesis is
either the whole compatible family or a genuinely finite functorial schema
whose specialization and reduction identities have themselves been proved
for every registered refinement.  Thus it genuinely *handles* every
refinement conditionally, but does not establish one.  In logical strength it
is a structured finite presentation of the v504 ABI, not a new existence
theorem and not a proof of `PHYSICAL-JET-SATURATION` for R07.

## 6. Exact one-member boundary

At one fixed owner `n`, a single accepted full path-bearing member

\[
 \widetilde q_nu_{0,n}=\widetilde\rho_n
\]

is enough to produce the required target basis only if all of the following
are additionally emitted and directly replayed:

1. the preregistered transfer/commutator/constructor table and closure of
   `U_*n` already exist independently of that residual;
2. a typed homogeneous basis `b_{a,n}` of the whole target state required by
   the constructor table is fixed;
3. fixed ordered, sort-correct polynomials satisfy the actual eleven-slot
   identities
   `b_{a,n}=f_{a,n}(A_tilde_n) rho_tilde_n`, including constant terms; and
4. every source realization `f_{a,n}(T_n)u_{0,n}` carries its legal literal
   word, degree, side/owner, and direct replay.

Then Proposition 3.1 proves the same-owner section.  Connections reached from
those records are supplied by `H` in the mixed syntax, not by a target
polynomial in `K`.  Abstract dimension equality, cyclicity after aggregation,
or a large untyped module orbit proves none of these receipts.

If the cyclic identities fail, the stated fallback is correct only after
emitting full path-bearing members for a finite typed generating family and
the exact ordered spanning identities.  For an inverse-system conclusion,
those generator members and identities must themselves form compatible
families or arise from one checked functorial schema.

The all-depth initial gate is stronger than one finite A0 success.  One must
have

\[
 u_0=(u_{0,n})_n\in\varprojlim_n U_{*,n},\qquad
 r^U_{m,n}u_{0,m}=u_{0,n},
 \qquad\widetilde q_nu_{0,n}=\widetilde\rho_n,
\]

and hence `rE rho_tilde_m = rho_tilde_n`, together with compatible cyclic or
generator receipts.  Equivalently, one may separately prove that the finite
fibres of full path-bearing preimages have a nonempty inverse limit.  Mere
nonemptiness at the first owner, or even unrelated nonempty fibres at every
owner, is insufficient.

This compatibility is not created by `T`, `H`, or the Newton recursion.
Reduction maps point from finer owners to coarser owners; a natural transfer
table transports an already compatible source family but supplies no lift of
`u_{0,n}` to a finer owner.  V504 Theorem 6.1 therefore assumes
`Phi(w_0) in B(P)` with `P` the completed inverse-limit source.  Its Newton
iteration starts only after that compatible initial preimage exists.
V524's last paragraph of Section 7 correctly denies that an isolated MEMBER
is enough, but the phrase “a single accepted starting A0 member propagates”
is unsafe unless “member” is explicitly defined to mean this inverse-limit
element.

## 7. Citation-ready corrected theorem and claim boundary

The following is the exact safe theorem.

> Let the registered cofinal owner system carry explicitly based typed
> filtered spaces `U_*n`, `E_tilde_n`, and `L_n`, with structural source and
> target reductions.  For every primitive sort, let `C_hat_j,n` and `T_j,n`
> be homogeneous source maps with the same input/output sort, owner, and
> filtration shift; put `H_j,n=C_hat_j,n-T_j,n`.  Assume the directly replayed
> unaggregated identities
> `q_tilde C_hat=A_tilde q_tilde+K_tilde` and
> `q_tilde T=A_tilde q_tilde`, closure of the legal source under all named
> source operations and fixed transports, the complete six-family selected
> constructor table with one ordered literal source per row, and all source,
> evaluation, eleven-slot, aggregation, operator, degree, owner, and ancestry
> reduction squares.  Then this inverse-system source is
> `PHYSICAL-JET-SATURATED` in the sense of v504 Definition 3.1.

This conditional theorem is proved by the pure and mixed structural
inductions in v524.  Combining it with v504's Newton theorem additionally
requires all of v504's compactness/strictness/continuity/Cauchy hypotheses and
an initial full path-bearing member in the completed inverse-limit source.
If one such compatible member is to generate a whole target basis, compatible
typed cyclic identities (7.1), or compatible additional generator members
and spanning identities, are further required.

The smallest textual repairs to v524 are therefore:

1. state at (2.1)--(2.3) that `T_j` and `C_hat_j` have identical homogeneous
   source bidegrees/sorts and restrict every polynomial/mixed sum accordingly;
2. add structural literal-evaluation/word naturality to the displayed ABI
   squares; and
3. replace Section 7's all-depth “single A0 member” wording by the explicit
   compatible-family equation above, or add a separate nonempty compact-fibre
   theorem which constructs that family.

These are finite typing and premise repairs; they do not require a new actor
strategy.  After them, v524 is citation-ready as a **conditional paper
criterion and positive-certificate ABI only**.  No actual A0 full member,
A4/P1 pure-transfer or constructor table, all-refinement naturality receipt,
`PHYSICAL-JET-SATURATION`, coherent R07 lift, fake certificate, or Ihara
witness has been produced.  There is no producer/checker artifact here to
call cross-checked, and no Lean certificate.

verified=false
VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS
