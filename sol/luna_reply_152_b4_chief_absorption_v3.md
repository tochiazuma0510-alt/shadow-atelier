# B4-B chief absorption pivot (v3)

Date: 2026-08-17  
Scope: the requested contrapositive at a first bad B4-stable chief step. No
local GAP, GHA dispatch, or workflow execution was used.

## Verdict

The proposed universal absorption theorem does not follow from ordinary
\(H^2\)-vanishing, Frattini generation, or separate order-2/order-3/order-5
averaging. The exact obstruction is a *typed joint differential*.

At a first bad step write

\[
 1\longrightarrow V=H/K\longrightarrow E_K\longrightarrow E_H
 \longrightarrow1,
\]

where \(V\) is minimal under the B4 action. If the chosen section/lift
corrections are \(c\in C\) and \(t\in T\), set \(u=(c,t)\in C\oplus T\).
The two hexagon residuals and the raw A.18 pentagon residual define

\[
 \omega=(\omega_{14},\omega_{15},\omega_{5})
 \in V_{3,14}\oplus V_{3,15}\oplus V_4.                 \tag{1}
\]

The third target is \(V_4\), not automatically the same module as either
PB3 target. After the five A.18 transports have been proved to descend, the
Fox/Jacobian at the quotient pair is

\[
 d_{E_H,V}:C\oplus T\longrightarrow
 V_{3,14}\oplus V_{3,15}\oplus V_4.                     \tag{2}
\]

The chief step is absorbable exactly when

\[
 -\omega\in\operatorname{im}d_{E_H,V};\qquad
 [\omega]\in\operatorname{coker}d_{E_H,V}.               \tag{3}
\]

This is only the relation gate. The corrected lift must additionally remain
marked, onto, charming/heart, representative-independent, and compatible
with the isolated cofinal system. Writing all three targets as one \(V^3\)
is permitted only after these transport maps are part of the receipt.

## Abelian irreducible chief factors

Let \(V\) be an irreducible \(\mathbf F_pE_H\)-module and let
\(e\in H^2(E_H,V)\) denote the section-extension class. For an order-\(r\)
lifted marked element \(a_r\), the linearized cyclic contribution is

\[
 N_r=1+\alpha_r+\cdots+\alpha_r^{r-1},\qquad
 \alpha_r=\operatorname{Ad}(a_r)|_V,
\]

so the first two components have the form \(N_2\lambda_{14}\) and
\(N_3\lambda_{15}\). The third component is the derivative of the *five
literal A.18 coface word*. It may be denoted \(N_5\lambda_5\) only after an
independent A.18-to-\(C_5\) identity; the old rho-tail/158 shortcut does not
establish that identity.

The exact type split is:

| type | what is proved | remaining obstruction |
|---|---|---|
| \(p\notin\{2,3,5\}\), one cyclic component | \(N_r\) is onto \(V^{\alpha_r}\) by averaging | joint image of (2), including the A.18 derivative |
| \(p=2\) | \(V^{\alpha_2}/N_2V\) may be nonzero | full joint differential and pentagon transport |
| \(p=3\) | \(V^{\alpha_3}/N_3V\) may be nonzero | full joint differential and pentagon transport |
| \(p=5\) | \(V^{\alpha_5}/N_5V\) may be nonzero if the cyclic reduction is valid | literal five-coface derivative, not a rho replacement |
| any \(p\), nontrivial \(E_H\)-module | ordinary group cohomology of a relabelling group can vanish when coprime | no supplied comparison from that group to (2) |

Separate averaging is not a common correction theorem. Even the legitimate
trivial-action model \(V=\mathbf F_p\), \(p>5\), gives

\[
 v\longmapsto(2v,3v,5v):\mathbf F_p\to\mathbf F_p^3,
\]

whose cokernel has dimension two. This is a warning model, not an asserted
PB4 quotient; it proves that \(p\nmid30\) alone cannot close (3). The
T-28 computation for a particular K(0,5) module is a useful finite cell
calculation, not a theorem for every chief module below \(M\).

For a **fixed finite** quotient \(E_H\), a finite GHA cell is now precise:

1. enumerate irreducible \(\mathbf F_pE_H\)-modules \(V\) for the declared
   primes and the declared action/extension class \(e\);
2. construct the five raw A.18 images and independently evaluate the two
   hexagons and pentagon;
3. compute the full Jacobian (2), its rank/cokernel, and the residual class
   (3);
4. replay marking, onto/charming, representative-independence, and settled
   predicates for every correction in the affine solution set.

An abelian 'coker-nonzero + residual-nonimage' row is an A candidate only
after the isolated B4 semantic bridge is supplied. An all-pass finite cell
is not B.

There is no finite global list of abelian types from the current hypotheses:
the quotient \(E_H\), prime \(p\), and module dimension are not bounded by the
selected \(Q_0=G_9\times PSL_2(8)\). In particular, the absence of a factor
5 in |\(Q_0\)| does not remove a \(p=5\) chief step below \(M\).

## Nonabelian chief factors

If \(V\simeq S^r\) for a nonabelian finite simple \(S\), there is no linear
cokernel. The quotient action is an outer-action datum

\[
 E_H\longrightarrow \operatorname{Out}(S)\wr S_r,
\]

and the extension is a pointed nonabelian extension/abstract-kernel class.
For a chosen lift, define the exact finite correction fibre

\[
 \mathcal L(V)=\{u\in C(V)\times T(V):
   R_{14}(u)=R_{15}(u)=R_5(u)=1,\;
   \text{marked/onto/charming gates pass}\}.             \tag{4}
\]

The two possible outcomes are mathematically distinct:

* \(\mathcal L(V)=\varnothing\) is a chief-level A witness once its isolated
  B4 bridge and target row are bound;
* \(\mathcal L(V)\ne\varnothing\) absorbs only this particular cell. It gives
  no induction through later chief factors unless the transition maps and
  representative choices are also recorded.

For a declared finite \((S,r,E_H)\), (4) is a finite exhaustive GHA cell:
enumerate \(S^r\), the outer-action lifts, extension representatives, and all
corrections. There is no sound unrestricted finite enumeration of \(S\) or
\(r\) in the present problem. Frattini covers address generation, not (4),
and Schur--Zassenhaus addresses a single coprime extension, not the three
typed relations.

## What the primary sources actually supply

* DDL, Proposition 2.2 and Appendix A.2/A.18, supplies the five typed
  homomorphisms and the intersection of their inverse-image kernels. It does
  not supply \(d_{E_H,V}\), its syzygies, or a contraction.
* DDL, Proposition 3.9(A), extends a finite PB3 quotient to PB4 by setting
  the three extra generators to the identity and then takes an isolated
  characteristic refinement. This proves existence of a finite typed
  refinement, not a common chief correction.
* Lochak--Schneps computes separate noncommutative \(H^1\) descriptions for
  the order-3 and five-point pieces. It does not identify them with one
  finite coefficient diagram containing both PB3 hexagons and the PB4
  pentagon.
* Furusho's pentagon-to-hexagon results are pro-unipotent/characteristic-zero
  results; the cited profinite analogue is explicitly not supplied.
* Gaschütz/Frattini generation and the Guralnick--Tiep lifting theorem concern
  generating tuples or one prescribed product relation. They do not imply
  (3) or (4).

Thus the correct theorem target is not “\(H^2\) of \(S_4\)/\(S_5\) vanishes”.
It is the following typed statement:

> **A18 chief-absorption theorem (required).** For every isolated B4-stable
> chief step below \(M\), every marked good quotient pair, and every actual
> five-coface lift, (i) the residual lies in the typed relation cocycle
> space, (ii) its class vanishes in (3), or (4) is nonempty in the
> nonabelian case, and (iii) the correction preserves all side gates and is
> stable under the cofinal isolated transitions.

No source or existing receipt proves this theorem. Conversely, one exact
empty cell satisfying the same gates would be the requested B4-A route; all
finite cells passing are not B4-B.

## Handoff status

    v6 C9 bridge                  retained as finite experiment only
    old rho-tail/158 route        excluded
    joint differential d          exact target, not yet computed globally
    abelian p=2,3,5               explicit exceptional cells
    abelian p not 2,3,5           separate norms pass; joint absorption UNKNOWN
    nonabelian S^r                 nonlinear finite fibre (4), UNKNOWN
    all chief types absorbed      NOT PROVED
    B4-B                           UNKNOWN
    terminal A/B evidence          0 / 0

The shortest next computation is therefore not another generic roof scan: fix
one declared finite \(E_H\) and one chief action, emit the complete raw
A.18/Jacobian receipt, and use the rank/cokernel or exhaustive fibre result
as a typed cell. It can close a cell, but cannot be advertised as global B4-B
without the cofinal chief induction.

