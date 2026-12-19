# Task 578 audit — liftable Cayley--Fox transgression cap v456

## Verdict

The sharpened numerical cap is correct, but v456 needs a local proof and
indexing repair at its load-bearing step. The spectral sequence must be that
of the unaugmented two-term complex in homological degrees \(1,0\), with the
augmentation only identifying its total cokernel. Moreover, propagation of
the first transgression is by **left** multiplication of a Fox chain by a
kernel-ideal element. Right multiplication would not be a valid module
argument. With these replacements, the required surjectivity follows from
already pinned facts; the measured grade-zero and grade-one ranks are not used.

## F1. Filtered complex, augmentation, and indices — LOCAL REPAIR

Put \(R=k[Q_2]\), and let

\[
 F^dR=R I^d\qquad(0\le d\le7),
\]

where \(I\) is the augmentation ideal of \(k[V]\). Normality of \(V\) makes
this a two-sided multiplicative filtration, and \(I^7=0\). The complex to
filter is

\[
 D_\bullet:\quad 0\longrightarrow R^2
 \mathop{\longrightarrow}^{\partial}R\longrightarrow0,
 \qquad
 \partial(a,b)=a(X-1)+b(Y-1),
\]

in homological degrees \(1,0\). Since \(X,Y\) generate \(Q_2\),
\(\operatorname{coker}\partial\cong k\) by augmentation. The displayed arrow
\(R\to k\) may record this quotient, but \(k\) must not simultaneously be
treated as a degree-\(-1\) chain term when asserting v456 (1.4). If it were a
chain term, the degree-zero trivial \(E^1_{0,0}\) class would already be
killed by augmentation.

With the two-term convention, \(E^0\) is the associated Cayley--Fox complex,
\(E^1\) is its homology, and

\[
 d_r:E^r_{1,d,\lambda}\longrightarrow
 E^r_{0,d+r,\lambda}.
\]

Task575 then gives

\[
 \dim E^1_{1,d,\lambda}=504h_d+m_{d,\lambda},\qquad
 \dim E^1_{0,d,\lambda}=m_{d,\lambda}.
\]

The total \(H_0(D_\bullet)=k\) has its induced filtration concentrated in
degree zero and in the trivial source character. This is the precise meaning
of the surviving augmentation class used later in v456.

Exact replacement for v456 (1.2) and the following page convention:

> Filter the unaugmented two-term complex
> \(0\to k[Q_2]^2\mathop{\to}^{\partial}k[Q_2]\to0\).
> Its total cokernel is identified with \(k\) by augmentation; the displayed
> augmentation is not an additional chain differential. Use the convention
> in which \(E^1\) is the homology of the associated boundary and
> \(d_r:(1,d)\to(0,d+r)\).

## F2. Actual endpoint holonomies span \(V\) — PASS

Let \(\psi:F(x,y)\to Q_2\) be evaluation at the pinned marked lifts, and let
\(\pi:Q_2\to Q_1\). For any surjective \(\psi\),

\[
 \psi\bigl(\ker(\pi\psi)\bigr)=\ker\pi=V.
\]

Indeed, inclusion from left to right is immediate, and a preimage under
\(\psi\) of any \(v\in V\) is automatically \(Q_1\)-closed.

Surjectivity here is a pinned fact about the actual marking, not an inference
from the measured grade-one ranks. In the live coordinates,

\[
 X=(a,1,0;(1,0,0)),\qquad
 Y=(c,0,1;(1,1,1)).
\]

The \(P\)-projections \(a,c\) generate the enumerated order-504 group, while
the audited G9 marking generates the solvable affine factor and hence its
\(C_3^3\rtimes C_2^2\) quotient. The diagonal marked subgroup is the whole
direct product: a proper subdirect product would give a common nontrivial
quotient of the nonabelian simple \(P\) and the solvable affine factor, which
does not exist. Equivalently, \(Q_2\) is already the pinned marked quotient of
the two-generator \(Q_0\).

Finally,

\[
 V\longrightarrow I/I^2,\qquad
 v\longmapsto n(v)-1\bmod I^2
\]

is the usual linear isomorphism for \(V=C_3^3\). Thus the initial endpoint
holonomies of \(Q_1\)-closed marked words span all of \(M_1=I/I^2\).

## F3. The first image is the positive monomial ideal — PASS AFTER REPAIR

Choose \(Q_1\)-closed words \(w_i\) whose \(Q_2\)-endpoints are
\(n(e_i)\), for a basis \(e_1,e_2,e_3\) of \(V\), and put
\(c_i=J_{Q_2}(w_i)\). Fox's endpoint identity gives

\[
 \partial c_i=n(e_i)-1\in F^1R.
\]

Consequently the degree-zero leading class \([c_i]_0\) is an
\(E^1_{1,0}\) cycle and

\[
 d_1[c_i]_0=u_i\in E^1_{0,1}.
\]

The last equality takes place in the associated \(H_0\), not merely in the
raw degree-one chain group. The natural kernel-polynomial classes identify
that \(H_0\) with \(M\): quotient-vertex transport trivializes the associated
Cayley local system, and the Task575 cokernel dimensions are \(h_d\) after
summing characters. Hence \(V\to E^1_{0,1}=M_1\) above is an isomorphism.
This also justifies calling \([c_i]_0\) a degree-zero class: if the reduction
of \(c_i\) modulo \(F^1C_1\) were zero, the degree-one endpoint term would be
an associated-boundary image and its class \(u_i\) in \(E^1_{0,1}\) would
vanish.

Now let \(u^\alpha\) be any nonzero monomial of degree \(d+1\), with
\(d<6\). Choose \(i\) with \(\alpha_i>0\), put
\(\beta=\alpha-e_i\), and lift \(u^\beta\) to
\(\widetilde u^\beta\in F^dR\). The relevant module structure is on the
left. Since the right-Fox boundary is left \(R\)-linear,

\[
 \partial(\widetilde u^\beta c_i)
 =\widetilde u^\beta\,\partial c_i,
\]

whose first nonzero term is

\[
 u^\beta u_i=u^\alpha.
\]

No exponent exceeds two: if \(\alpha_i\) is one or two, then
\(\beta_i\) is zero or one. This also covers the top monomial
\(u_1^2u_2^2u_3^2\). Thus the \(d_1\)-image contains the left ideal generated
by \(M_1\), which in
\(k[u_1,u_2,u_3]/(u_1^3,u_2^3,u_3^3)\) is every positive-degree component.

The sentence in v456 lines 81--84 should therefore be replaced by:

> The boundary is left \(k[Q_2]\)-linear. For a degree-one holonomy cycle
> \(c_i\) and a lift \(\widetilde u^\beta\in F^d k[V]\),
> \(d_1[\widetilde u^\beta c_i]
> =u^\beta d_1[c_i]=u^\beta u_i\).
> Factoring any positive truncated monomial in this way proves that the
> \(d_1\)-image is the positive-degree ideal \((u_1,u_2,u_3)\).
> This is left multiplication; no right-multiplication or individual
> monomial projector in the legal 44-seed actor algebra is asserted.

This repair uses only the pinned marked surjection, the two-sided
augmentation filtration, and left linearity of \(\partial\). It introduces no
measured-rank hypothesis.

## F4. Characterwise surjectivity — PASS

The filtered complex and \(d_1\) are equivariant for the actual complement
\(A=C_2^2\). Since \(4\) is invertible in \(k=\mathbf F_3\), the four
idempotents \(e_\lambda\) split both source and target. Given a target vector
of character \(\lambda\), project any global preimage with \(e_\lambda\);
equivariance preserves its image. Therefore the global ideal calculation
implies

\[
 d_1:E^1_{1,d,\lambda}\twoheadrightarrow
 E^1_{0,d+1,\lambda}
\qquad(0\le d<6),
\]

with rank \(m_{d+1,\lambda}\).

The semilinear sign action causes no loss. It is precisely the \(A\)-action on
the monomials and only determines which idempotent receives a product.
The live source labels are the left characters audited in Task575, and every
character has order two. Higher differentials and extension data cannot make
an already defined first-page image smaller.

## F5. Later pages and convergence — PASS

There is no incoming differential to homological degree one because the
complex has no degree-two chain group. After the characterwise \(d_1\)
surjections, \(E^2_{0,p,\lambda}=0\) for every \(p>0\). For \(r\ge2\), every
possible outgoing differential from \((1,d)\) has target
\((0,d+r)\) of positive filtration and hence zero on the \(E^r\) page. Thus

\[
 E^\infty_{1,d,\lambda}=\ker
 \bigl(d_1:E^1_{1,d,\lambda}\to E^1_{0,d+1,\lambda}\bigr).
\]

The filtration is exhaustive, separated, and finite:
\(F^0R=R\) and \(F^7R=0\). The spectral sequence therefore converges strongly
to the induced filtration on \(H_1(D_\bullet)=\ker\partial\). There is no
limiting or completion issue, and extension data cannot change the graded
dimensions. Consequently

\[
 \dim\operatorname{gr}_d Z_{2,\lambda}
 =504h_d+m_{d,\lambda}-m_{d+1,\lambda},
\]

with \(m_{7,\lambda}=0\).

## F6. Actual v444 defects are liftable cycles — PASS

V444 does more than construct a leading associated cycle. Each old basis row
is reevaluated from literal ancestry at the higher precision. Seed defects
and actor-transition defects are differences of exact raw Fox cycles; exact
left actor translation preserves the right boundary. Hence each defect has a
representative in \(Z_2=\ker\partial\), not merely a vector in
\(\ker(\operatorname{gr}\partial)\).

The stored lower cancellation, together with the invertible identity-tag PB3
map, puts the raw representative in \(F^dZ_2\). Its leading class therefore
lies in

\[
 (F^dZ_2)/(F^{d+1}Z_2)=\operatorname{gr}_dZ_2.
\]

Lower-reduction coefficients are ordinary \(k\)-linear combinations of exact
cycles and cannot create a next-boundary obstruction. The crossed occurrence
operations are applied after this raw source statement, and the fully
correlated six-tag map is injective by the repaired v454/Task575 result.

## F7. Tables, totals, offers, and bytes — PASS

Using the audited multiplicities gives:

| \(d\) | trivial | each nontrivial | total |
|---:|---:|---:|---:|
| 0 | 505 | 503 | 2,014 |
| 1 | 1,509 | 1,512 | 6,045 |
| 2 | 3,026 | 3,023 | 12,095 |
| 3 | 3,526 | 3,529 | 14,113 |
| 4 | 3,027 | 3,024 | 12,099 |
| 5 | 1,511 | 1,513 | 6,050 |
| 6 | 505 | 504 | 2,017 |

Their sum is

\[
 2014+6045+12095+14113+12099+6050+2017=54433,
\]

also equal to
\(2|Q_2|-(|Q_2|-1)=|Q_2|+1\) for the connected two-generator Cayley graph.
This is a consistency check on the spectral accounting, not a substitute for
the \(d_1\) proof.

The sealed ranks \([505,503,503,503]\) at grade zero and
\([1509,1512,1512,1512]\) at grade one equal the first two cap rows. They are
likewise consistency checks only.

For grade two, the exact unsaturated v452 queue discipline gives

\[
 32280+4(3026)=44384,\qquad
 32280+4(3023)=44372.
\]

At four trits per byte, the maximum synchronized primary-plus-companion live
matrix is

\[
 3026\left(\frac{36288}{4}+\frac{48384}{4}\right)
 =3026(21168)=64,054,368\ \text{bytes}.
\]

Task575's qualifications remain in force: saturation completes row discovery,
not missing next-grade transition records, and these products do not bound
streamed transcript bytes or any physical lower-first rank.

## F8. Claim boundary — PASS

The monomial multipliers above belong to the ambient filtered
\(k[Q_2]\)-complex. They are not asserted to belong to the actor algebra of
the 44 compact seeds and do not authorize independent monomial projection in
the legal closure. The theorem bounds liftable raw Fox cycles; it does not
show that the compact-seed relation module attains the cap in later grades.
It also says nothing about the physical fibre, transition-presentation
completeness, or actual residual membership. The looser v454 bounds used by
v455/Task577 remain independently safe.

No grade-two membership, A0, COMMON, compatible cofinal lift, fake, or Ihara
claim is promoted. verified=false.

LIFTABLE_CAYLEY_FOX_TRANSGRESSION_CAP_V456_AUDIT_PASS_AFTER_REPAIR
