# B4 `Out^\sharp_5` / five-point lift audit for the D972 6/158 object

Date: 2026-08-17  
Scope: corrected D972 B4 roof, current six-generator/158-relator object; no
local GAP or heavy computation was run.

## Immediate adjudication

The current receipt proves at most

```text
LOCAL_972_U6_158_NORM_PASS
OUT5_DIRECT_LIFT: UNKNOWN
B4-GLOBAL: UNKNOWN
A/B: NOT DECIDED
```

In particular, the 6/158 identities do **not** currently give a
quasi-special symmetric outer automorphism of `Khat(0,5)`, nor do they give a
finite-quotient automorphism known to lift to one.  No finite empty typed
fiber has been exhibited either, so this is not an A (fake) certificate.

## 1. The exact Harbater--Schneps criterion

Put `G5 = Khat(0,5)` and identify `Khat(0,4)` with `Fhat2` by
`x=x12`, `y=x23`.  Harbater--Schneps define `Out^sharp_5` as the
quasi-special, `S5`-symmetric outer automorphisms: all inertia classes are
sent to a common power `lambda in Zhat^*`, and the outer class commutes with
the marked-point permutations (HS 2000, Introduction and Theorem 4).

For a pair `(lambda,f)`, `f in [Fhat2,Fhat2]` and
`m=(lambda-1)/2`, the four-point action must first be an actual invertible
profinite action

```text
E(x) = x^lambda,
E(y) = f^{-1} y^lambda f,
```

and satisfy the two hexagon conditions (I),(II).  The third condition is the
five-point relation

```text
f(x12,x23) f(x34,x45) f(x51,x12)
  f(x23,x34) f(x45,x51) = 1       in G5.                 (III)
```

HS Proposition 7 says, with (I),(II) already in force, that (III) is
equivalent to the existence of an exact `F5 in Out^sharp_5` extending the
four-point action and commuting with the five-cycle `rho_HS` in the outer
group.  Equivalently, a representative `F5 in Aut^sharp_5` must satisfy

```text
[rho_HS,F5] = inn(f)              in Aut(G5).
```

For an existing `F5`, HS Proposition 5 gives the unique normalized
representative (the paper's `inn` convention is retained):

```text
F5(x12) = x12^lambda
F5(x23) = (inn f(x12,x23)^(-1)) x23^lambda
F5(x34) = (inn f(x45,x34))      x34^lambda
F5(x45) = x45^lambda
F5(x51) = (inn (f(x45,x51) f(x12,x23))^(-1)) x51^lambda.
```

Thus HS supplies a lift **after an element of `Out^sharp_5` is already
given**.  It does not say that an arbitrary automorphism of a finite quotient,
or a word satisfying one finite norm relation, lifts to `G5`.

## 2. What the current 6/158 receipt actually says

The current construction is

```text
U_M = F(X12,X13,X14,X23,X24,X34) / <<R1,...,R158>>,
j(x)=X12, j(y)=X23,
D_U(f) = rho_U^4(jf) rho_U^3(jf) rho_U^2(jf) rho_U(jf) jf.
```

The 972-row receipt says `D_U(f_r)=1_U` for each retained finite row (subject
to the source/digest gates).  This is the statement

```text
D(f_r) in L_M,
```

for one finite normal-closure quotient.  It is not the statement

```text
there exists (lambdahat,fhat) with red_M(fhat)=f_r,
E_lambdahat,fhat in Aut(Fhat2),
(I),(II),(III), and an F5 satisfying the five formulas above.
```

The distinction is present even after granting every syntactic 6/158 gate:
for a finer typed core `K <= M`, `L_K <= L_M` and the forced map is
`U_K=G5/L_K -> U_M=G5/L_M`.  Therefore `D in L_M` can hold while
`D notin L_K`; the quotient arrow goes in the opposite direction from a
lift.  This is the precise obstruction recorded in
`sol/luna_reply_152_uoc_terminal.md:40-62,161-192`.

The finite-quotient automorphism condition is strictly stronger than the
current norm check.  At a finite target `U_K` one must construct a map on all
six `Xij`, verify every defining relator, prove it is bijective (not merely an
endomorphism), verify the common inertia power and the marked `S5` symmetry,
and verify the five coface restrictions and the `rho` commutator.  Even that
finite `Aut^sharp_5(U_K)` element needs compatible lifts at every finer core;
the reduction map

```text
Out^sharp_5(G5) -> Aut^sharp_5(U_K)
```

is not known to be surjective merely from the 158 relators.

## 3. `rho` and the five cofaces are not yet the same typed data

There are three maps which must not be conflated:

1. `rho_HS` is the order-five automorphism of the exact profinite group,
   `rho_HS(xij)=x_{i+3,j+3}` (indices modulo 5).
2. The D972 artifact has a finite word dictionary (reported as
   `rhoImages=[x45,X14,X24,x15,x25,X12]`) and a finite `rho^5`/relator check.
   This is an action on the presented finite object, not yet a proof that it
   is the image of `rho_HS` under a marked quotient map.
3. The B4 pentagon uses the five A.18 coface maps.  Its raw defect is

   ```text
   D_B4(f) =
   (phi_{1,2,34}(f) phi_{12,3,4}(f))^(-1)
   phi_{234}(f) phi_{1,23,4}(f) phi_{123}(f)
   ```

   with the exact A.18 ordering fixed by the source presentation.

The existing finite calculation establishes only a relation between the
second item and a reverse-rho word.  `PENT-FORM'` in
`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:135-179` shows how the
raw A.18 relation reduces to the `Dtilde` word in an exact `K(0,5)` quotient;
on the (I) layer `Dtilde=D`.  That is an equality of finite word predicates,
not an existence theorem for `F5`.  The prior semantic audit correctly keeps
`TYPED_PENTAGON_PROMOTION` missing
(`sol/luna_reply_152_b4_158_pentagon_semantics.md:11-14,23-70,135-169`).

There is also a concrete core/type obstruction.  The deletion kernel
`N0=ker(q_M d_0,...,q_M d_4)` is at most proved PB4-normal.  The required B4
normal core is

```text
N0^(B4) = intersection_{sigma in S4} sigma N0 sigma^(-1),
```

and equality of this core with the source kernel of the 158 rows, together
with finite index and the five coface markings, is not supplied.  A cyclic
five-cycle closure (`rho^5=1`) cannot replace this S4/B4 core gate; see
`sol/luna_reply_152_b4_facecore_math.md:21-47`.  This is an exact finite
**input-type obstruction** to invoking `Out^sharp_5`, not evidence that the
row is fake.

## 4. What would be an exact finite obstruction

After the B4 core and source map are fixed, define for each row `r` and each
finite typed core `K <= M`

```text
X_r(K) = { a in Aut^sharp_5(U_K) :
           a has the marked row r, all five coface restrictions, and
           [rho_K,a]=inn(f_r) }.
```

An independently enumerated `X_r(K)=empty` is an exact finite non-lift
certificate (and becomes an A-side/fake witness only after the row's outside
and arithmetic labels are independently typed).  A nonidentity `Dtilde` in a
typed quotient is the equivalent defect route.  Current artifacts do not
enumerate `X_r(K)` and do not contain an empty fiber; resource exhaustion or
all-pass at `U_M` is only `UNKNOWN`.

Conversely, nonempty finite fibers at isolated levels still do not suffice:
one needs compatible transition fibers (or a direct profinite pair).  The
2008 paper's Corollary 3.13 requires survival in every finite-index normal
B4 refinement; the isolated cofinality result only permits restricting that
universal quantifier after the typed hypotheses are proved.  The current
6/158 ledger proves neither cofinal fiber-surjectivity nor a compatible branch
(`sol/luna_reply_152_uoc_terminal.md:75-95,113-159`).

## Final decision and terminal recipe

The strongest sound label for the present 972 identities is
`LOCAL_972_U6_158_NORM_PASS`.  They do not produce a genuine B4 outside
element and do not prove A.  To obtain B, either supply one direct profinite
`(lambdahat,fhat)` satisfying (I)--(III) and the HS five-point lift with an
independently verified outside arithmetic marking, or prove a compatible
nonempty `X_r(K)` branch for every isolated cofinal B4 core and all 972 rows.
To obtain A, supply a typed finite core with an independently checked empty
fiber or nonidentity pentagon defect for an outside row.  Until one of those
two quantified statements exists, the correct terminal status remains
`UNKNOWN`, not a 6/158-based A/B decision.
