# Task 580 — independent audit of v457 seven-functional legality

## Verdict

`PASS_AFTER_REPAIR`

The two mathematical conclusions survive:

- the zero-normalized raw legal space is cut out in \(Z_2\) by exactly
  \(7-e_2\in\{5,6,7\}\) independent rows; and
- without determining \(E_2\), the combined grade-\(2,\ldots,6\) deficit is
  exactly \(5-e_2\in\{3,4,5\}\).

The short exact sequences, rank telescope, cap comparison, and arithmetic are
sound. V457 nevertheless needs three local precision repairs: replace its
literal equality between differently typed raw and occurrence spaces by the
canonical injective occurrence image, define the v444 transition indices used
in the telescope, and require construction/certification of the induced
\(\bar\nu_2\) rows rather than treating knowledge of \(E_2\) alone as enough.
These repairs do not change either displayed range.

I audited the exact 7,682-byte v457 object with SHA-256
`dbf122928e2e766893d49ef24d22465249a502754641e34ad66af936d92b808b`,
and read the prescribed v399, v444, repaired v456, Task578 audit, Task540
F3/F4/F6, Task575 F9, Fable-v2 errata R2/R3, and v160 augmented-echelon
warning. Sealed grade-zero/one source ranks are used only as the two premises
which v457 expressly invokes; their numerical agreement is not used to prove
v456.

## F1. The raw five-row kernel and its dimension — PASS

The five-term map

\[
 \tau_2:Z_2=H_1(\Omega_2;k)\longrightarrow H_1(\Gamma_2;k)
\]

is onto, and its kernel is the image of \(H_1(\Omega;k)\), equivalently the
Fox image \(J(\Omega)\). Fable errata R2 pins
\(\dim H_1(\Gamma_2;k)=5\) at the order-54,432 rung. Since the marked
two-generator Cayley graph is connected,
\(\dim Z_2=|Q_2|+1=54,433\). Therefore

\[
 K_2=J(\Omega)=\ker\tau_2,\qquad \dim K_2=54,433-5=54,428.
\]

This is an equality of raw source spaces, not merely equality of dimensions.
Task540 F3 supplies the compatible compact-generator description: normal
generation by the 44 literal relators makes their correlated actor span equal
to \(J(\Omega)\). R2 correctly says that explicit \(\tau_2\) rows are needed
for the chord/kernel route, not for the compact-orbit route.

## F2. Surjectivity of the normalized exponent map — PASS

The relevant rows are genuine words of the exact source \(\Omega\), not rows
invented only after quotienting. Task540 F3 places every pinned compact
relator \(r_i\) in \(\Omega\), and Fable errata R3 records

\[
 \nu(r_1)=(1,0),\qquad \nu(r_2)=(2,2).
\]

Their determinant is \(2\ne0\) in \(\mathbf F_3\), so they span \(k^2\).
Thus \(\nu:\Omega\to k^2\) is onto. Independently, v399's pinned lattice
identity \(\epsilon(\Omega)=18\mathbf Z^2\) gives the same conclusion after
division by 18 and reduction modulo 3.

This proves only \(\operatorname{rank}\nu=2\). It says nothing by itself
about the image of \(\ker J\), and v457 correctly leaves

\[
 E_2=\nu(\ker J),\qquad e_2=\dim E_2\in\{0,1,2\}
\]

unknown. In particular, no \(e_2=2\) inference forbidden by v160 occurs.

## F3. Both short exact sequences and the multiplicative step — PASS

Projection on the first coordinate restricts to a surjection

\[
 p:\operatorname{im}(J,\nu)\twoheadrightarrow J(\Omega)=K_2.
\]

Its kernel is literally

\[
 \{(0,\nu(c)):c\in\ker J\}=\{0\}\times E_2.
\]

The inclusion \(e\mapsto(0,e)\) is canonical, so v457 (1.8) is the
type-correct short exact sequence

\[
 0\longrightarrow E_2\longrightarrow\widehat K_2
 \mathop{\longrightarrow}^{p}K_2\longrightarrow0.
\]

Consequently
\(\dim\widehat K_2=54,428+e_2\).

The induced map

\[
 \bar\nu_2(J(c))=\nu(c)+E_2
\]

is well-defined: if \(J(c)=J(c')\), then \(c'^{-1}c\in\ker J\), and the two
normalized values differ by an element of \(E_2\). It is onto because
\(\nu\) is onto. Its kernel is exactly \(S_2=J(\ker\nu)\). The only delicate
direction is handled correctly in v457, including the group-to-vector
translation. If \(\nu(c)\in E_2\), choose \(d\in\ker J\) with
\(\nu(d)=\nu(c)\). Since \(c,d\in\Omega\) have trivial \(Q_2\)-endpoint,
Fox multiplication and inversion give

\[
 J(cd^{-1})=J(c)-J(d)=J(c),\qquad
 \nu(cd^{-1})=\nu(c)-\nu(d)=0.
\]

Thus \(J(c)\in J(\ker\nu)\). The converse is immediate, and hence there is a
second exact sequence

\[
 0\longrightarrow S_2\longrightarrow K_2
 \mathop{\longrightarrow}^{\bar\nu_2}k^2/E_2\longrightarrow0.
\]

It follows that

\[
 \dim S_2=54,428-(2-e_2)=54,426+e_2.
\]

Attempts to break either sequence therefore reduce to contradicting a kernel
or image definition; no such counterexample exists.

## F4. Five plus \(2-e_2\) rows cut out \(S_2\) in all of \(Z_2\) — PASS

Choose coordinates on the five-dimensional target of the surjective
\(\tau_2\), choose a basis of \((k^2/E_2)^*\), and extend the resulting
\(2-e_2\) functionals from \(K_2\) to \(Z_2\). Such extensions exist because
these are finite-dimensional vector spaces. For \(z\in Z_2\), simultaneous
vanishing says

\[
 \tau_2(z)=0,\quad\text{and then}\quad \bar\nu_2(z)=0.
\]

The first condition puts \(z\) in the actual subspace \(K_2\), where the
extensions restrict to the prescribed quotient-normalized functionals; the
second then puts it in \(S_2\). Conversely every element of \(S_2\) kills all
rows. Hence the common kernel is \(S_2\) as a subspace of \(Z_2\), not just a
space abstractly isomorphic to it.

These \(5+(2-e_2)=7-e_2\) rows are independent. Restricting any relation
among them to \(K_2\) first kills the coefficients of the quotient-normalized
rows; surjectivity of \(\tau_2\) then kills the remaining five coefficients.
Therefore the count \(5,6,\) or \(7\) is exact.

## F5. Full precision and v444 telescoping — PASS AFTER TYPE/INDEX REPAIR

V457 (2.1) literally equates objects in different ambient spaces.
\(\widehat U^{(6)}\) is the v444 correlated six-tag occurrence module, with
PB3 and normalized auxiliary coordinates, whereas \(\widehat K_2\) was defined
in (1.6) as a subspace of \(Z_2\oplus k^2\). The required statement is not
literal equality but the following canonical image equality.

Let

\[
 \Phi_6:Z_2\oplus k^2\longrightarrow\widehat{\mathcal O}_6
\]

be the full exact six-tag/PB3 occurrence map on the first factor and the
identity on the normalized pair. Task575's identity-occurrence/PB3 argument
and Task578 F6 make \(\Phi_6\) injective on the relevant raw cycles. V399's
conjugation law and Task540 F3 normal generation then give

\[
 \boxed{\widehat U^{(6)}=\Phi_6(\widehat K_2)\cong\widehat K_2.}
\]

Because \(I^7=0\), precision six is the exact \(Q_2\) group algebra, so there
is no omitted seventh piece. The needed dimension identity follows:

\[
 \dim\widehat U^{(6)}=54,428+e_2.
\]

The telescope itself is exact. To remove v457's undefined bracketed index,
set \(H^{[j]}:=H_{j-1}\) in v444 notation for the transition from precision
\(j-1\) to \(j\). V444 Theorem 4.1 says more than an inequality: reduction
gives, for each \(1\le j\le6\),

\[
 0\longrightarrow H^{[j]}\longrightarrow\widehat U^{(j)}
 \longrightarrow\widehat U^{(j-1)}\longrightarrow0,
\]

because the lifted old basis maps isomorphically to the old basis and the
defect block is exactly the kernel. Therefore

\[
 \dim\widehat U^{(6)}
 =\dim\widehat U^{(0)}+\sum_{j=1}^{6}\dim H^{[j]}.
\]

Using only the expressly sealed data

\[
 \dim\widehat U^{(0)}=2,014,\qquad
 \dim H^{[1]}=6,045,
\]

and hence \(\dim\widehat U^{(1)}=8,059\), one obtains

\[
 \sum_{j=2}^{6}\dim H^{[j]}
 =(54,428+e_2)-8,059=46,369+e_2.
\]

No later measured rank, and no assumption that a later closure attains its
ambient cap, enters this calculation.

## F6. V456 bounds and all deficit arithmetic — PASS

The repaired v456/Task578 theorem applies to each positive v444 block for the
right reason: a seed or actor-transition defect is the leading part of an
actual filtered raw Fox cycle, its auxiliary coordinates vanish, and the
full correlated occurrence map is injective. Hence every character block of
\(H^{[d]}\) embeds in the corresponding
\(\operatorname{gr}_d Z_2\). This establishes the inequalities before any
comparison with the sealed measured ranks.

The total caps for \(d=2,\ldots,6\) are

\[
 (C_2,C_3,C_4,C_5,C_6)
 =(12,095,14,113,12,099,6,050,2,017)
\]

and the arithmetic is

\[
 \sum_{d=2}^{6}C_d=46,374,\qquad
 \sum_{d=2}^{6}\dim H^{[d]}=46,369+e_2.
\]

Thus, with
\(\delta_d=C_d-\dim H^{[d]}\ge0\),

\[
 \boxed{\sum_{d=2}^{6}\delta_d=5-e_2\in\{3,4,5\}.}
\]

This keeps \(E_2\) genuinely unknown. In particular, total deficit three is
equivalent to \(e_2=2\); it is not a consequence of
\(\operatorname{rank}\nu=2\).

The grade-two lower bound uses only nonnegativity and the global budget:

\[
 \delta_2\le5-e_2\le5,\qquad
 \dim H^{[2]}=12,095-\delta_2\ge12,090.
\]

Indeed the still-valid stronger conditional bound is
\(\dim H^{[2]}\ge12,090+e_2\). The advertised uniform 12,090 bound therefore
does not conceal a distribution assumption. If desired, the “twenty later
blocks” wording can be made literal by defining the characterwise gaps
\(\delta_{d,\lambda}\ge0\); their double sum is the same \(5-e_2\).

## F7. The direct constrained route needs the induced rows, not only \(E_2\)

V457 Section 3, step 3 currently says to determine \(E_2\) and append the
\(2-e_2\) quotient-normalized rows. The subspace \(E_2\), even together with
its dimension, does not determine the induced map \(\bar\nu_2\) on \(K_2\).
For example, with \(J=\operatorname{id}\) on \(k^3\), both maps

\[
 (a,b,c)\mapsto(a,b),\qquad (a,b,c)\mapsto(a,c)
\]

are onto and have the same \(E=\nu(\ker J)=0\), but their zero-normalized
kernels in \(K=k^3\) are different. Thus an implementation cannot synthesize
the legality rows from \(E_2\) alone.

The exact repair is to require:

1. an explicit basis of \(E_2\), with word/coefficient-bearing witnesses
   \(d_i\in\ker J\) and directly replayed values \(\nu(d_i)\), as required by
   v160; and
2. authenticated values of \(\bar\nu_2\) on a basis of \(K_2\), obtained from
   exact \(\Omega\)-preimages or an equivalent proved linear construction,
   before extending its dual rows to \(Z_2\).

Once the five \(\tau_2\) rows, these induced rows, the physical chain map, and
the separately typed boundary space are certified, a constrained Cayley-cycle
dual that annihilates the whole resulting source image and not the target is
an exact **NONMEMBER** certificate. It needs no compact-seed decomposition of
a nonexistent solution. The phrase “without seed ancestry” must not,
however, waive the ancestry/proof needed to certify \(E_2\) and
\(\bar\nu_2\) themselves.

A positive chord coefficient vector has the opposite asymmetry: it proves
vector-space membership but is not yet a literal correction word or a
higher-precision lift. Task575 F9 and Fable errata R3 therefore still require
a compact-seed/actor coefficient conversion, or equality with an exhausted
word-bearing transition presentation, followed by literal replay. V457's
MEMBER qualification is correct.

## Exact minimal repairs

1. Replace v457 (2.1) by
   \(\widehat U^{(6)}=\Phi_6(\widehat K_2)\cong\widehat K_2\), explicitly naming
   the injective full occurrence map.
2. Define \(H^{[j]}=H_{j-1}\) relative to v444 and display the six reduction
   short exact sequences (or the equivalent rank recursion) before
   telescoping.
3. Replace Section 3 step 3 by construction and v160-style certification of
   \(E_2\) **and** the induced map \(\bar\nu_2\) on a \(K_2\) basis; qualify the
   no-ancestry NONMEMBER sentence as above.

After these local repairs, the 3–5 deficit budget and the 5–7 functional
theorem stand exactly as written. No physical residual is decided, and no
A0, COMMON, compatible lift, fake, Ihara, or Lean verification is promoted.

`verified=false`
