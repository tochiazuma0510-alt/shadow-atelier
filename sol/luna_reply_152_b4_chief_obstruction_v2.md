# B4 chief-step audit v2: typed cofaces and the actual remaining obstruction

Date: 2026-08-17

Scope: paper-level mathematics only. No GAP, 7-adic, Fox, Magnus, or KBMAG
calculation was used. This is a new report; v1 is unchanged.

## Executive verdict

The proposed chief-factor shortcuts can be decided more sharply than in v1.

1. The A.18 source proves that the five coface maps are homomorphisms and that
   the induced PB3 kernel is the intersection of five typed inverse images. It
   does not supply a common chief-kernel correction, a defect cocycle, or a
   contracting homotopy. Therefore p not dividing 30 makes the three cyclic
   corrections separately solvable, but does not make the joint correction
   solvable.

2. Even granting the intended roof M = K^(9) intersection N_S4 all missing
   typing hypotheses (finite index, B4-normality, and M <= PB4), its lower
   B4-stable chief factors are not restricted to the primes or simple factors
   of the selected quotient Q0 = G9 x PSL(2,8). For every prime p, a residual-p
   construction gives a nontrivial elementary-abelian p-chief step below M.
   In particular, the absence of a factor 5 in |Q0| does not remove the
   pentagon-characteristic case.

3. Residual solvability/prosolvability cannot eliminate nonabelian chief
   factors. The free F2 section gives a finite nonsolvable section (starting
   with an A5 quotient), and Proposition 3.9 extends it to a finite B4-stable
   quotient. A B4-stable chief series then contains S^t for a nonabelian finite
   simple S (the core operation need not leave S literally equal to A5).

These conclusions refute the proposed type-restriction routes. They do not
prove global B4-B. The exact remaining theorem is a typed chief-absorption
statement: for every chief factor below M, the actual A.18 defect class must
lie in the image of the joint correction map, and the corrected marked,
coface, onto, representative, and charming data must persist.

## 1. What the primary A.18 data actually say

The primary source defines the five PB3-to-PB4 cofaces in (A.16), proves they
are group homomorphisms (Proposition A.2), and lists their generator values in
(A.18). With xij denoting the pure braid generator, the relevant table is:

| coface | x12 image | x23 image | x13 image |
|---|---|---|---|
| phi_123 | x12 | x23 | x13 |
| phi_234 | x23 | x34 | x24 |
| phi_12,3,4 | x13 x23 | x34 | x14 x24 |
| phi_1,23,4 | x12 x13 | x24 x34 | x14 |
| phi_1,2,34 | x12 | x23 x24 | x13 x14 |

For finite-index B4-normal N <= PB4, equation (2.4) is

    N_PB3 = intersection over phi in {123,234,12,3,4,1,23,4,1,2,34}
             of phi^(-1)(N).

Proposition 2.2 proves this is finite-index normal in B3. The source anchors
are:

* `papers/txt/2008.00066-what-are-gt-shadows.txt:591-610` for (2.4) and
  Proposition 2.2;
* `papers/txt/2008.00066-what-are-gt-shadows.txt:4035-4092` for (A.16)--(A.18);
* `papers/txt/2008.00066-what-are-gt-shadows.txt:2563-2604` for the stronger
  finite PB3-to-PB4 extension (Proposition 3.9(A));
* `papers/txt/2008.00066-what-are-gt-shadows.txt:763-768` for the weaker
  Proposition 2.5(A).

The intersection formula says which PB3 elements are killed by all five
cofaces. It does not say that one correction in a chief kernel has one common
value in all five images, nor that the pentagon equations form an exact or
contractible cochain complex. No lambda_2, lambda_3, lambda_5, differential,
or homotopy occurs in A.18, (2.4), or Proposition 2.2.

## 2. Joint correction: why p not dividing 30 is insufficient

At a first B4-stable chief step

    1 -> V = H/K -> E_K -> E_H -> 1,

assume first that V is elementary abelian. For the cyclic pieces of the
marked equations write

    a_r in E_K,
    alpha_r = conjugation by a_r on V,
    N_r = 1 + alpha_r + ... + alpha_r^(r-1),   r = 2,3,5.

If beta_r = a_r^r is the residual defect, a correction v in V changes the
r-th defect by N_r(v). The typed B4 problem transports this correction through
the A.18 data. Denote those (not automatically identical) maps by lambda_r.
The valid linear chief-step test is therefore

    Psi_V(v) = (N_2 lambda_2(v), N_3 lambda_3(v), N_5 lambda_5(v));
    a compatible correction requires
    (-beta_2,-beta_3,-beta_5) in image(Psi_V).                 (C)

For one r-equation and p not equal to r, the averaging operator

    N_r = r * e_r,
    e_r = r^(-1) * (1 + alpha_r + ... + alpha_r^(r-1))

maps V onto the alpha_r-fixed subspace. This is the complete consequence of
coprime averaging. It is not joint surjectivity. The central trivial-action
model

    V = F_p, p > 5, lambda_2 = lambda_3 = lambda_5 = identity,
    Psi_V(v) = (2v, 3v, 5v)

has a one-dimensional image in F_p^3; for example (1,0,0) is not in its
image. This is not asserted to be a PB4 counterexample. It is a countermodel
to the inference that three separate averages imply one common correction. It
is compatible with the formal A.18 situation on a central chief kernel, where
every coface acts trivially on that kernel.

A sufficient extra theorem can be stated exactly:

> Typed contraction lemma. Suppose the A.18 transports assemble the residual
> spaces and marked/coface compatibility equations into a finite B4-equivariant
> cochain complex, the defect triple is a cocycle, and a B4-equivariant
> contracting homotopy exists on the relevant cocycle subspace. If every
> averaging order used by that homotopy is invertible in F_p, then (C) is
> solvable.

The proof is the averaged homotopy identity. If all averaging orders have only
the primes 2, 3, and 5, p not dividing 30 suffices. But the primary source
does not define this complex or homotopy. Hence the proposed p not dividing 30
route is conditional, not a theorem about the typed A.18 system.

## 3. Every exceptional prime can occur below a correctly typed roof

In characteristic p = r,

    N_r = (alpha_r - 1)^(r-1).

For the trivial one-dimensional module, N_r = 0. Thus the corresponding
cyclic defect is completely uncorrectable in that module; the p = 2, 3, 5
cases need a real module argument.

There is also no roof-only argument that removes these primes. Assume the
intended M is actually finite-index and B4-normal with M <= PB4. Let

    F = <x12,x23> = F2 <= PB3,    C = F intersection M.

Then C has finite index in F. Fix a prime p and a nonidentity w in C. Free
groups are residually p, so there is a homomorphism F -> P to a finite p-group
with w having nonidentity image. Extend it over

    PB3 = F2 x <c>

by sending the central c to 1. The PB3 decomposition is stated at
`papers/txt/2008.00066-what-are-gt-shadows.txt:1941-1948`.

Proposition 3.9(A) then supplies the relevant PB4 extension: the prescribed
PB3 images are used, x14, x24, x34 are sent to the identity, and the formulas
define a finite PB4 quotient. Take the normal core J in PB4 of the extended
kernel. Since J is the intersection of finitely many conjugate kernels,

    PB4/J embeds in P^t

for some finite t. It is therefore a finite p-group. Its subgroup

    M/(M intersection J)

is nontrivial because w survives, and is also a finite p-group. Choose a
minimal nontrivial subgroup of this quotient that is normal under M and
invariant under the B4 action. Its Frattini subgroup is characteristic and
has the same invariance; minimality forces that Frattini subgroup to be 1.
The subgroup is consequently elementary abelian. Its preimage gives a
B4-stable chief step

    M intersection J < H <= M,
    H/(M intersection J) is isomorphic to (C_p)^d.              (E)

This works for every p, including 2, 3, and 5. It is a construction in the
finite B4-stable refinement poset. It does not assert that the chosen J is
isolated in the GT-shadow groupoid: isolatedization can pass to a smaller
kernel and destroy a selected witness. It does prove that no restriction to
the factors visible in Q0 follows from the finite roof quotient. In
particular, 5 not dividing |Q0| cannot eliminate the pentagon-characteristic
chief case.

## 4. Nonabelian chief factors are also not excluded

Let C0 be the core of C in F. It is a finite-index free group of rank at least
two. Choose an epimorphism C0 -> A5 (a rank-two free group has a standard
two-generator presentation of A5), and let L be the core in F of its kernel.
Then L is finite-index normal in F, L is contained in the kernel, and

    C0/L ->> A5.

Extend F/L over c by c -> 1, extend to PB4 by Proposition 3.9(A), and take
the PB4-normal core J of that kernel. Since J is contained in the extended
kernel,

    C0/(C0 intersection J) ->> C0/L ->> A5.                  (F)

Hence M/(M intersection J) contains a nonsolvable subgroup. A finite
B4-stable chief series of this quotient cannot have only elementary-abelian
factors. At some stage it has a factor S^t for a nonabelian finite simple S.
The core operation may replace the literal A5 by a subdirect product or a
different simple factor, which is why (F) is stated as an A5 section and the
chief conclusion as S^t. Either conclusion refutes a prosolvability shortcut.

This also explains why Q0 = G9 x PSL(2,8) cannot be a universal chief list:
the new finite quotient is built in the lower free section and need not factor
through Q0. A universal Frattini/Gaschütz assertion would additionally have to
preserve all five A.18 cofaces and the marked onto equations; ordinary finite
group induction does not provide that compatibility.

## 5. Consequences for the first-bad-step proof

The minimal-bad-refinement reduction remains useful, but its output is now
precisely delimited.

* V cannot be reduced to a finite list by the order or Goursat factors of Q0.
  The lower kernel can carry every prime and a nonabelian simple section.
* For p not in {2,3,5}, separate cyclic averaging is available, but the
  actual class in coker(Psi_V) still needs the typed coface cocycle and
  contraction theorem.
* For p in {2,3,5}, the trivial-module calculation above exhibits the local
  norm obstruction, and (E) shows that the corresponding chief types cannot
  be removed using the roof alone.
* For S^t, the nonlinear transported intersection

      {v : (v a_2)^2 = 1} intersection
      {v : (v a_3)^3 = 1} intersection
      {v : (v a_5)^5 = 1}

  must be proved nonempty (or empty for an A witness), together with marked,
  representative-independence, onto, and charming conditions.

The source's isolatedization/cofinality result (Corollary 3.5, used in the
proof of Proposition 3.9) does not repair this: passing from J to a smaller
isolated object preserves containment but need not preserve the chosen p- or
A5-section or a chosen defect. The exact remaining target is:

> A18 chief absorption. For every finite B4-normal K <= M, every first chief
> factor V = H/K, and every marked good-level lift, the actual A.18/coface
> defect is a cocycle and its class is zero in (C), with the corrected lift
> still satisfying all marked, onto, representative, and charming conditions.
> This must remain true after passing to every lower isolated object.

No cited primary result proves this target. Thus the chief route has a
decisive negative result against the proposed prime/type reductions, but it
does not yet supply B4-B.

## 6. Audit status

Established:

* exact typed coface homomorphisms and the five inverse-image kernel formula;
* individual coprime norm surjectivity and the explicit joint-map countermodel;
* the all-prime lower chief construction, conditional only on the roof being
  correctly typed; and
* a nonsolvable lower section and hence a nonabelian chief factor in a finite
  B4-stable quotient.

Refuted:

* p not dividing 30 implies joint correction;
* Q0's order bounds lower chief primes; and
* residual solvability excludes nonabelian chief factors.

Still required: the A18 chief-absorption theorem, including isolated/cofinal
transition and the nonlinear S^t cases.

Status: `CHIEF_TYPE_RESTRICTION_REFUTED; TYPED_ABSORPTION_MISSING; B4-B UNKNOWN`.
