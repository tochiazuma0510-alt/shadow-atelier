# Luna reply 157cr — B5 deletion-kernel surgery audit

Date: 2026-08-18  
Scope: mathematical/source audit only. No GAP, Python, Git, or GHA was run.

## Verdict

The correction in 2607.05283v1 does **not** supply a new correction direction
for the B4 Main-Line lifting problem.  It is a right test braid used to
separate two Moody polynomials, not a correction of a GT-pair or of the
pentagon/hexagon relations.

At braid level the fibre over `Phi` is indeed the right `K5`-torsor

```text
d5^(-1)(Phi) = i(Phi) K5.
```

But `d5(i(Phi) Gamma)=Phi` is also the decisive obstruction.  In every
operadically natural extension, deletion commutes with the three relation
evaluations.  Therefore an upstairs strict solution deletes to a downstairs
strict solution, and the derivative of the downstairs residual along
`Gamma in ker(d5)` is the zero operator.  Such a `Gamma` cannot change, let
alone kill, the `F3` sign-module class from 157co or the coupled class
`beta in coker(D_A18)` from 157cp.

The fifth point gives neither a cyclic `C5` action nor five independent
correction slots.  Here `K5` is the free point-pushing group of rank four,
not the cyclic group of order five.  Cyclically moving the distinguished
point sends `K5` to a different deletion kernel `Kj`.

The tempting face-section shortcut also fails at the first integral test.
Every literal A.18 coface has a strand-deletion left inverse, but the
alternating pentagon operator on abelianizations is

```text
x12 |-> x12,   x23 |-> x34,   x13 |-> -x14,
```

from rank three to rank six.  Its cokernel has rank three, so these sections
do not provide the right inverse or contracting homotopy needed to absorb a
general residual.

A useful repair would have to weaken `d5(Gamma)=1` to “`d5(Gamma)` is a
nontrivial B4 chief correction which becomes trivial only after reduction to
the old roof.”  That is a finite horn/matching problem, and an exact bounded
contract is stated in §8, but it is precisely the already-missing typed
chief-absorption map; it is not proved by the Burau paper.  Hence the proposed
kernel surgery is blocked as a B4-B theorem.

## Source and page-image audit

I read the full 26-page local paper

```text
C:/Users/81905/Desktop/文献リスト/2607.05283v1.pdf
SHA-256 ecaf125b6075bcbcca9d7b9a55274cb1c8e16bb1bf22bbe0737bf25ded381c7c
```

and checked the load-bearing statements on rendered page images:

* p.3, Observation 2.1: the standard inclusion
  `f:Bn -> B(n+1)` sends `ker(rho_n)` into `ker(rho_(n+1))`;
* p.4: arcs carry a right braid action and braid products are written from
  left to right, so `(beta)(Phi*Gamma)=((beta)Phi)Gamma`;
* p.8: the Birman exact sequence defines the point-pushing kernel;
* pp.17--20, Proposition 6.4 and its proof;
* p.21, Corollary 6.5 and the proof of the main theorem.

I also checked the exact B4 equations on page images of

```text
papers/2008.00066-what-are-gt-shadows.pdf
SHA-256 c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33
```

at pp.13--14 and Appendix pp.47--49.  The products below retain the displayed
paper order.  A native permutation/matrix implementation with the opposite
composition convention would have to reverse displayed factor lists.

What Proposition 6.4 actually says is narrow.  Under the proper-product
hypothesis `Phi=Phi'*Gamma1`, it chooses a loop
`Gamma=gamma2 o gamma1` pushing `p5` so that the bad nested four-puncture
disks become five-puncture disks.  Both `i(Phi)*Gamma` and `Gamma` then obey
the paper's disk-sequence parity condition, and `Gamma` can be adjusted so
that their geometric intersection counts differ.  Corollary 6.5 turns this
into

```text
M_(i(Phi)*Gamma) != M_Gamma.
```

If `Phi` were in `ker(rho4)`, Observation 2.1 would give
`rho5(i(Phi))=1`, hence

```text
rho5(i(Phi)*Gamma) = rho5(Gamma),
```

which would force equality of the relevant homology/Moody data.  The
constructed inequality is a contradiction.  The paper never asserts
`i(Phi)*Gamma=1`, never makes it a GT-pair, and never uses Gamma to solve a
braid relation.  Its remark on p.20 even says that iterating the construction
for several bad disk types loses the simultaneous parity control; the fact
that only one bad type occurs is crucial there.

## 1. Exact inclusion, deletion, and Artin formulas

Let `B5(p5)` be the subgroup of `B5=Mod(D5)` fixing the fifth marked point.
The Birman exact sequence and the standard inclusion give a split sequence

```text
1 -> K5 -> B5(p5) --d5--> B4 -> 1,
                    i
B4 ----------------> B5(p5),             d5*i = id.
```

Here

```text
K5 = ker(d5) = Push(pi1(D4,p5)) ~= F4.
```

Both `i` and `d5` are group homomorphisms on the displayed domains.  On the
full pure braid group every strand is fixed, so each ordered strand deletion

```text
dj:PB5 -> PB4,       1 <= j <= 5,
```

is also a group homomorphism after order-preserving relabelling.  Deleting a
fixed label is not a homomorphism on all of `B5`, because a general braid can
move that label; the stabilizer or the pure subgroup is load-bearing.

With the standard pure generators

```text
x_ij = sigma_(j-1) ... sigma_(i+1) sigma_i^2
       sigma_(i+1)^(-1) ... sigma_(j-1)^(-1),
```

the inclusion fixes `sigma1,sigma2,sigma3` and all `x_ij` with `j<=4`.
The point-pushing kernel has the free basis

```text
g1=x15 = sigma4 sigma3 sigma2 sigma1^2 sigma2^-1 sigma3^-1 sigma4^-1,
g2=x25 = sigma4 sigma3 sigma2^2          sigma3^-1 sigma4^-1,
g3=x35 = sigma4 sigma3^2                         sigma4^-1,
g4=x45 = sigma4^2.
```

Thus the paper's correction has the form

```text
Gamma = w(g1,g2,g3,g4) in K5
```

for a loop word determined geometrically by `Phi`; Proposition 6.4 does not
give one fixed Artin word valid for all `Phi`.

The full five-deletion profile of this basis is useful because it displays
the coupling which a “five slots” argument must respect:

| map | `x15` | `x25` | `x35` | `x45` |
|---|---|---|---|---|
| `d1` | `1` | `x14` | `x24` | `x34` |
| `d2` | `x14` | `1` | `x24` | `x34` |
| `d3` | `x14` | `x24` | `1` | `x34` |
| `d4` | `x14` | `x24` | `x34` | `1` |
| `d5` | `1` | `1` | `1` | `1` |

In particular, one `Gamma` supplies one correlated four-face tuple, not five
independent PB4 corrections.  On abelianizations the source has rank four,
whereas `(PB4^4)^ab` has rank 24, so the unrestricted four-face map cannot be
surjective.

## 2. The literal Main-Line correction has a different type

For `N` in the B4 normal finite-index poset, a B4 GT-pair is a pair

```text
(m mod N_ord, f mod N_PB3),
```

not a single B4 braid.  The page-13 relations are

```text
sigma1 x12^m f^-1 sigma2 x23^m f
  = f^-1 sigma1 sigma2 (x13 x23)^m                   (2.18),

f^-1 sigma2 x23^m f sigma1 x12^m
  = sigma2 sigma1 (x12 x13)^m f                     (2.19),
```

in `B3/N_PB3`, and

```text
phi_234(f) phi_1,23,4(f) phi_123(f)
  = phi_1,2,34(f) phi_12,3,4(f)                     (2.20)
```

in `PB4/N`.  The five homomorphisms in A.18 are exactly

| coface | `x12` | `x23` | `x13` |
|---|---|---|---|
| `phi_123` | `x12` | `x23` | `x13` |
| `phi_234` | `x23` | `x34` | `x24` |
| `phi_12,3,4` | `x13 x23` | `x34` | `x14 x24` |
| `phi_1,23,4` | `x12 x13` | `x24 x34` | `x14` |
| `phi_1,2,34` | `x12` | `x23 x24` | `x13 x14` |

Put, in that order,

```text
b1=phi_123(f), b2=phi_234(f), b3=phi_12,3,4(f),
b4=phi_1,23,4(f), b5=phi_1,2,34(f).
```

The exact pentagon defect is

```text
P(f) = (b5 b3)^(-1) b2 b4 b1.                       (5)
```

A chief correction is one allowed correction `c` of the pair data.  If it
is applied on the right as `f -> f c`, its five factor corrections are the
correlated values `phi_i(c)`, and (5) becomes

```text
P(f c) = ((b5 phi5(c))(b3 phi3(c)))^(-1)
         (b2 phi2(c))(b4 phi4(c))(b1 phi1(c)).        (6)
```

The same single `c` must solve both displayed hexagons and preserve marking,
the B2/B3/B4 onto maps, charming/heart, settlement, representative
independence, and reduction.  This is precisely the typed finite fibre
`F_A18(K,H;q)` and joint map `D_A18` isolated in reply 157cp.

No map

```text
K5 -> {allowed (m,f)-corrections}
```

is defined in either paper.  The braid torsor `i(Phi)K5` is therefore not
the pointed chief torsor `f0*C`, and its four deletion images are not the
five A.18 coface images.  Faces `dj:PB5->PB4` and cofaces
`phi_i:PB3->PB4` even have opposite source/target types.  A new
face/coface matching or horn theorem is required before the table in §1 can
act on (6).

At braid level, multiplication by the pure `Gamma` preserves the strand
permutation and deletion preserves the original braid.  That is not the
Main-Line cyclotomic marking, and it does not establish any of the three
onto maps or charming/settled source-kernel conditions.  These side gates
are simply outside Proposition 6.4.

## 3. Face sections do not give the required contracting homotopy

There is a genuine simplicial-looking feature, but it has the wrong
variance for the desired conclusion.  Let

```text
qj:PB4 -> PB3
```

delete strand `j` and relabel the remaining strands in order.  Direct
substitution in the A.18 table gives the following exact **word-level**
retractions:

```text
q4 phi_123       = id,       q1 phi_234       = id,
q1 phi_12,3,4    = id,       q2 phi_12,3,4    = id,
q2 phi_1,23,4    = id,       q3 phi_1,23,4    = id,
q3 phi_1,2,34    = id,       q4 phi_1,2,34    = id.       (7)
```

For example,

```text
q1(x13 x23)=x12,  q1(x34)=x23,
q1(x14 x24)=x13,
```

and the other identities follow in the same way: precisely one factor is
killed when a doubled strand is deleted.  Thus each coface is a split
monomorphism.  This is not the split epimorphism needed to solve an arbitrary
relation residual.  The cross composites `qj phi_k`, with `j` not a
retraction for `phi_k`, are nonzero, so five independently chosen left
inverses cannot be assembled into five independent correction slots.

The obstruction is already visible integrally, without any finite-group
assumption.  Abelianize with bases

```text
PB3^ab = <x12,x23,x13> = Z^3,
PB4^ab = <x12,x13,x14,x23,x24,x34> = Z^6.
```

The linearization of the exact pentagon defect (5) at the identity is the
alternating A.18 coface operator

```text
delta = phi_123 + phi_234 - phi_12,3,4
        + phi_1,23,4 - phi_1,2,34.
```

Using the five rows of the literal A.18 table gives

```text
delta(x12)= x12,
delta(x23)= x34,
delta(x13)=-x14.                                  (8)
```

Hence

```text
im(delta)=<x12,x34,x14> ~= Z^3,
coker(delta) has free rank 3.                      (9)
```

In particular, `delta` has a left inverse onto its image but no right
inverse on the raw pentagon residual module.  The class of `x13`, for
example, is not correctable by this operator.  Reducing (9) modulo any prime
leaves a three-dimensional cokernel.  Thus ordinary face sections cannot
by themselves kill the `p=2`, `p=3`, or `p=5` residual.
Any charming/commutator or source-kernel restriction on the allowed `c`
only shrinks this correction domain, so it cannot turn this failed raw
surjectivity test into a formal contraction.

This also distinguishes a standard simplicial normalization from the
contracting homotopy required here.  Ordinary face/degeneracy identities
split off the degenerate summand; they do not make the normalized Moore
complex acyclic.  A contraction of the actual matching object would require
an additional word identity `delta h=id` on every admissible residual (or
the corresponding `delta h+h delta=id` identity on its full relation
complex).  Neither paper states such an extra degeneracy, and (9) rules it
out on the unrestricted integral A.18 module.

The Fadell--Neuwirth kernel does not repair this rank defect.  If
`Gamma^ab=(a,b,c,d)` in the basis `(x15,x25,x35,x45)`, the table in section
1 gives

```text
d1 Gamma = b x14 + c x24 + d x34,
d2 Gamma = a x14 + c x24 + d x34,
d3 Gamma = a x14 + b x24 + d x34,
d4 Gamma = a x14 + b x24 + c x34,
d5 Gamma = 0                                      (10)
```

in `PB4^ab`.  Every integral combination of these untransported faces lies
in `<x14,x24,x34>`; it cannot be a universal right inverse to (8).  A
transport that permutes the distinguished fifth point moves `K5` to another
kernel `Kj`, so it is not an endomorphism of the fixed fibre unless an
additional matching theorem is supplied.

Equations (7)--(9) give a concrete abstract countermodel to the hoped-for
formal argument: keep the exact split cofaces and deletions on the free
abelian pure-braid modules, take the obstruction module

```text
Q = PB4^ab / im(delta) ~= Z^3
```

(or `Q tensor Fp`), and take `beta=[x13]`.  All the accepted face-section
identities hold, while the correction map to `Q` is zero and `beta` is
nonzero.  Therefore any successful triangularization must prove the extra
typed assertion that every joint hexagon/pentagon residual lies in the
three-dimensional image in (8), together with compatible nonabelian and
side-gate analogues.  That assertion is exactly absent from the current
Main-Line and Burau inputs.

## 4. The exact zero operator on retained residuals

There is a short formal obstruction which every proposed adaptation must
pass.  Let

```text
R4(Phi) = (Hex1(Phi), Hex2(Phi), Pent(Phi))
```

denote the complete typed residual, and suppose an upstairs construction
`R5` and deletion on its coefficient diagram have been defined naturally.
Naturality means

```text
delete(R5(Psi)) = R4(d5(Psi)).                        (11)
```

For every `Gamma in K5`,

```text
d5(i(Phi) Gamma)=Phi,

delete(R5(i(Phi) Gamma))=R4(Phi).                     (12)
```

Thus:

* if `R5(i(Phi) Gamma)=1`, equation (12) implies `R4(Phi)=1` already;
* varying `Gamma` cannot alter any residual quotient retained by `d5`; and
* at an elementary chief factor the induced correction operator is exactly

  ```text
  D_K5 : (K5-chief correction space) -> Q_A18,
  D_K5 = 0.                                           (13)
  ```

Equation (13), not a parity analogy, is the action on the two hexagons and
the literal pentagon.  If an attempted B5 construction violates (11), it
does not delete to the original B4 Main-Line problem and needs a new semantic
bridge; if it satisfies (11), the no-go (12) applies.

Using `d1,...,d4` instead can create nontrivial PB4 words, as the table in
§1 shows, but then the result is not the retained `d5` face.  The paper
contains no identity identifying those four words with the five correlated
coface corrections in (6), and no assertion that the resulting data come
from one corrected pair `(m,f c)`.

## 5. The sign-module countermodel survives

Take the exact countermodel from 157co:

```text
Q = F3 with the S3 sign action,
a 3-cycle acts by +1,
a moving reflection acts by -1,
beta=1,
the original chief boundary map is zero.
```

By (13), adjoining the B5 deletion-kernel direction enlarges the boundary
map by another zero summand.  The obstruction remains `beta=1`.

For the pure-axis root, an outside power has `3` not dividing `n`, and

```text
S_n(+1) beta = n != 0 in F3.
```

For an arithmetic-twisted moving reflection, an outside power has `n` odd,
and

```text
S_n(-1) beta = 1 != 0 in F3.
```

Therefore the proposed B5 surgery neither excludes nor kills this module.
It preserves the roof because it deletes to one, but it preserves the defect
for the same reason.

## 6. Prime-by-prime elementary conclusion

| characteristic | effect of the B5 kernel direction | consequence for the outside selector |
|---|---|---|
| `p=2` | zero by (13) | The existing pure-axis test and the authenticated coarse `C2^6` identity-operator `n=2` result remain valid at their stated grade. B5 supplies no uniform typed absorption and does not type the ambient `C2^24` cell. |
| `p=3` | zero by (13) | The moving-reflection roof stays outside under odd powers, but the sign-module obstruction above survives exactly. |
| `p=5` | zero by (13) | There is no new fivefold norm. A q5/Burau result retains its necessary finite-image grade until connected to the literal `D_A18` fibre. |

The notation is especially treacherous in the last row.  `K5` is
`pi1(D4,p5)`, a free group of rank four; it is not `C5`.  Nor does the set of
five punctures give a `C5` action on this kernel.  If `r` is a braid inducing
a 5-cycle on punctures, then

```text
r K5 r^(-1) = K_(r(5)),
```

so the five conjugates lie successively in different deletion kernels.
Requiring the same correction to lie in every `Kj` restricts it to the
Brunnian intersection, where all five deletion slots are trivial.  Thus a
cyclic average of five conjugates is not an operation inside the torsor
`i(Phi)K5`.

There is consequently no uniform elementary-chief absorption lemma from
this construction.  The axis/moving-reflection selector remains useful once
157cp's actual common correction has been found, but the B5 push-map does not
find it.

## 7. Nonabelian factors and the exact word map

For a chief factor `S^t`, equation (12) remains a literal ordered group
identity; no linearization is needed.  The retained residual is independent
of `Gamma`, so ordered kernel surgery is not surjective onto a nontrivial
residual fibre.

The four nontrivial faces also do not yield five independent conjugate
slots.  Conjugation moves the distinguished deletion kernel as just
explained, and even the unrestricted face map has the rank obstruction in
§1.  A particular finite quotient could have a smaller matching object on
which the face map happens to be onto, but this is a finite property of that
quotient, not a theorem of Proposition 6.4.

For one pinned finite stage, the honest nonabelian decision is the following
single ordered word map.  Let `J5=ker(d5:E5->E4)` in the supplied finite
PB5 quotient, let `C3` be the complete allowed `S^t` correction set for
`f`, and let `Li:J5->E4` be five **proved** face/inner-transport word maps.
Define the matching domain

```text
D = { (c,gamma) in C3 x J5 :
      Li(gamma)=phi_i(c) for all five declared slots,
      all source, gauge, marking, and representative transports match }.
```

Then evaluate, without commuting factors,

```text
W_(m,f)(c,gamma)
  = ( Hex1(m,f c), Hex2(m,f c),
      ((b5 phi5(c))(b3 phi3(c)))^(-1)
       (b2 phi2(c))(b4 phi4(c))(b1 phi1(c)) ).         (14)
```

The desired finite fibre is the subset of `W^(-1)(1,1,1)` passing all
onto/charming/heart/settlement/reduction gates.  Formula (14) is the exact
finite word map requested by the nonlinear branch.  No source proves it is
surjective or even that the maps `Li` exist with the required typing.

## 8. Smallest repair and bounded exhaustive contract

The strong lemma proposed in the task cannot be added: equations (11)--(13)
refute it whenever the downstairs residual is nonzero.  The smallest
potentially useful replacement is:

> **Typed B5 horn-surgery lemma.** At an immediate chief step `K<=H`, allow
> `Gamma` with `d5(Gamma)=c4` in the B4 chief kernel, not necessarily one,
> while requiring `c4` to become trivial after reduction to `H` and hence to
> the fixed roof.  The other four faces must match the five A.18 transports
> of one allowed correction `c`, and the resulting pair must pass the two
> hexagons, (2.20), marking, onto/charming/heart, settlement,
> representative-independence, and reduction.

Now

```text
d5(i(Phi) Gamma)=Phi c4,
```

so a fine-level B4 residual can genuinely change while the old roof remains
fixed.  This avoids the zero operator, but it is exactly a horn formulation
of the missing `D_A18` common-correction theorem.  The section `i` alone does
not prove it, and ordinary Artin relations give the face table but not the
required surjectivity.

For a pinned finite first-bad manifest, the repair has a fail-closed bounded
decision:

1. supply finite multiplication tables `E3,E4,E5`, the chief quotients,
   `i`, all five `dj`, all five A.18 `phi_i`, and independently replay
   `d5*i=id` and every face/coface identity claimed;
2. supply the complete H-level source list, all `m` lifts, the allowed
   correction set `C3`, and
   `J5,H={gamma in E5 : d5(gamma) lies in C4}`;
3. enumerate every `(c,gamma)` in `C3 x J5,H`.  The exact raw state count per
   source/m-lift is `|C3|*|J5,H|`; if no semantic assignment of the five
   faces is supplied and all assignments are explored diagnostically, the
   count is `120*|C3|*|J5,H|`, but an assignment is accepted only after its
   Artin/operadic identity is proved;
4. check the five matching equations, then replay the ordered word (14),
   both exact page-13 hexagons, all side gates, and the canonical reductions;
5. independently reconstruct every table and row.  Timeout, a missing map,
   a failed identity, or a necessary-only Burau/Magnus zero is `UNKNOWN`.

A positive row is sufficient for that literal typed chief step because it
contains the actual corrected `(m,f c)` in `ML(K)` and its exact roof
reduction.  An exhaustive empty row set is a typed first-bad obstruction for
that pinned manifest.  This is the 157cp finite decision with an additional
PB5 horn witness; the B5 witness does not replace any 157cp gate.

There is no single bounded list of all isolated refinements or all their
chief factors, so this stage contract is not a uniform B4-B proof.  For the
original strict condition `d5(Gamma)=1`, the mathematical result is already
the zero-action no-go (13), not a pending finite run.

B5_KERNEL_SURGERY_BLOCKED
