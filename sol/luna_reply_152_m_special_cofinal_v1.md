# Special-cofinality audit for the D972 roof

Date: 2026-08-17  
Scope: paper-level group theory and the existing typed-window contracts only.
No local GAP, implementation, or GHA computation was used.

## Executive verdict

Assume

\[
 Q_0:=B_3/M\simeq G_9\times \operatorname{PSL}_2(8),
 \qquad M=K^{(9)}\cap N_{S_4}.
\]

The special shape of \(Q_0\), and the apparent direct-product calculation at
the one window \(C_M/N_3\), do **not** by themselves supply a cofinal family
on which every one of the 972 roof targets lifts. They settle, at most, a
finite roof factorization. The missing statement is a uniform, typed
lift/absorption theorem for all finite refinements below \(M\), including
mixed and non-split refinements.

The exact safe status is therefore:

~~~text
SPECIAL_ROOF_PRODUCT       = useful one-window structure (conditional on the
                              corrected typed C_M/N_3 receipt)
COFINAL_ISOLATED_FAMILY    = available abstractly, not as a liftable family
ALL_TARGET_FIBERS          = UNKNOWN
B4-B                        = NOT PROVED
~~~

This is not a proof that a non-lift exists for the actual D972 roof. It is a
proof that the proposed special-product argument cannot establish B without a
new theorem.

## 1. What the product structure really gives

Assume the marked quotient and all five A.18 coface maps have first been typed
correctly. The finite quotient \(Q_0\) can then be analyzed by its two
coordinates. In the intended construction the \(G_9\) coordinate is the
solvable/dihedral part and \(\operatorname{PSL}_2(8)\) is perfect simple.
Thus the usual Goursat analysis explains why the *roof quotient* has no
unwanted common quotient between these two displayed factors. This is the
kind of calculation behind the direct-product-looking \(C_M/N_3\) receipt
and the order-18 central coordinate.

That conclusion is local to \(Q_0\). It does not say that every finite
quotient \(E=B_3/K\), \(K\le M\), is a product. Such a quotient has an exact
sequence

\[
 1\longrightarrow V=M/K\longrightarrow E\longrightarrow Q_0
 \longrightarrow 1,
\]

or, after a further typed refinement, a sequence with a subquotient of \(V\).
Goursat controls subdirect subgroups of a *given product*; it does not split
this extension, choose a marked section, or lift a GT automorphism through it.
A product at the roof therefore does not exclude a nontrivial extension or an
entangled fibre below the roof.

The same warning applies to the \(C_M/N_3\) calculation. Even granting the
corrected 20-map replay and the direct-product conclusion there, it proves
one finite induced PB3 window. It is not a statement that every lower typed
quotient is a product of a \(G_9\)-refinement and a
\(\operatorname{PSL}_2(8)\)-refinement.

## 2. Characteristic cores give cofinality, not liftability

There is a genuine abstract cofinal construction. For a finite-index normal
\(K\le M\), put \(Q=B_3/K\) and

\[
 U_K=\bigcap_{\varphi:B_3\to Q}\ker(\varphi).
\]

Because \(B_3\) is finitely generated, there are only finitely many such
maps. Hence \(U_K\) is finite-index, fully invariant, and
\(U_K\le K\le M\). Applying the isolatedization operation
\(N\mapsto N^\diamond\) gives an isolated object below \(K\). Enumerating all
finite marked quotients and taking cumulative intersections therefore
produces a nested isolated cofinal family below \(M\). This is the ordinary
isolated-cofinality mechanism of the GT-shadow papers, not a special theorem
about \(Q_0\).

However, taking a core replaces \(K\) by a smaller kernel and generally adds
new finite kernel layers. It does not make

\[
 1\to V\to B_3/U_K\to Q_0\to1
\]

split, nor does it make the five coface defects vanish. The standard
cofinality statement says where a genuine element must be tested; it says
nothing about whether a specified roof target belongs to the image of each
reduction map.

The elementary model \(C_4\twoheadrightarrow C_2\), with kernel \(C_2\), is
enough to show the logical gap: the quotient is finite and isolated, but the
kernel has no complement. This is not asserted as a D972 quotient; it shows
that “finite quotient + characteristic core + product-looking roof” is not a
splitting theorem.

## 3. What coprime and projective arguments can and cannot do

There are restricted positive cells, but none covers the required family.

* If an elementary abelian chief kernel \(V\) has order coprime to
  \(|Q_0|\), Schur--Zassenhaus gives an abstract complement, and the ordinary
  \(H^2(Q_0,V)\) extension class vanishes. This is useful for a coprime
  abstract extension only. It does not supply a marked GT lift, the two
  hexagons, the pentagon, the onto/charming conditions, or stability after a
  further core.
* For the \(C_2/C_3\) relation pieces, averaging kills the corresponding
  cohomology when the characteristic is prime to \(6\). This removes only
  those cyclic relation obstructions. Kernels at the bad primes, mixed
  modules, non-semisimple modules, nonabelian chief factors, and the coupled
  five-coface obstruction remain.
* Projectivity of a free profinite group solves finite embedding problems for
  homomorphisms. It permits lifts of chosen generator maps, but it does not
  lift an automorphism of a finite PaB/GT quotient while preserving all
  marked cofaces and GT equations. \(PB_3\simeq F_2\times\mathbb Z\) also
  has the central factor, and in any case the GT lift problem is a typed
  relation problem, not only a free-group homomorphism problem. The
  Frattini/projective literature explicitly distinguishes generator lifting
  from the extension property needed for arbitrary prescribed finite
  extensions.

Consequently, neither Schur--Zassenhaus nor profinite projectivity can be
promoted to the required “all refinements, all 972 targets” assertion.

## 4. The exact compactness bridge for actual profinite witnesses

For an isolated typed refinement \(K\le M\) and a roof target \(x\in GT(M)\),
write

\[
 F_K(x)=\{y\in GT(K):R_{K,M}(y)=x\}.
\]

The following is the correct positive theorem.

> **Finite-fibre compactness lemma.** Let \(\mathcal C\) be a nested
> cofinal family of isolated typed refinements below \(M\). If, for every
> \(K\in\mathcal C\), \(F_K(x)\ne\varnothing\), and the reductions are the
> typed Main-Line reductions, then \(x\) has a compatible profinite
> generalized-GT witness.

Proof. Each \(F_K(x)\) is finite. For a finite list
\(K_1,\ldots,K_r\in\mathcal C\), choose a deeper
\(L\in\mathcal C\) with \(L\le\bigcap_iK_i\), and choose
\(y_L\in F_L(x)\). Its reductions give a compatible tuple in the finite
product of the \(F_{K_i}(x)\). Thus the cylinder conditions have the finite
intersection property. Compactness of the product of the finite sets gives
an element of the inverse limit. Cofinality and the Main-Line theorem
extend it to all isolated windows. \(\square\)

This lemma is important here: separate transition-map surjectivity is not
the missing logical premise if nonempty fibres are known at every member of a
nested cofinal family. What is missing is exactly the nonemptiness of those
fibres, uniformly for all 972 \(x\).

For the index-three dichotomy, if this fibre condition is proved for every
\(x\in GT(M)\), then all 972 targets are genuine and the 324-element
arithmetic subgroup leaves 648 genuine non-arithmetic targets. That is a
conditional B theorem, not a consequence of the roof product.

## 5. Why coordinate witnesses do not automatically combine

Suppose a roof target is written \(x=(x_9,x_8)\) in the two displayed
coordinates, and suppose one has genuine profinite witnesses for \(x_9\) and
\(x_8\) separately. This does not produce a witness for \(x\): a single GT
element must supply both coordinates simultaneously. The two coordinate
witnesses may have different \(m\)-coordinates, different \(F_2\)-words, or
incompatible images in a mixed refinement.

At a direct product quotient, coordinatewise multiplication is legitimate. At
a lower fibre product \(E\le E_9\times E_8\), it is legitimate only when the
two selected lifts agree on the common quotient and on every marked coface.
The required synchronization is stronger than Goursat's description of
\(E\). In particular, an entangled quotient can impose a compatibility
condition invisible in the two separate coordinate roofs.

Thus “both coordinates are genuine” is not a substitute for

\[
 F_K(x_9,x_8)\ne\varnothing
 \quad\text{for every mixed typed }K\le M.
\]

The special-product route would become valid only after proving a
**synchronised product theorem**: every lower typed refinement is dominated
by a refinement whose two coordinate lifts have a common marked lift, and
these choices are stable under finite intersections. No such theorem is in
the cited GT-shadow papers or the current repository.

## 6. Sharp missing theorem

The minimal theorem that would close the B route can be stated without
assuming that all extensions split.

> **M-SPECIAL-ABSORPTION (required).** For every isolated typed
> \(B_4\)-normal refinement \(K\le C_M\) and every roof target
> \(x\in GT(M)\), the typed lift fibre is nonempty. The assertion is stable
> under finite intersections and isolatedization; equivalently, every finite
> list of such refinements has a common isolated refinement \(L\) with
> \(F_L(x)\ne\varnothing\). The lift must preserve the five A.18 cofaces,
> the two hexagons, pentagon, marking, onto/charming conditions, and the
> stated reduction map.

A structural version may be proved one chief layer at a time. For each marked
extension

\[
1\to V\to E\to E_0\to1
\]

arising below \(M\), one must show that the joint five-coface defect of every
roof target is a coboundary, and that the correcting lift remains typed,
onto, charming, and stable after the next core/intersection. For nonabelian
\(V\), this is pointed nonabelian extension/outer-action theory, not ordinary
linear \(H^2\). This is the sharp missing theorem; ordinary cofinality,
Goursat, Schur--Zassenhaus, and projectivity are only partial inputs.

## 7. Concrete next finite computation (GHA only)

The most informative next computation is not another roof all-pass count. It
is a typed mixed-chief fibre test:

1. Choose the smallest registered isolated refinement below \(C_M\) that is
   not in the named \(K^{(n)}\cap N_{S_4}\) product family. Export the exact
   quotient map to \(Q_0\), its kernel \(V\), the extension/section data, and
   all five coface maps.
2. Enumerate the fibre \(F_K(x)\) for all 972 canonical roof targets, with
   independent replay of marking, both hexagons, pentagon, onto/charming, and
   reduction. A coordinatewise all-pass receipt is insufficient; the common
   mixed word must be recorded.
3. Repeat at the intersection with the next mixed refinement and record the
   target-by-target transition fibres. One typed empty fibre, if obtained, is
   an A witness under the accepted index-three dichotomy. Passing one chief
   cell is only a positive cell result, not B; B requires the
   M-SPECIAL-ABSORPTION theorem or a cofinal repetition covering every chief
   type.

This computation is useful precisely because it tests the first obstruction
not visible in the \(G_9\times\operatorname{PSL}_2(8)\) roof. It must run on
GHA and remain fail-closed on missing typed input.

## Final ruling

The D972 roof's direct-product structure is real mathematical guidance, but
it is not a cofinal lift theorem. Characteristic cores supply a cofinal
testing family, while the unproved part is nonempty, compatible, typed lift
fibres through all mixed refinements. If those fibres are established for all
972 targets, compactness gives the genuine witnesses and hence B; until then
the special-cofinality route remains **UNKNOWN**, with no claim of B4-B.
