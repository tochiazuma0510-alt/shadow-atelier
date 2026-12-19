# Luna reply 152 — typed chief lifting literature gate

Date: 2026-08-17  
Scope: B4-B only. I searched `C:\Users\81905\Desktop\文献リスト` and the local
`papers/` corpus. No GAP or production computation was used. PDF statements
below were checked against rendered page images; extracted text was used only
to locate pages.

## Verdict

No existing theorem found here closes

    (first B4-stable chief step K<H) + (typed good/onto/charming/isolated pair at H)
        ==> (simultaneous A.13--A.15/A.18 correction at K).

The literature separates: (i) generation or quotient-representation lifting;
(ii) reduction of an already valid GT pair from a fine quotient to a coarse
one; and (iii) simultaneous lifting of all marked pentagon/hexagon/coface
equations. Only (i), and in special families (ii), is available. No source
proves (iii) for an arbitrary B4-stable chief factor.

Therefore no theorem found says that a non-Frattini chief step is absorbable,
or that it can be replaced inside the fixed B4 refinement by a Frattini chief
step. The ruling is

    NONFRATTINI_TYPED_ABSORPTION_NOT_A_THEOREM; B4-B UNKNOWN.

This refutes the proposed shortcut, not the global B4-B statement.

## Page-checked results in the local corpus

### D-L-L: onto and isolation, but no chief lifting

Dolgushev--Le--Lorenz, *What are GT-shadows?* (arXiv:2008.00066):

* Proposition 2.10, printed p.17 (page image), says that a finite quotient is
  a GT-shadow exactly when the PB3 and PB2 maps are onto; equivalently the
  truncated operad map is onto. The proof on printed p.18 uses the generators
  of PaB through arity 4. This is a generation criterion, not a lifting
  theorem for a prescribed pair.
* Proposition 2.11, printed p.18, records coface compatibility and kernels
  once a GT pair already exists. It does not construct a pair over a chief
  kernel.
* Proposition 3.9, printed pp.33--34, extends a finite PB3/PB2 representation
  to PB4 (extra generators are sent to 1), then takes a normal core/isolated
  refinement. This changes quotient data and does not preserve a chosen
  marked pair, a chief fiber, or A.13--A.15/A.18 residuals.
* Corollary 3.10, printed p.35, is an inverse-system statement; it gives no
  finite-stage surjectivity of typed fibers.

Thus this source gives “equations imply onto” and “a finite representation
has an isolated PB4 refinement”, but neither “onto implies equations” nor
“an H-level pair lifts through K”.

The child-drawings paper (arXiv:2106.06645), Appendix A, printed p.34
(page image), writes the actual two hexagon residuals as A.13 and A.17 and
derives the simplified A.14/A.15 expressions; the five PB3-to-PB4 cofaces
are referenced to A.18 of the 2008 paper (printed pp.48--49). These formulas
are a reduction of the already-given GT equations. They do not state that a
defect triple is closed in a common chief-module complex, nor that its
correction map is onto.

The gentle version, arXiv:2401.06870, is explicit about direction. Proposition
3.12, printed p.20 (page image), proves

    pair valid modulo N  ==>  same pair valid modulo H,     N <= H,

and defines R_(N,H):GT(N)->GT(H). The desired direction H->N, even for a
chief step, is not asserted. Theorem 5.2 identifies the gentle group with an
inverse limit only after compatible finite-stage elements are supplied;
compactness cannot manufacture a nonempty typed fiber.

### A special positive result: the dihedral poset

The only local theorem found that literally says “every shadow lifts” is
Theorem 4.4 of Ivan Bortnovskyi, Vasily A. Dolgushev, Borys Holikov, and
Vadym Pashkovskyi, in `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf`,
printed p.19 (page image). For the special dihedral kernels
K^(q) <= K^(n), it proves

    R_(K^(q),K^(n)): GT(K^(q)) -> GT(K^(n)) is surjective.

The proof is an explicit congruence calculation in the parametrization
(m,r^(2k),r^(-2k),r^varkappa(m)), using only divisibility of q and n. This is
not an arbitrary chief extension: it has no PB4 chief factor and no
five-coface correction. It is evidence that special towers can be
surjective, not a B4-B lemma.

### Lochak--Schneps and Harbater--Schneps: global coherence only

Lochak--Schneps, *The Grothendieck--Teichmüller group and automorphisms of
braid groups* (`文献リスト/Fls.pdf`), Lemma 8 and its surrounding argument,
printed pp.18--20 (page images), prove that a pair already in profinite GT
extends to an automorphism of the fixed profinite M(0,5), and conversely.
The proof checks the sphere, center, and braid relations. It has no finite
chief extension, prescribed kernel action, or surjectivity of a typed
correction map.

Harbater--Schneps, *Fundamental groups of moduli and the
Grothendieck--Teichmüller group*, Trans. AMS 352 (2000), printed
pp.3139--3140 (page images), gives a related profinite criterion (Prop. 7)
and identifies the image of a section with profinite GT (Theorem 4). The
remark after Prop. 7 says that the third commutation condition is equivalent
only under hypotheses (I) and (II), and that Nakamura showed (I)+(III) do not
imply (II). Thus two relation families do not force the missing typed family.
This directly blocks “kill A.14 and A.15, hence A.13/A.18 is automatic”.

### Fresse: PaB coherence is not chief-module exactness

Fresse, *Homotopy of Operads and Grothendieck--Teichmüller Groups*,
Theorem 6.2.4, printed pp.212--214 (PDF pp.259--261; page images), says that
PaB morphisms are generated by associativity and braiding, and that maps
satisfying pentagon and two hexagons extend uniquely. This is a presentation
and coherence theorem. It supplies no finite coefficient module, chief
extension, or assertion that a defect cocycle is a coboundary. Uniqueness
after equations hold is not existence of a correction before they hold.

The universal Ptolemy--Teichmüller groupoid paper
(`文献リスト/LochakSch.pdf`) has the same scope: preservation of a groupoid
presentation, not exactness of a finite typed relation complex.

## Extension theory and the missing hypotheses

Wells, *Automorphisms of Group Extensions*, Trans. AMS 155 (1971), is the
right benchmark for one abelian extension (the local audit has the citation,
but no primary PDF was available locally for a new page-image check). Given

    1 -> V -> E -> R -> 1,

prescribed automorphisms of V and R lift only when the extension class is
invariant in H^2(R,V); when a lift exists, choices form a Z^1/H^1 torsor.
For B4-B this would apply only after proving that all five A.18 transports
and A.13/A.14/A.15 defects are one Wells-compatible marked extension
problem. That identification and class invariance are not in the sources.

Equivariant Gaschütz and universal Frattini covers have the same limitation:
they provide a generating lift, or a weak solution after changing the source
to a projective/Frattini cover. They do not provide a lift from the fixed
source with the prescribed automorphism and all marked coface equations. The
local audit of Ershov--Fried, *Frattini Covers and Projective Groups Without
the Extension Property*, Math. Ann. 253 (1980), Lemma 1.2 and Theorem 2.1,
records precisely this generation-versus-extension distinction; that paper
was not available as a local page-image source in this turn.

Likewise, the general operator/relative embedding-problem and profinite
projectivity results do not supply the missing typed statement. Projectivity
(equivalently the relevant cd <= 1 vanishing in its usual profinite setting)
can solve a finite embedding problem after the source and kernel action have
been specified. It does not identify the three B4 residuals with one
embedding problem, and it does not preserve the marked A.18 cofaces. A
relative embedding theorem would therefore still need the common typed
fiber and equivariance hypotheses listed below.

The relation-module/Fox route is a conditional reduction, not an available
theorem. For an abelian chief factor V=H/K one would need actual A.18-induced
maps forming

    C1_mark(V) --d1--> C2_typed(V) --d2--> C3(V),   d2*d1=0,

where C2_typed contains the PB3 hexagon fibers (A.14/A.15) and PB4 pentagon
fiber (A.13), with the five cofaces in one common module. If the actual defect
b is in ker(d2) and

    H2_typed(V) = ker(d2)/im(d1) = 0,

then b=d1(u) gives a correction. No local primary source proves this complex,
closedness, or vanishing for B4 chief factors. For a nonabelian chief factor
S^t, ordinary module H^2 is not the right object; one needs a pointed
nonabelian obstruction and a nonempty intersection of transported relation
fibers.

Furusho, *Pentagon and hexagon equations*, Ann. Math. 171 (2010), Question
14, pp.555--556 (as recorded in the local audit), is an additional warning:
the full profinite pentagon-to-hexagon implication is not supplied by the
characteristic-zero/pro-unipotent theory.

## Explicit countermodels to the proposed inference

These are countermodels to “generation/projectivity implies prescribed typed
lifting”, not claimed B4 quotients.

### Non-Frattini chief step with a prescribed automorphism obstruction

Let V=F_2^2 and

    A = [[0,1],[1,1]],       B = [[0,1],[1,0]],

and put G=V semidirect_A C3. The C3-module V is irreducible, so V/1 is a
chief factor. It has a complement C3, hence is non-Frattini. Prescribe the
identity on C3 and B on V. A putative lift sends t in C3 to vt for some
v in V. Applying it to twt^(-1)=Aw forces AB=BA, but

    AB = [[1,0],[1,1]]  !=  BA = [[1,1],[0,1]].

No lift exists. Generation is unaffected: V and t generate the source and
their images generate the quotient. This is the elementary equivariant
obstruction invisible to Gaschütz generation.

### Joint residual obstruction despite separate solvability

Let E=C30 x C7, Q=C30, and V=1 x C7. The chief factor V is split and
non-Frattini. For a quotient generator q, use t_v=(q,v) and marked constants

    A2=(q^(-2),1),  A3=(q^(-3),0),  A5=(q^(-5),0).

The three word residuals are

    t_v^2 A2=(1,2v+1),  t_v^3 A3=(1,3v),  t_v^5 A5=(1,5v).

Each equation separately is solvable over F7, but the second forces v=0,
after which the first is nonzero. The joint correction map is
v -> (2v,3v,5v), whose target defect is outside its image. This is the exact
algebraic shape of several typed residuals sharing one correction; individual
norm surjectivity does not imply joint surjectivity.

## Exact theorem still required

To close B4-B one needs a new **A.18-equivariant chief-lifting theorem**:

* the five A.18 cofaces preserve one common chief coefficient/marked fiber;
* A.13, A.14, and A.15 form a closed typed cocycle;
* its class vanishes in the correction cokernel, including characteristics
  2, 3, and 5;
* the correction preserves representative-independence, onto, charming, and
  isolated conditions; and
* for S^t, the transported nonlinear relation intersection is nonempty.

Alternatively one may restrict to a special tower such as Theorem 4.4, but
that restriction must be proved for the actual B4 chief refinement and cannot
be inferred from “non-Frattini”.

Final ruling: no ready-made theorem closes B4-B; Frattini compression and
non-Frattini typed absorption remain unproved.
