# 157av hostile re-audit: the proposed (C_2^6) (B_4) bridge

## Audit boundary and primary-source check

I read `sol/luna_reply_157as_c2six_b4_chief_bridge.md`, the cited phase-2b,
first-chief, PB4, typed-158, pentagon-semantics, and A.18 reports, and the
full kickoff.  I also inspected page images of
`papers/2008.00066-what-are-gt-shadows.pdf` at pp. 13, 33, 34, 44, 48, and
49.  The page-33/34 images are especially relevant to the proposed
forget-strand map and its isolatedization.

## 1. A.18 direction and the PB4 map

The five A.18 maps have the direction

\[
  \phi_i:PB_3\longrightarrow PB_4,
\]

not (PB_4\to PB_3).  With the PB3 triple ordered as
`(x12,x23,x13)`, the exact generator images in the p.49 image are

```text
phi123       -> (x12,          x23,          x13)
phi234       -> (x23,          x34,          x24)
phi12,3,4    -> (x13*x23,      x34,          x14*x24)
phi1,23,4    -> (x12*x13,      x24*x34,      x14)
phi1,2,34    -> (x12,          x23*x24,      x13*x14).
```

Thus the formulas in 157as are correct, including their ordering.  The
paper's Proposition A.2 proves these five maps are homomorphisms
`PB3 -> PB4`; it does not itself provide a reverse map.

The proposed map

```text
x12 |-> psi(x12), x23 |-> psi(x23), x13 |-> psi(x13),
x14 |-> 1,         x24 |-> 1,         x34 |-> 1
```

is, however, exactly the extension used in Proposition 3.9 (p.33 image):
for a finite permutation representation (psi:PB_3\to S_n), the paper
states that the assignments satisfy all PB4 relations (A.3) and define a
homomorphism.  For abstract (E) or (P), compose with a faithful finite
regular permutation embedding, or equivalently use the standard forget-the-
fourth-strand map (PB_4\to PB_3).  Therefore this is not the old raw-158
normal-closure shortcut, and the assignment does satisfy the complete PB4
relations.  The only wording correction needed is that Proposition 3.9 is
stated through (S_n), with the (E/P) map obtained by composition.

## 2. Kernels and the S4 core

Assuming the already pinned marked map (\psi_E:PB_3\twoheadrightarrow E)
and (\psi_P=\pi\psi_E), the elementary kernel statements are valid.  If
`tilde_psi_Q` denotes the above extension, then

```text
L_E = ker(tilde_psi_E) <= L_P = ker(tilde_psi_P),
```

and restriction of `tilde_psi_E` to `L_P` has image exactly
`ker(pi)=V`.  Its kernel is `L_E`, so

```text
L_P/L_E ~= V
```

provided the marked (E)-map is indeed onto, as claimed by the pinned
phase-2b certificate.  Both kernels are finite-index and PB4-normal, but
they need not be B4-normal.

For (s\in B_4/PB_4\simeq S_4), set
`L_{Q,s}=s L_Q s^-1`.  The definitions

```text
C_E = intersection_s L_{E,s},
C_P = intersection_s L_{P,s}
```

are the B4 cores (the intersection may be taken over the 24 coset
representatives because (L_Q\triangleleft PB_4)).  They are finite-index,
B4-normal subgroups with `C_E <= C_P`.

The map

```text
h*C_E |-> ( h*L_{E,s} )_s
```

from `C_P/C_E` to the product of `L_{P,s}/L_{E,s}` is well-defined: `h` lies
in every `L_{P,s}`, and its kernel is
`C_P intersection intersection_s L_{E,s}=C_E`.  Conjugation by B4 permutes
the cosets and transports the factors, so the injection is B4-equivariant.
Consequently its image is a B4-stable submodule of (V^{24}).

This injection does **not** prove a nonzero quotient.  The image can be zero,
even though each un-cored quotient is (V\ne0).  No existing receipt cited
by 157as computes the 24-coordinate core action, its image, or a nonzero
minimal B4-stable submodule.  Hence no (C_2^6) B4 chief section follows
from the current data.  If the image is nonzero, a finite computation of its
minimal nonzero B4-stable submodules is still required; only then is there a
chief factor, and it need not be the marked six-dimensional (E)-module.

## 3. Isolated typing

Proposition 3.9 (p.33 image) starts with a finite-index normal
`N <= PB3`, forms the finite-index characteristic intersection in PB4, and
then invokes Corollary 3.5 (p.34 image) to obtain **some** isolated
`K in NFI_PB4^isolated(B4)` below that intersection, with
`K_PB3 <= N`.  This proves an isolatedization/existence statement.

It does not prove that `C_E`, `C_P`, or their quotient is isolated, nor that
there is an isolated triple `K <= H <= M_B4` with quotient (V).  A core
only proves B4-normality; it is not an isolatedness certificate.  The old
PB3 isolated subgroup `K^(9) intersection N_S4` likewise cannot be promoted
to a B4-isolated object without a new construction.  Thus the proposed
candidate pair is a finite B4-normal pair, not yet a typed Main-Line pair.

## 4. A.18 obstruction complex

The two hexagon residual words have the correct source equations and
orientation: they are the left side times the inverse of the right side of
the paper's (2.18) and (2.19).  The pentagon word

```text
(u4*u5)^-1 * u1*u2*u3
```

is likewise a valid single residual for (2.20).  But the five `u_i` are five
occurrences in one pentagon relation, not five independent residual
equations.  A five-component bookkeeping vector is sound only if the exact
one-word relation, its factor-level derivatives, and all identities among
those factors are included.  Treating `Pent5` as five free equations would
overconstrain the problem and is not justified by the paper.

The intended cochain shape is plausible,
`d0:C0->C1`, `d1:C1->C2`, and `d2:C2->C3`, but 157as does not supply the
actual finite syzygy module or prove `d1*d0=0` and `d2*d1=0`.  Therefore the
display

```text
Q = ker(d2) / image(d1:C1bar -> ker(d2))
```

is not yet a typed quotient: the asserted codomain of `d1` and its descent
through `C1bar=C1/im(d0)` are part of what must be proved.  The right-error
choice `T_y(v)=y^-1*v*y` is internally appropriate as a right conjugation
action, but it is an anti-homomorphism if written as an ordinary left
operator; the crossed-cocycle convention must therefore be stated with the
corresponding right-action order.  The same-element power identity follows
once the full obstruction class and action are defined, but it does not
follow for the guessed linearized residuals merely from writing a norm.

## 5. The “one missing lemma” and the smallest noncircular repair

The proposed one lemma simultaneously assumes an isolated B4 triple, a
nonzero first B4 chief section identified with (V_0), five-coface descent,
and the equivalence

```text
typed lift to ML(K)  <=>  vanishing of the complete obstruction class.
```

That last equivalence is the desired lifting theorem in obstruction-language,
not a smaller prerequisite.  The claim is therefore circular as stated.

The smallest noncircular replacement is a finite sequence of independent
obligations:

1. Compute the exact 24-factor cores and prove `C_P/C_E != 0`; compute a
   minimal nonzero B4-stable factor and its action (without presupposing that
   it is (C_2^6)).
2. Produce isolated B4-normal `K <= H` containing the required marked data,
   and separately type the ambient `M_B4`; certify all inclusions and finite
   quotients.
3. Build the finite PB4/B4 presentation with A.3, all five A.18 cofaces,
   both hexagons, the single pentagon relation, marking, onto, and every
   required syzygy; prove the three displayed differentials are well typed,
   square to zero, and are representative-independent.
4. Prove the two directions of the lift/zero-class correspondence by replaying
   actual corrections in that finite presentation.  Only after this may the
   crossed-cocycle norm be used as a necessary or sufficient test.

## 6. Exponents

In characteristic two, `N_(2d)(T)=0` follows from `T^d=1`, since
`N_(2d)=(1+T^d)N_d`.  Therefore `{2,4,6,14,18}` is safe only conditionally
when the exact chief-factor action orders are respectively among
`{1,2,3,7,9}` (and any required roof-loop order is also incorporated).
The set `{2,3,4,7,9}` is a direct-test list, not a general norm-vanishing
list: only 2 and 4 are justified from action orders 1 and 2, while 3, 7,
and 9 require their own exact action-order hypotheses.  The existing PB3
roof/power data do not establish the corresponding B4-chief action orders.

BLOCKER_C2SIX_B4_BRIDGE: the core injection and forget-strand map are sound, but the current data prove neither a nonzero B4 chief section nor isolated typed objects, and the proposed single missing lemma circularly assumes the full typed ML lift equivalence; the bridge cannot be promoted without the four finite obligations above.
