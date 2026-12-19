# R07: Fox-jet transparent normalization on the coarse tower (v461)

Author: Sol / 2026-09-03

Status: candidate corollary of the independently accepted v459--v460
normalizer words.  It records the exact interface with the occurrence-bearing
physical map: normalized exponent can be killed without changing any
first-Fox-jet calculation at the 504, 2016, 54432, or Q0 floors.  It does not
decide the physical fibre or extend below `Omega_0`.  `verified=false`.

## 1. The first Fox jet

Let `F=F(x,y)`, and for a quotient `Q` of the pinned `Q0` put

\[
 R_Q=\ker(F\to Q),\qquad
 J_Q:\Omega\longrightarrow H_1(R_Q;\mathbf F_3).
 \tag{1.1}
\]

For a word whose image in `Q` is the identity, its right Fox row is a cycle
in the Cayley graph of `Q`.  Since that graph has no two-cells, its first
homology is literally the cycle space.  Thus equality under `J_Q` is equality
of the mod-three first Fox row, not merely equality modulo an unrecorded
two-boundary.

Package the quotient value and Fox row as the first jet

\[
 \operatorname {jet}_Q(w)=(\bar w,\partial_Qw).
 \tag{1.2}
\]

The crossed Fox product and inverse rules make (1.2) a homomorphism into the
usual semidirect first-jet group.  Consequently equal first jets remain equal
after multiplication, inversion, conjugation, commutator formation, and
substitution into any fixed word context.  This statement is made before any
occurrence is evaluated; it therefore does not identify the distinct
semilinear actor actions and does not exchange
`(p-1)delta(a)` with `(a-1)delta(p)`.

## 2. The two literal invisible words

Use the literal words of v459,

\[
 c_x=(q_1q_6^{-2}q_7^4q_9)^9,\qquad
 c_y=(q_8^{-1}q_4^{-1})^9.                 \tag{2.1}
\]

V459 and the independent Task585 audit give

\[
 c_x,c_y\in\Omega,\qquad
 \nu(c_x)=e_x,\quad\nu(c_y)=e_y.           \tag{2.2}
\]

V460 and the independent Task586 audit give, for every quotient `Q` of
`Q0`,

\[
 J_Q(c_x)=J_Q(c_y)=0.                       \tag{2.3}
\]

Both words also have trivial quotient value because `Omega` is contained in
every `R_Q`.  Hence

\[
 \operatorname {jet}_Q(c_x)=
 \operatorname {jet}_Q(c_y)=\operatorname {jet}_Q(1).       \tag{2.4}
\]

This is the useful strengthening of saying only that they correct two scalar
coordinates: they are invisible to the complete first-order word calculus at
every floor in the coarse tower.

## 3. Transparent closed-form normalization

For `c in Omega`, write `nu(c)=(a,b)` with canonical representatives
`a,b in {0,1,2}` and set

\[
 \mathcal N(c)=c c_x^{-a}c_y^{-b}.           \tag{3.1}
\]

### Theorem 3.1 (FOX-JET TRANSPARENCY)

For every quotient `Q` of `Q0`,

\[
 \nu(\mathcal N(c))=0,\qquad
 \operatorname {jet}_Q(\mathcal N(c))=
 \operatorname {jet}_Q(c).                  \tag{3.2}
\]

Moreover, if `C[-]` is any fixed typed instruction-tree context assembled
from multiplication, inversion, conjugation and commutators, then

\[
 \operatorname {jet}_Q(C[\mathcal N(c)])=
 \operatorname {jet}_Q(C[c]).                \tag{3.3}
\]

#### Proof

The normalized-exponent equality is v460.  Equations (2.4) and the crossed
product law give the jet equality in (3.2).  Congruence of equality under the
four first-jet operations, by structural induction on `C`, gives (3.3).
No averaging or common-action identification occurs.  \(\square\)

## 4. Consequence for the actual coarse-floor physical map

For each of the eleven registered occurrences \(o\), let
\(\sigma_{Q,o}:F\to P_{Q,o}\) be its actual word homomorphism, including its
registered substitution, and let \(j_{Q,o}\) be its quotient-value plus Fox-row
jet before prefix, sign and inverse processing.  Each \(\sigma_{Q,o}\)
factors through `Q0`: its underlying substitution is one of the five pinned
maps on which the complete \(q_1,\ldots,q_{19}\) roster vanishes.  Hence
\(r_x,r_y\in\ker\sigma_{Q,o}\), separately for every \(o\), and

\[
 \partial_{Q,o}(r_i^9)
 =\sum_{j=0}^{8}\overline{r_i}^{\,j}\partial_{Q,o}(r_i)
 =9\partial_{Q,o}(r_i)=0
 \qquad(i=x,y).                              \tag{4.1}
\]

Thus \(j_{Q,o}(c_i)=j_{Q,o}(1)\) occurrence by occurrence.  Put
\[
 E_Q=(j_{Q,o})_{o=1}^{11}.
\]
For the registered word-level linearized operator, the same-owner ABI means
precisely that a fixed typed aggregation/localization map \(A_Q\), retaining
each prefix, actor, inverse convention, sign and H1/H2/pentagon tag
separately, satisfies

\[
 B_Q^{\rm raw}=A_Q\circ E_Q.                 \tag{4.2}
\]

This is an explicit premise about the registered occurrence ABI, not a
deduction from one unindexed jet and not evidence that an unaudited
implementation realizes the ABI.  Componentwise jet congruence now gives
\(E_Q(\mathcal N(c))=E_Q(c)\), and therefore

\[
 \boxed{B_Q^{\rm raw}(\mathcal N(c))=B_Q^{\rm raw}(c)}.     \tag{4.3}
\]

at `Q=504,2016,54432,Q0`, and indeed at every quotient of `Q0` for which the
same occurrence factorization is authenticated.

Independently of that physical factorization, (3.2) gives constructively

\[
 S_Q=J_Q(\ker\nu)=J_Q(\Omega)=K_Q.            \tag{4.4}
\]

For the order-54432 first rung, (4.4) is the already audited equality
`S2=K2`, now equipped with the literal conversion (3.1).  Within the raw
source-legality component, \(S_2=K_2=\ker\tau_2\); hence normalized exponent
adds no source-legality row beyond the five \(\tau_2\) coordinates.  The
physical H1/H2/pentagon map, typed boundary image, and positive literal
ancestry remain separate gates.  Under the occurrence-factorization premise
above, a word-bearing positive raw ancestry is converted by (3.1) to an
explicit zero-\(\nu\) ancestry with the same physical residual.

## 5. Compatibility and instruction-tree persistence

Let \(T\) be one word-bearing source instruction with literal realization
\(w(T)\in\Omega\), and put \((a,b)=\nu(w(T))\).  Define the normalized source
instruction \(\mathcal N^{\rm lit}(T)\) by appending the fixed literal suffix
\(c_x^{-a}c_y^{-b}\) before any floor is evaluated.  Let
\({\rm ev}_{Q'}\) and \({\rm ev}_Q\) be two adjacent registered
occurrence-wise evaluations.  Assuming the v395 naturality condition for
every word-bearing instruction, including the two suffix words, gives the
well-typed identity

\[
 r^D_Q{\rm ev}_{Q'}(\mathcal N^{\rm lit}(T))
 ={\rm ev}_Q(\mathcal N^{\rm lit}(T)).                       \tag{5.1}
\]

Thus one common normalized literal instruction is compatible with both
coarse floors.  One may not rewrite (5.1) as a stage-level normalization on
unaugmented \(D_Q\): the finite jet forgets \(\nu\).  Such notation is allowed
only after the stage object has been augmented with authenticated literal or
\(\nu\)-ancestry.

For \(c,d\in\Omega\) and \(s\in F\), normality and exponent sums give

\[
 \nu(cd)=\nu(c)+\nu(d),\quad
 \nu(c^{-1})=-\nu(c),\quad
 \nu(scs^{-1})=\nu(c),\quad
 \nu([s,c])=0.                                                \tag{5.2}
\]

Consequently products and inverses of zero-\(\nu\) correction leaves stay
zero, arbitrary actors may conjugate them without changing \(\nu\), and
commutators have zero exponent.  This does not apply \(\nu\) to an actor leaf
outside \(\Omega\), and an arbitrary multiplication-typed tree is not thereby
asserted to be a correction word.

This removes normalized-exponent bookkeeping from the finite coarse-tower
part of the v395 recursion.  It does **not** prove the substantive v395 gate

\[
 B_{n+1}(\ker r^D_n)=\ker r^L_n,              \tag{5.3}
\]

nor the class-specific membership of the next defect.  Those remain the
relative-kernel/image problem after A0.

## 6. Boundary and v220 effect

The result is useful in exactly one direction: a raw physical solution is
not lost when zero normalized exponent is imposed, and the conversion is a
fixed literal suffix compatible with the registered coarse reductions.  It
does not manufacture a raw physical solution.  For refinements below
`Omega_0`, the words preceding the ninth powers need not lie in the finer
kernel, so (2.3) and the whole argument must not be reused without a new
relative-kernel proof.

```text
COARSE-TOWER NORMALIZATION WORDS:          LITERAL AND STAGE-INDEPENDENT
ALL FIRST-FOX OCCURRENCES PRESERVED:       YES, UNDER THE EXPLICIT ABI PREMISE
RAW MEMBER <-> ZERO-NU MEMBER:             YES AT THE COARSE FLOORS
EXTRA NU RAW-LEGALITY ROWS AT 54432:       ZERO; FIVE TAU ROWS REMAIN
PHYSICAL A0 MEMBER/NONMEMBER:              STILL OPEN
SUCCESSOR RELATIVE-KERNEL EQUALITY:        STILL OPEN
BELOW Omega_0 / COFINAL / FAKE / IHARA:    NOT DECLARED
verified:                                  false
```

`R07_FOX_JET_TRANSPARENT_NORMALIZER_V461_PAPER_CANDIDATE`
