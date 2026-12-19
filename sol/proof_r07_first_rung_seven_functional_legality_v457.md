# R07 A0: seven-functional legality and the five-direction deficit budget (v457)

Author: Sol / 2026-09-03

Status: candidate paper theorem for the completed `2016 -> 54,432` source
module. It combines the five-dimensional relation-module quotient with the
two normalized-exponent coordinates. It proves that the exact zero-normalized
legal raw source is cut out inside the 54,433-dimensional Cayley cycle space
by between five and seven linear functionals, and that all still-uncomputed
grades together miss the v456 ambient caps by only three to five directions.
It does not compute those directions, decide a physical residual, or produce
a correction word. No A0, COMMON, compatible lift, fake, or Ihara witness is
declared. `verified=false`.

## 1. Raw, augmented, and zero-normalized legal sources

Put \(k=\mathbf F_3\), let \(Q_2\) be the pinned marked quotient of order
54,432, and write

\[
 \Omega=\ker(F(x,y)\to\Delta),\qquad
 \Omega_2=\ker(F(x,y)\to Q_2),\qquad
 \Gamma_2=\Omega_2/\Omega.
\tag{1.1}
\]

The right Fox map of a literal relation gives

\[
 J=J_{Q_2}:\Omega\longrightarrow
 Z_2:=\ker\bigl(k[Q_2]^2\xrightarrow{\partial}k[Q_2]\bigr).
\tag{1.2}
\]

Normal generation by the 44 compact relators and the five-term sequence give

\[
 K_2:=J(\Omega)=\ker\bigl(\tau_2:Z_2\to
 H_1(\Gamma_2;k)\bigr).
\tag{1.3}
\]

The pinned rung computation has

\[
 \dim Z_2=|Q_2|+1=54,433,\qquad
 \dim H_1(\Gamma_2;k)=5,\qquad
 \dim K_2=54,428.
\tag{1.4}
\]

Retain the normalized exponent homomorphism of v399,

\[
 \nu:\Omega\longrightarrow k^2,\qquad
 \nu(c)=\epsilon(c)/18\pmod3.
\tag{1.5}
\]

The two pinned compact exponent directions span \(k^2\), so \(\nu\) is onto.
The actual occurrence owner generates the augmented image

\[
 \widehat K_2:=\operatorname{im}(J,\nu)
       \subseteq Z_2\oplus k^2.
\tag{1.6}
\]

Define the only presently unknown scalar in this section by

\[
 E_2:=\nu(\ker J)\le k^2,\qquad e_2:=\dim E_2\in\{0,1,2\}.
\tag{1.7}
\]

Projection to the Fox coordinate gives the short exact sequence

\[
 0\longrightarrow E_2\longrightarrow\widehat K_2
 \longrightarrow K_2\longrightarrow0.
\tag{1.8}
\]

Indeed, projection is onto by (1.3), and its kernel consists exactly of the
pairs \((0,\nu(c))\) with \(J(c)=0\). Therefore

\[
 \boxed{\dim\widehat K_2=54,428+e_2.}
\tag{1.9}
\]

This deliberately does **not** replace \(e_2\) by two merely because
\(\nu\) itself has rank two. The distinction is the augmented-echelon gate
of v160: the two normalized directions add rank only when they occur on
\(\ker J\).

For an exact A0 correction the normalized coordinate must be zero. Its raw
Fox source is

\[
 S_2:=J(\ker\nu)\le K_2.
\tag{1.10}
\]

There is a canonical quotient functional

\[
 \bar\nu_2:K_2\longrightarrow k^2/E_2,\qquad
 \bar\nu_2(J(c))=\nu(c)+E_2.
\tag{1.11}
\]

It is well-defined because two preimages differ by an element of \(\ker J\),
and it is onto because \(\nu\) is onto. Moreover

\[
 \boxed{S_2=\ker\bar\nu_2,\qquad
        \dim S_2=54,426+e_2.}
\tag{1.12}
\]

For the reverse inclusion in (1.12), if \(\nu(c)\in E_2\), choose
\(d\in\ker J\) with \(\nu(d)=\nu(c)\); then \(cd^{-1}\) has the same Fox row
and normalized exponent zero.

### Theorem 1.1 (seven-functional legality)

After choosing linear extensions from \(K_2\) to \(Z_2\), the exact raw
zero-normalized legal source \(S_2\) is the common kernel of

\[
 \boxed{5+(2-e_2)=7-e_2\in\{5,6,7\}}
\tag{1.13}
\]

linear functionals on \(Z_2\): five coordinates of \(\tau_2\), followed by a
basis of \((k^2/E_2)^*\) applied to \(\bar\nu_2\). The extensions are not
canonical, but their common kernel inside \(\ker\tau_2\) is canonical and is
exactly \(S_2\).

Thus the 44-orbit definition is not a mysterious high-codimension subset of
the Cayley cycle space. At this rung its raw zero-normalized image has
codimension at most seven. This is an equality of source spaces, not yet an
assertion about their physical images.

## 2. Consequence for the remaining five filtered grades

Let \(\widehat U^{(d)}\) be the v444 augmented compact-seed occurrence module
through precision \(d\). Let

\[
 \Phi_6:Z_2\oplus k^2\longrightarrow\widehat{\mathcal O}_6
\]

be the full exact six-tag/PB3 occurrence map on the Fox factor and the
identity on normalized exponent. Task575's identity-occurrence/PB3 argument
and Task578 F6 make \(\Phi_6\) injective on the relevant raw cycles. Normal
generation and the normalized conjugation law then give the type-correct
full-precision identity

\[
 \widehat U^{(6)}=\Phi_6(\widehat K_2)
 \cong\widehat K_2.
\tag{2.1}
\]

Here precision six is exact because \(I^7=0\). In v444 notation put
\(H^{[j]}:=H_{j-1}\) for the transition from precision \(j-1\) to \(j\).
The transition-defect direct sum gives, for \(1\le j\le6\),

\[
 0\longrightarrow H^{[j]}\longrightarrow\widehat U^{(j)}
 \longrightarrow\widehat U^{(j-1)}\longrightarrow0.
\tag{2.1a}
\]

Thus the rank telescope used below is an equality, not an assumed
attainment of an ambient cap.

The sealed precision-zero and first transition ranks are

\[
 \dim\widehat U^{(0)}=2,014,\qquad
 \dim H^{[1]}=6,045,\qquad
 \dim\widehat U^{(1)}=8,059.
\tag{2.2}
\]

These ranks include the exact auxiliary coordinates at precision zero and
the auxiliary-zero transition defects in positive degree. V444's direct-sum
transition theorem therefore gives

\[
 \sum_{d=2}^{6}\dim H^{[d]}
 =\dim\widehat K_2-8,059
 =46,369+e_2.
\tag{2.3}
\]

By the audited v456 theorem, the total liftable-cycle caps in grades two
through six are

\[
 C_2,C_3,C_4,C_5,C_6
 =12,095,14,113,12,099,6,050,2,017,
\tag{2.4}
\]

whose sum is 46,374. Put

\[
 \delta_d=C_d-\dim H^{[d]}\ge0.
\tag{2.5}
\]

Combining (1.9), (2.3), and (2.4) yields the exact global budget

\[
 \boxed{\sum_{d=2}^{6}\delta_d=5-e_2\in\{3,4,5\}.}
\tag{2.6}
\]

This is stronger than five unrelated upper bounds. Across all twenty later
character blocks, the legal transition closures can miss the liftable-cycle
ambient by at most five dimensions in total. In particular,

\[
 12,090\le\dim H^{[2]}\le12,095,
\tag{2.7}
\]

and analogous cap-minus-five lower bounds hold for each later grade. A
purported exhausted closure with a larger deficit is not a negative
mathematical result; it is an incomplete or mistyped transition
presentation.

The attractive number three is therefore conditional, not assumed:

\[
 \sum_{d=2}^{6}\delta_d=3
 \quad\Longleftrightarrow\quad e_2=2.
\tag{2.8}
\]

Determining \(e_2\) is only a zero-, one-, or two-dimensional augmented
kernel question. Alternatively, the completed later-grade ranks determine
it from \(e_2=5-\sum\delta_d\). No rank-two exponent increment is promoted
without one of these exact calculations.

## 3. The direct small-constraint route

Theorem 1.1 gives an exact alternative source description:

1. construct a spanning-tree basis of the 54,433-dimensional \(Z_2\);
2. evaluate the five abelianization rows of \(\tau_2\);
3. construct a basis of \(E_2\le k^2\) with word/coefficient-bearing
   witnesses in \(\ker J\), directly replay their normalized values as in
   v160, and authenticate the induced map \(\bar\nu_2\) on a basis of
   \(K_2\); then append a basis of the \(2-e_2\) quotient-normalized rows;
4. restrict the physical chain map to their common kernel.

For a **NONMEMBER** result, a dual for this constrained physical system is a
complete source-legality certificate after the five \(\tau_2\) rows,
\(E_2\)-witnesses, induced \(\bar\nu_2\) rows, physical map and typed boundary
space have themselves been authenticated. No compact-seed decomposition of
a nonexistent target preimage is then required. For a **MEMBER** result, a
chord coefficient vector is not yet an explicit correction word. It must be
converted once to coefficients in compact seed conjugates, or matched to an
exhausted word-bearing transition presentation, exactly as required by Fable
errata R3 and Task575 F9.

Thus v457 does not discard the current graded closure. It identifies its
entire unknown source quotient as at most five later-grade directions and
offers a seven-row constrained-cycle route for an independent terminal. The
physical lower-first fibre, typed PB3/PB4 boundaries, and one literal MEMBER
ancestry remain separate gates.

## 4. Claim boundary

```text
RAW LEGAL FOX SPACE K2:                  dim 54,428; codim 5 in Z2
AUGMENTED LEGAL SOURCE:                  dim 54,428 + e2, 0 <= e2 <= 2
ZERO-NORMALIZED RAW SOURCE:              dim 54,426 + e2
NUMBER OF LINEAR LEGALITY ROWS:          7 - e2, hence 5..7
TOTAL GRADE-2-THROUGH-6 CAP DEFICIT:      5 - e2, hence 3..5
EXACT VALUE OF e2 / DEFICIT DISTRIBUTION: NOT YET COMPUTED
GRADE-ONE PHYSICAL TERMINAL / A0:         NOT DECIDED
COMMON / COMPATIBLE LIFT / FAKE / IHARA:  NOT DECLARED
verified:                                 false
```

`R07_FIRST_RUNG_SEVEN_FUNCTIONAL_LEGALITY_V457_PAPER_CANDIDATE`
