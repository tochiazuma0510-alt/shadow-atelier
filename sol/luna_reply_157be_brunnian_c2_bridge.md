# 157be — Brunnian–Moore C2 bridge: hostile audit

## Scope and source check

I used the displayed formulas in the primary PDFs, not text extraction alone. In
2008.00066-what-are-gt-shadows.pdf, p. 13, (2.20) is

\[
 \varphi_{234}(f)\,\varphi_{1,23,4}(f)\,\varphi_{123}(f)
 =\varphi_{1,2,34}(f)\,\varphi_{12,3,4}(f)\pmod {\mathcal N}.
\]

Thus, moving the right-hand side to the left in exactly that order gives

\[
D(f)=\varphi_{12,3,4}(f)^{-1}\varphi_{1,2,34}(f)^{-1}
      \varphi_{234}(f)\varphi_{1,23,4}(f)\varphi_{123}(f),
\]

which is precisely the word in the task. No inversion or reordering was made.
The generator formulas in (A.18)–(A.19) are on p. 49 (same PDF); the central
relation used below is (A.5), p. 44.

For the Cohen–Wu input, the page images used were pp. 171–175 and 182–185,
190. The relevant displayed formulas are Theorem 3.2 (p. 173), Theorem 3.4
(p. 174), Theorem 3.5 (p. 175), Theorem 5.1 (p. 182), Definition 6.1 and
Theorem 6.8 (pp. 183 and 185), and Question 8(7) (p. 190).

## Gate A — Brunnian membership: PASS

Write the five factors in the task's order as

\[
\begin{aligned}
A&=f(x_{13}x_{23},x_{34})^{-1},&
B&=f(x_{12},x_{23}x_{24})^{-1},\\
C&=f(x_{23},x_{34}),&
E&=f(x_{12}x_{13},x_{24}x_{34}),\\
F&=f(x_{12},x_{23}),
\end{aligned}
\qquad D(f)=A B C E F.
\]

Let \(\delta_r\) delete the old strand \(r\), then renumber. In the target
PB_3, put \(X=x_{12},Y=x_{13},Z=x_{23}\), and put \(u=f(X,Z)\). The four
deletion maps on the six old generators are

\[
\begin{array}{c|rrrrrr}
 &x_{12}&x_{13}&x_{14}&x_{23}&x_{24}&x_{34}\\ \hline
\delta_1&1&1&1&X&Y&Z\\
\delta_2&1&X&Y&1&1&Z\\
\delta_3&X&1&Y&1&Z&1\\
\delta_4&X&Y&1&Z&1&1.
\end{array}
\]

Substitution into all five factors gives the complete cancellation table:

\[
\begin{array}{c|ccccc|c}
 &A&B&C&E&F&\delta_r(D(f))\\ \hline
\delta_1&u^{-1}&1&u&1&1&1\\
\delta_2&u^{-1}&1&1&u&1&1\\
\delta_3&1&u^{-1}&1&u&1&1\\
\delta_4&1&u^{-1}&1&1&u&1.
\end{array}
\]

For example, under \(\delta_1\), the five arguments are respectively
\((X,Z),(1,XY),(X,Z),(1,YZ),(1,X)\); under \(\delta_3\), they are
\((1,1),(X,Z),(1,1),(X,Z),(X,1)\). The other two rows are equally literal.

The only input in the entries marked 1 is
\[
 f(1,w)=f(w,1)=1 \qquad(f\in[F_2,F_2]),
\]
because the one-generator endpoint maps have abelian image. No hexagon, no
marking m, and no GT relation is used. Therefore
\[
             D([F_2,F_2])\subseteq \operatorname{Brun}_4.
\]

## Gate B — Theta_3-membership: REFUTED

First, the exact low-dimensional Theta-words are as follows. From the
naive cabling and the unique simplicial extension in Cohen–Wu Theorem 5.1
(p. 182),

\[
\begin{aligned}
\Theta_2(y_1)&=x_{13}x_{23}=c x_{12}^{-1},\\
\Theta_2(y_2)&=x_{12}x_{13}=c x_{23}^{-1},
\end{aligned}
\qquad c=x_{23}x_{12}x_{13}=x_{12}x_{13}x_{23},
\]

and

\[
\begin{aligned}
\Theta_3(y_1)&=x_{14}x_{24}x_{34},\\
\Theta_3(y_2)&=x_{13}x_{23}x_{14}x_{24},\\
\Theta_3(y_3)&=x_{12}x_{13}x_{14}.
\end{aligned}
\]

The associated degree-one words agree with Cohen–Wu Theorem 3.2, p. 173:
\(B_{14}+B_{24}+B_{34}\), \(B_{13}+B_{23}+B_{14}+B_{24}\), and
\(B_{12}+B_{13}+B_{14}\), respectively.

The tempting lower-dimensional observation is correct but insufficient. Since
\(c\) is central, every \(f\in[F_2,F_2]\) has zero exponent sum in both
variables, and replacing \(x_{12},x_{23}\) by
\(\Theta_2(y_1^{-1})=x_{12}c^{-1}\) and
\(\Theta_2(y_2^{-1})=x_{23}c^{-1}\) cancels all central powers. Hence
\([F_2,F_2]\subseteq\Theta_2(F_2)\). This says nothing about the two endpoint
cofaces in the pentagon.

The three middle cofaces are the actual simplicial duplications
\[
\begin{array}{c|cc}
s_0&x_{12}\mapsto x_{13}x_{23}&x_{23}\mapsto x_{34}\\
s_1&x_{12}\mapsto x_{12}x_{13}&x_{23}\mapsto x_{24}x_{34}\\
s_2&x_{12}\mapsto x_{12}&x_{23}\mapsto x_{23}x_{24},
\end{array}
\]
whereas \(\varphi_{123}\) and \(\varphi_{234}\) are endpoint embeddings.
They are not automatically Theta_3-images.

Here is an explicit separating counterexample. Take the literal free word
\[
              f_0=x_{12}^{-1}x_{23}^{-1}x_{12}x_{23}\in[F_2,F_2].
\]
Let \(B_{ij}\) denote the degree-one class of \(x_{ij}\) in the descending
central-series Lie algebra. Cohen–Wu Theorem 3.4, p. 174, identifies this
Lie algebra with the free Lie algebra modulo the infinitesimal braid relations.
Put
\[
 a=B_{14}+B_{24}+B_{34},\quad
 b=B_{13}+B_{23}+B_{14}+B_{24},\quad
 c'=B_{12}+B_{13}+B_{14}.
\]
Theorem 3.5, p. 175, says that the associated-graded map of Theta_3 is
injective, and its degree-three image is spanned by the nested brackets
\([r,[s,t]]\) with \(r,s,t\in\{a,b,c'\}\).

### Erratum to the first draft

The previously written nine-word functional was not a separator. In the
correct expansion the coefficient of \(B_{23}B_{34}B_{13}\) is \(-1\), not
\(+1\), so that nine-word pairing is zero. The omitted disjoint infinitesimal
braid relation \([B_{14},B_{23}]=0\) is also included below. The following
35-term functional is the replacement.

Define a rational linear functional on degree-three associative words by the
following complete list (all unlisted words have value zero):

\[
\begin{array}{c|r@{\qquad}c|r@{\qquad}c|r}
(12,13,13)&1&(12,14,14)&1&(13,12,14)&1\\
(13,12,24)&-1&(13,14,23)&-1&(13,14,24)&1\\
(13,23,14)&-1&(13,23,24)&1&(13,34,23)&1\\
(13,34,24)&-1&(14,13,13)&-1&(14,14,13)&-1\\
(14,14,34)&1&(14,23,24)&-1&(14,34,13)&1\\
(14,34,23)&-1&(14,34,24)&1&(23,12,13)&1\\
(23,12,14)&-1&(23,12,24)&1&(23,13,13)&-1\\
(23,14,24)&-1&(23,23,12)&1&(23,23,13)&-1\\
(23,23,24)&-1&(23,23,34)&1&(23,34,24)&1\\
(24,12,14)&1&(24,14,14)&-1&(24,23,24)&1\\
(24,24,12)&1&(24,24,14)&-1&(24,24,23)&1\\
(34,13,13)&1&(34,24,24)&1&
\end{array}
\]

Here \((13,12,24)\), for example, means the word
\(B_{13}B_{12}B_{24}\). Direct substitution into the 180 degree-three
left/right multiples of all infinitesimal braid relators (including the three
disjoint pairs \((12,34),(13,24),(14,23)\)) gives zero. Direct substitution
also gives zero on all 27 nested brackets
\([r,[s,t]]\) with \(r,s,t\in\{a,b,c'\}\). Thus this functional factors
through the degree-three quotient and annihilates
\(\operatorname{gr}_3\Theta_3(F_3)\). Equivalently, the rational row-space
ranks are 126 for the relator multiples, 134 after the Theta nested-bracket
rows are added, and 135 after the defect row is added.

Expand the five factors of \(D(f_0)\) in the group-ring filtration
\(x_{ij}=1+B_{ij}\). Degree one is zero and degree two is
\[
 [B_{12},B_{34}]+[B_{13},B_{24}]=0
\]
by the disjoint-pair relations. The corrected signed expansion has, among the
nine words used in the first draft,

\[
\begin{array}{c|rrrr}
w&B_{13}B_{24}B_{34}&B_{23}B_{13}B_{34}&B_{23}B_{34}B_{13}&B_{24}B_{13}B_{34}\\ \hline
[D(f_0)]_3(w)&1&1&-1&-1.
\end{array}
\]

For the replacement functional, the only nonzero coefficients of
\([D(f_0)]_3\) on its 35-word support are
\[
\begin{array}{c|rrr}
w&B_{13}B_{12}B_{24}&B_{13}B_{34}B_{23}&B_{23}B_{12}B_{24}\\ \hline
[D(f_0)]_3(w)&-1&-1&1\\
\lambda(w)&-1&1&1
\end{array}
\]
and all other words in that support have coefficient zero. Consequently
\[
                  \lambda([D(f_0)]_3)=1-1+1=1\ne0.
\]

If \(D(f_0)\) were in \(\Theta_3(F_3)\), injectivity of the degree-one and
degree-two maps would force a preimage word to lie in \(\Gamma^3(F_3)\), and
its degree-three class would be in the nested-bracket span annihilated by
\(\lambda\), a contradiction. Therefore
\[
              D(f_0)\notin\Theta_3(F_3),\qquad
              D(f_0)\notin\Theta_3(F_3)\cap\operatorname{Brun}_4.
\]

This is a discrete, symbolic counterexample to the Gate-B statement quantified
over \([F_2,F_2]\). It is not a claim that \(f_0\) satisfies the GT hexagons;
restricting the quantifier to a separately enumerated hexagon solution would be
a different assertion and would require a new proof.

## Gate C — Moore C2 class: NOT ENTERED

Cohen–Wu Theorem 6.8 (p. 185) gives, for elements that are already in the
special subgroup,
\[
\frac{\Theta_3(F_3)\cap\operatorname{Brun}_4}
     {\Theta_3(F_3)\cap d_0(\operatorname{QBrun}_5)}
 \cong \pi_4(S^2)\cong C_2.
\]
But Gate B fails, so \(D(f_0)\) has no \(\omega(f_0)\) in this quotient. The
theorem cannot be used to project an arbitrary Brunnian pentagon defect into
that quotient.

## Gate D — typed finite lift: FAIL-CLOSED even conditionally

### Simplicial degree bookkeeping

In the Cohen–Wu simplicial group, \(F[S^1]_2=F_2\) maps under
\(\Theta_2\) to \(P_3=AP_2\). The five cofaces used in the pentagon take this
degree-2 datum to \(D(f)\in P_4=AP_3\), which is the degree-3 Moore-cycle
level. A Moore boundary at this level has the form
\[
 q\in\operatorname{QBrun}_5\subset P_5=AP_4,\qquad
 d_0(q)\in P_4=AP_3.
\]
Thus Theorem 6.8 compares a degree-3 cycle with the \(d_0\)-image of a
degree-4 filler. An allowed representative change \(f\mapsto fc\), in
contrast, has \(c\) in the PB\(_3\) representative/coset data and produces
\(D(fc)\) by applying the same five cofaces to one degree-2 word. There is no
simplicial identity identifying this one-word correction with every
\(d_0(q)\) from \(P_5\).

Even for a different \(f\) for which \(D(f)\) happened to lie in the special
subgroup, \(\omega(f)=0\) would only say
\[
 D(f)\in \Theta_3(F_3)\cap d_0(\operatorname{QBrun}_5).
\]
It supplies a five-strand Moore filler. It does not supply an allowed change
of the single PB_3 representative. The missing assertion is surjectivity
(with the required constraints) of the nonabelian correction map
\[
 h\longmapsto D(fh)D(f)^{-1}
\]
from the subgroup of representative changes that preserve the two hexagons,
marking, charming condition, and onto condition, onto the required boundary
subgroup (or onto its finite image). No section or surjectivity statement of
this kind follows from Theorem 6.8; composition and power laws for \(D(f)\)
also cannot be replaced by addition in \(C_2\).

At a finite B4 refinement \(\pi:P_4\to K\), the missing statement is
equivalently the finite-image assertion
\[
\{\pi(D(fh)D(f)^{-1}):h\text{ allowed}\}
\supseteq
\pi\bigl(\Theta_3(F_3)\cap d_0(\operatorname{QBrun}_5)\bigr),
\]
or a suitable coset version with the desired target element. The existence of
a \(q\in P_5\) with \(d_0(q)=D(f)\) gives no \(h\in P_3\), no section of
\(d_0\), and no preservation of the finite hexagon/onto constraints. This is
the precise gap between a Moore null-homotopy and a typed representative
correction.

The discrete-to-finite/profinite step is independently open in the cited source:
Cohen–Wu p. 190, Question 8(7), explicitly asks what changes when the braid
groups are replaced by profinite or pro-\(\ell\) completions. Thus no completion
theorem, finite typed filler, or absorption of a Moore boundary may be assumed
here.

## Gate E and the 325/square shortcuts

The abstract square argument is only conditional. If the recorded structure
\[
X\cong((C_9\times C_9)\rtimes C_6)\times C_2
\]
with the stated action is independently established, then
\(X^2=((C_9\times C_9)\rtimes C_3)\times1\) has order \(81\cdot3=243\).
Together with \(|A|=324\), this indeed implies \(X^2\not\subseteq A\) by
divisibility. But the needed premise \(X^2\le I_K\) is an actual typed square
lift for every relevant roof; neither that premise nor the 325 distinct typed
lifts follows from the failed Gate-B route. No 325 count is claimed.
Likewise, the separate prime-index implication would be valid if one had the
actual premises \(A\subseteq I_K\), \(|A|=324\), \([X:A]=3\), and
\(|I_K|\ge325\): containment forces \(|I_K|\) to be either 324 or 972, so the
last inequality gives \(I_K=X\). None of those typed-lift premises is supplied
by this route.

| Gate | Verdict | Reason |
|---|---|---|
| A | PASS | Exact four deletion cancellations use only \(f(1,w)=f(w,1)=1\). |
| B | REFUTED | Explicit \(f_0\) has a nonzero degree-three separator \(\lambda\), so \(D(f_0)\notin\Theta_3(F_3)\). |
| C | N/A | Theorem 6.8 applies only after Gate B. |
| D | NOT ESTABLISHED | A Moore boundary is not a PB_3-representative correction; finite/profinite passage is open in the source. |
| E | REFUTED | The first false gate is B. |

**Verdict token:** REFUTED_BRUNNIAN_C2_ROUTE

**Strongest theorem proved:**
\[
D([F_2,F_2])\subseteq\operatorname{Brun}_4,
\quad\text{but}\quad
D(x_{12}^{-1}x_{23}^{-1}x_{12}x_{23})\notin\Theta_3(F_3).
\]

**First blocker:** the special \(\Theta_3\)-membership assertion (Gate B), before
any Moore C2 or typed-lift conclusion.

**Numerical/computer claim:** no GAP, Git, GHA, or local group computation was
launched. The separator is a finite rational degree-three row-space certificate
(the 126/134/135 ranks and the complete 35-term functional above); it is
hand-checkable but not Lean-verified.
