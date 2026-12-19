# Luna reply 152 — B4-B global proof audit (terminal)

Date: 2026-08-17  
Scope: the proposed roof (M=K^{(9)}\cap N_{S_4}), with the recorded
candidate counts (|GT(M)|=972), arithmetic size (324), and putative
outside size (648).  No GAP, GHA, or local production computation was run.

## Verdict

No unconditional B4-B theorem can be extracted from the present 972-window
data.  The correct terminal status is

```text
B4_GLOBAL_B = UNKNOWN
ALL_972_PROFINITE_LIFTS = NOT PROVED
SURJECTIVE_FIBER_TRANSITIONS = NOT PROVED (and not needed for the compactness route)
M-SPECIAL-ABSORPTION = MISSING
```

This is a proof-level STOP, not a resource failure.  The earliest exact
obstruction is the simultaneous typed lifting problem through one B4-stable
chief factor: the two hexagon residuals live in PB3 chief fibers while the
pentagon residual lives in a PB4 chief fiber, and the five A.18 cofaces supply
the transport between them.  Separate cyclic averaging, projectivity,
Gaschütz generation, a product roof, or a finite all-pass cannot prove that
joint correction.

## 1. What is actually established at the roof

The provenance ledger records only a scalar cardinality cross-check for
(M): `provenance/CLAIMS.md:80-81` explicitly says that the 972 check does
not settle the shadow set/NF identity, the direction of the marked maps, or
Lean verification.  The global finite presentation audit likewise notes that
the 972 representatives are not tautologically relators of (U_M):
`sol/luna_reply_152_b4_global_b.md:65-71`.  In particular, a finite quotient
all-pass is one-way evidence: it proves identities in a quotient of (U_M),
not identities in (U_M) itself (`...global_b.md:104-123`).

Thus the implication

\[
\text{all 972 finite evaluations pass}
\Longrightarrow
\text{all 972 elements are profinite GT images}
\]

has no valid proof in the current record.  It would require the all-refinement
survival criterion, not merely the roof evaluation.

## 2. Exact inverse-limit/compactness analysis

The primary 2008 paper supplies the relevant pieces, but in the opposite
logical direction from the desired shortcut:

* isolated objects are cofinal and directed (Corollary 3.5 and Proposition
  3.6, `papers/txt/2008.00066-what-are-gt-shadows.txt:2394-2410`);
* for (K\leq N), the natural reduction is
  (GT^\heartsuit(K)\to GT^\heartsuit(N)), and “survives into (K)” means
  membership in its image (Definition 3.12, `...txt:3014-3025`);
* Corollary 3.13 says that a target is genuine iff it survives into **every**
  finite-index (K\leq N) (`...txt:3026-3030`).

The displayed formulas were checked against the primary PDF page images: p.33
(Theorem 3.8/Proposition 3.9), p.38 (the reduction (3.24), Definition 3.12,
and Corollary 3.13), and p.49 (the five A.18 cofaces).

For a fixed roof target (x\in GT(M)), define

\[
 F_K(x)=\{y\in GT^\heartsuit(K):R_{K,M}(y)=x\}.
\]

The transition (F_L(x)\to F_K(x)) is well-defined for (L\leq K\), but its
surjectivity is not supplied by Corollary 3.5, Theorem 3.8, or Proposition
3.9.  Surjectivity would say that **every chosen** lift at (K) lifts further
to (L), which is much stronger than nonemptiness of (F_L(x)).  The only
primary positive surjectivity theorem found is the special dihedral result
Theorem 4.4 of the 2024 paper, for (K^{(q)}\leq K^{(n)}) only
(`papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt:970-1009`).
It does not apply to (G_9\times PSL(2,8)), mixed extensions below (M), or
the B4 five-coface problem.

There is, however, a precise compactness fact which avoids overclaiming the
need for transition surjectivity.  If (mathcal C) is a nested cofinal
isolated family below (M), and (F_K(x)\ne\varnothing) for every
(K\inmathcal C), then any finite list (K_1,\ldots,K_r) has a common
deeper (L\inmathcal C).  A point of (F_L(x)) reduces to a compatible
tuple in the finite product of the (F_{K_i}(x)).  The cylinder conditions
therefore have the finite-intersection property; compactness of the product
of finite fibers gives an inverse-limit point.  This is the argument recorded
in `sol/luna_reply_152_m_special_cofinal_v1.md:133-167`.

Consequently:

* fiber-transition surjectivity is a sufficient strengthening, but is not the
  missing logical premise;
* the missing premise is uniform nonemptiness of (F_K(x)) for all 972 (x)
  and all members of a cofinal typed family, with reductions preserving the
  marking and all GT conditions;
* objectwise nonemptiness at one roof (M), or at one selected subfamily, is
  not this premise.

## 3. Earliest exact obstruction to the proposed shortcuts

### 3.1 Separate norms do not solve the A.18 joint equation

At an elementary-abelian chief step (V=H/K), the honest correction map has
the typed form

\[
 \Psi_V(v)=
 (N_2\lambda_2(v),N_3\lambda_3(v),N_5\lambda_5(v)),
 \qquad
 (-\beta_2,-\beta_3,-\beta_5)\in\operatorname{im}\Psi_V.
\]

This is the exact first obstruction in
`sol/luna_reply_152_b4_chief_obstruction_v2.md:77-113`.  For the central
model (V=\mathbf F_p), (p>5), with all transports trivial,

\[
v\longmapsto(2v,3v,5v)
\]

has one-dimensional image in (\mathbf F_p^3), although each individual
norm is onto; for example ((1,0,0)) is not in the image.  This is an exact
countermodel to the inference “(p\nmid30) implies a common correction.”  It
is not asserted as an actual PB4 quotient; it pinpoints the missing joint
surjectivity.

The A.18 source itself gives the five homomorphisms and the inverse-image
kernel intersection, but no common chief correction, defect cocycle, or
contracting homotopy (`...chief_obstruction_v2.md:39-73`).  The typed audit
also records that the PB3 and PB4 coefficient fibers are not automatically
the same, and that the pentagon derivative may not be replaced by an order-5
norm without an additional identity
(`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-171`).

### 3.2 Projectivity, Gaschütz, and Frattini do not preserve the marked problem

Proposition 3.9(A) extends a finite PB3 representation by sending the extra
PB4 generators to the identity and then passes to a normal core
(`papers/txt/2008.00066-what-are-gt-shadows.txt:2563-2605`).  This proves an
isolated refinement exists below a finite PB3 kernel; it does not lift a
prescribed roof target through a fixed chief kernel, preserve its marked
cofaces, or preserve its selected fiber.  The corresponding literature audit
states the generation-versus-extension distinction explicitly:
`sol/luna_reply_152_typed_lifting_literature_v1.md:34-71,124-170`.

Free profinite projectivity has the same scope: it solves a specified finite
embedding problem for homomorphisms after the kernel action and extension data
are fixed.  It does not identify the three typed PaB residuals with one
embedding problem, nor preserve all five A.18 maps and the onto/charming
conditions (`sol/luna_reply_152_m_special_cofinal_v1.md:105-131`).  Hence no
Gaschütz/Frattini slogan closes B4-B.

### 3.3 The roof product does not control lower chief factors

Even granting (Q_0=G_9\times PSL(2,8)) and the roof product calculation, a
lower quotient has an extension

\[
1\to V=M/K\to B_3/K\to Q_0\to1.
\]

Goursat describes a subdirect subgroup of a displayed product; it neither
splits this extension nor supplies a marked section or a GT lift.  This is
the exact point made in `sol/luna_reply_152_m_special_cofinal_v1.md:37-67`.

More strongly, under the intended typed premise that (M) is finite-index and
B4-normal, every prime (p) can occur in a lower B4-stable elementary-abelian
chief step by residual-(p) construction, and a lower finite section can carry
an (A_5) quotient (`sol/luna_reply_152_b4_chief_obstruction_v2.md:139-180`
and `:182-208`).  Therefore the order of (Q_0) cannot be used as a
universal chief-factor list, and “the exceptional primes are absent from the
roof” is false as a proof strategy.

### 3.4 Relative cofinality is a direct-factor problem, not ordinary cofinality

The proposed transverse refinement shortcut has an exact finite obstruction.
For (N\le C\triangleleft G), a normal (W) with
(C\cap W\le N) and (CW=G) exists only if (C/N) is a normal direct factor
of (G/N) (`sol/luna_reply_152_relative_cofinal_v1.md:7-29,63-87`).  The
minimal counterexample is (G=\mathbf Z), (C=2\mathbf Z), (N=4\mathbf Z):
(G/N=C_4) has no direct factor (C/N=C_2).  This is a counterexample to the
shortcut itself, not a claim that this exact quotient has already been found
for D972.  The D972-specific direct-factor gate remains unproved
(`...relative_cofinal_v1.md:104-157,177-184`).

## 4. One genuinely sufficient missing lemma

The minimal theorem that would close the B route is the following.

> **M-SPECIAL-ABSORPTION.** For every isolated typed B4-normal refinement
> (K\le M) and every (x\in GT(M)), (F_K(x)\ne\varnothing).  The assertion
> is stable under finite intersections and isolatedization, and each lift
> preserves all five A.18 cofaces, A.13--A.15, marking,
> representative-independence, onto/charming conditions, and the stated
> reduction map.

This is one lemma, not a rebranding of finite all-pass.  A proof strategy is:

1. Use Corollary 3.5 and Proposition 3.6 to reduce arbitrary finite tests to
   a nested cofinal isolated family.
2. Induct over each B4-stable chief layer (K\triangleleft H\le M).  For an
   abelian layer, construct the actual typed fibers (V_{3,14},V_{3,15},V_4),
   all five A.18-induced maps, and a complete relation/syzygy complex.  Prove
   that the defect is closed and its class vanishes in the *joint* correction
   cokernel, including characteristics (2,3,5); then check onto/charming and
   representative conditions after correction.
3. For a nonabelian layer (S^t), replace linear (H^2) by the pointed
   transported intersection of the three relation fibers, with the same
   marked/coface/onto conditions.
4. Prove stability after the next core/intersection.  The compactness argument
   of §2 then produces a compatible profinite lift for each roof target.

The exact formulation and this chief-by-chief strategy are independently
recorded in `sol/luna_reply_152_m_special_cofinal_v1.md:198-224` and
`sol/luna_reply_152_b4_global_lift_literature_v1.md:107-120`.  No cited primary
theorem proves this lemma for the D972 roof.

## Final ruling

The primary literature proves the inverse-limit criterion and isolated
cofinality, not nonempty compatible fibers for a prescribed finite target.
The only available general route to B4-B is therefore:

\[
\boxed{\text{M-SPECIAL-ABSORPTION for all 972 targets}}
\;+
\boxed{\text{finite-fiber compactness}}
\Longrightarrow
\boxed{\text{all 972 genuine, hence 648 outside under the accepted 324-index theorem}}.
\]

The first boxed statement is absent.  Accordingly, the requested
unconditional B4-B theorem is not available, and no 648 profinite outside
shadows may be claimed from the current finite roof evidence.

`STOP: TYPED_CHIEF_ABSORPTION_MISSING; B4-B UNKNOWN.`
