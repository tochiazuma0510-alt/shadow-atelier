# Luna reply 157co — finite axis/chief selector for the B4-B induction

Date: 2026-08-18  
Role: Luna mathematical/finite audit. No local GAP, Git, GHA, or heavy or
parallel Python was run. No optional producer/checker/workflow was created.

## Verdict

There is an exact, sign-independent two-root selector at the level of one
**supplied typed elementary chief problem**.  If `beta` is the complete
literal obstruction vector and `d_beta` is its orbit length under the chosen
root action, then

```text
characteristic 2, pure-axis root:          succeeds iff 3 does not divide d_beta;
characteristic 3, moving-reflection root:  succeeds iff d_beta is odd.
```

The respective canonical exponents are `2*d_beta` and `3*d_beta`.  Both
statements are equivalences, not only sufficient tests.  Arithmetic
corrections, correction vectors, and all exceptional shorter exponents can
therefore be searched by a finite, fail-closed enumeration described below.

For the authenticated `C2^6` Phase-2b action, the exact row-19 coarse target
has identity operator, so its characteristic-2 choice is `d_beta=1`, `n=2`
for every obstruction vector.  This is the desired 3-prime-free norm at that
coarse PB3 cell.

This does **not** yet prove a typed B4 chief step.  The present `C2^24`
four-deletion object is only an ambient module and its induced PB3 object is
strictly smaller than `M`; there is no frozen full B4/A.18 action or actual
row-19 typed obstruction receipt.  There is likewise no characteristic-3
typed operator/obstruction table.  More importantly, the group-theoretic
input alone cannot force the selector to pass at every isolated refinement;
an explicit `F3` sign-module countermodel is given in §7.  Thus the missing
item is a uniform typed absorption theorem (or equivalent complete typed
stage data for every isolated refinement), not merely another exponent run.

## 1. The six possible index-three actions

Put

```text
V = C9 x C9,       W = A intersect V,       c = e1 modulo W,
X = (V semidirect <h>) x <z>,  |h|=6, |z|=2.
```

The accepted field package gives `|W|=27`, both coordinate projections
`W -> C9` onto, and `3V <= W`.  Hence, after choosing the marked coordinates,

```text
W+ / 3V = ker(lambda+),  lambda+(r,s)=r+s mod 3,
W- / 3V = ker(lambda-),  lambda-(r,s)=r-s mod 3.
```

In either case `lambda(e1)=1`.  The diagonal `C6` action is inversion modulo
3, so

```text
X/W = (C3 semidirect_{-1} C6) x C2 = S3 x C6.
```

Since `A/W` has order 12 and maps isomorphically onto `C6 x C2`, it is a
complement to `V/W`.  All its phases are represented by

```text
A_t/W = <c^t h, z>,             t in F3.
```

There is no additional `z` twist: a homomorphism from `C2` to `C3` is
trivial.  Thus the two Kummer signs and three complement phases give exactly
six models.  With the distinguished `A_t`-coset called `0`, their degree-3
coset actions can be written

```text
rho_{s,t}(v h^k z^e)(u)
  = (-1)^k u + lambda_s(v) - t*(k mod 2),       u in F3.       (1)
```

The subgroup condition in the odd `h` layers is
`lambda_s(v)=t`; in the even layers it is `lambda_s(v)=0`.

Consequently:

* `e1` acts as `u -> u+1`, a 3-cycle.  It is outside `A` for both signs and
  all twists.  Its `n`-th power remains outside exactly when `3` does not
  divide `n`.
* If `a in A` lies above either cyclotomic generator (`h`-exponent 1 or 5),
  then `rho(a)` is the reflection fixing `0`.  In the convention of (1),
  `a*e1` is the different reflection `u -> -u-1`; `e1*a` is `u -> -u+1`.
  Either product moves `0`, hence is outside `A`, and every odd power remains
  the same moving reflection while every even power lies in the stabilizer.

This proves the requested coset types without choosing the Kummer sign, the
complement phase, or a 324-row arithmetic membership table.  For a complete
finite enumeration there are 324 arithmetic elements in total.  The subset
above a cyclotomic generator has

```text
2 choices of generator exponent * 2 choices of z * |W| = 108
```

elements; for one fixed generator and one fixed `z` coordinate there are 27.

## 2. Exact elementary-chief selector

Let `Q` be an elementary abelian chief factor of characteristic `p`.  The
input must be the **complete typed** correction problem, not a projection to
one Magnus or Burau residual.  For a chosen arithmetic correction and root
`y`, let

```text
T_y     = its action on the complete obstruction quotient,
beta_y  = the complete literal obstruction class after all common
          correction/gauge identifications,
S_n(T)  = I + T + ... + T^(n-1).
```

For `beta_y != 0`, define

```text
d_beta = min { d>0 : T_y^d beta_y = beta_y }.
```

For `beta_y=0`, take `d_beta=1`.  Equivalently one may compute the cyclic
minimal polynomial `mu_{T,beta}`; the exact norm test is

```text
S_n(T) beta = 0  iff  mu_{T,beta}(x) divides 1+x+...+x^(n-1).   (2)
```

The finite period is `p*ord(T_y)`.  Including the outside condition, it is
enough to enumerate

```text
1 <= n <= lcm(p*ord(T_y), 3)  for the pure 3-cycle root,
1 <= n <= lcm(p*ord(T_y), 2)  for the moving-reflection root.  (3)
```

The two promised exact specializations follow from one calculation.  If
`S_n(T) beta=0`, then

```text
(T-I) S_n(T) beta = (T^n-I) beta = 0,
```

so `d_beta` divides `n`.  Conversely,

```text
S_{p*d_beta}(T) beta
  = p * S_{d_beta}(T) beta = 0                           (4)
```

in characteristic `p`.

### Characteristic 2

Use the pure-axis root.  An annihilating power which stays outside exists
if and only if `3` does not divide `d_beta`.  Necessity follows from
`d_beta | n` and `3 not dividing n`; sufficiency is the explicit choice

```text
n = 2*d_beta.
```

This is the exact “3-prime-free annihilator” test.  If it fails, the selector
does not guess: it also enumerates the 108 arithmetic-twisted roots and all
odd exponents in (3).  A shorter odd norm such as `S_3=0` can rescue a
specific moving-reflection root, but the action and obstruction must be
recomputed after the arithmetic twist.

### Characteristic 3

Use an arithmetic-twisted moving reflection.  An annihilating odd power
exists if and only if `d_beta` is odd.  Necessity again follows from
`d_beta | n`; sufficiency is

```text
n = 3*d_beta,
```

which is both odd and 3-divisible.  Thus the moving-reflection construction
does exactly remove the old conflict “a characteristic-3 universal norm is
divisible by 3, so a pure 3-cycle falls back into A.”  It does not assert
that the actual `d_beta` is odd; that is a finite operator/obstruction gate.

The same enumeration handles other characteristics.  Formulae (2)--(3),
rather than a blanket `p*ord(T)` slogan, decide whether either root type has
a compatible shorter power.

### Correction vectors

At a linear stage, enumerate every vector in the actual finite chief
correction torsor (or every element of a canonically certified gauge
quotient).  For each tuple `(arithmetic correction, root, n, correction)`:

1. compute the full literal residual, not separate relation projections;
2. solve the common correction equation and all syzygies;
3. reconstruct the marked candidate in the finite PB3/PB4 quotients; and
4. run the direct typed replay in §4.

Equation (2) is a lossless pruning rule only when the supplied complex proves
that zero class is equivalent to one common correction.  Otherwise direct
enumeration and replay, not the norm flag, is the acceptance criterion.

## 3. Exact `C2^6` data and the row-19 boundary

The authenticated Phase-2b profile contains 54 distinct operators and 432
settled source rows, eight source rows per operator.  Its exact table is:

| minimal polynomial over F2 | operator order | least operator-wide `n` | operators | rows | pure-axis outside at that `n` | moving-reflection outside at that `n` |
|---|---:|---:|---:|---:|---|---|
| `x+1` (integer 3) | 1 | 2 | 1 | 8 | yes | no |
| `x^2+1` (5) | 2 | 4 | 9 | 72 | yes | no |
| `x^2+x+1` (7) | 3 | 3 | 2 | 16 | no | yes |
| `x^3+1` (9) | 3 | 6 | 6 | 48 | no | no |
| `x^6+1` (65) | 6 | 12 | 18 | 144 | no | no |
| `x^6+x^3+1` (73) | 9 | 9 | 18 | 144 | no | yes |

The last two columns are only the coset compatibility of the displayed
exponent.  A twisted root has a new operator and a new obstruction, so one
must not transfer a “yes” from one column without recomputation.

The canonical target is zero-based row 18 / one-based row 19:

```text
[0, [[2,0],[7,0],[0,0]], [1,2,3,4,5,6,7,8,9]]
```

and its frozen q5 word is

```text
[-2,-2,-1,-1,2,2,1,-2,-1,-1,2,1,1,-2,1,1,1,1,2,1,-2,-2,1,1].
```

Under the independently synchronized Phase-2b map this row has coarse key
`(m,pindex)=(0,0)`.  The source list contains `(m,findex)=(0,0)`, where both
the exponent and conjugator are the identity choice, and all eight E-lifts
over this target induce the same operator.  That operator is `I_6`, hence

```text
mu_T=x+1,  d_beta=1 for every beta,  S_2(I_6)=0,
e1^2 is still a nontrivial 3-cycle modulo A.
```

Thus the first coarse characteristic-2 norm is unambiguously `n=2`; no
arithmetic correction is needed.

The exact bindings are:

```text
Phase-2b producer receipt:
  648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9
Phase-2b independent-check receipt:
  90db0fc500eb44bd905059d7a00ebdf4920c8c9890ed151d773141456fd059bb
operator-profile canonical digest:
  898c4f1332ecd2e59eaada9113b393f58ae2ecd9457364ec968b86f07e24c88f
D972 word artifact:
  564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
D972 target-key digest:
  9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
D972 tuple digest:
  32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
```

This binding is exact but coarse: one Phase-2b key corresponds to 18 D972
rows after the paired `m+9` convention, and the `C2^6` receipt does not see
the remaining K9 coordinate.  It therefore proves the operator profile, not
an actual B4 `ML(K)` lift of row 19.

For `C2^24`, the currently supported statement is only

```text
C_P/C_E is isomorphic to (C2^6)^4 = C2^24
```

as an ambient four-deletion module.  There is no frozen production receipt
containing the full marked B4 Artin action, a literal A.18 comparison, and
the row-19 obstruction.  Moreover the exact primary typing is

```text
M^[4] = intersection over the five cofaces and four deletions < M;
```

the central element `c` is an explicit strictness witness.  Hence the
canonical 972-element `M` roof is not the induced roof of the present
four-deletion cell.  A formal diagonal `I_6^4=I_24` calculation would again
give `n=2`, but promoting it to a typed first B4 stage would be circular.

There is no corresponding authenticated characteristic-3 operator and
complete obstruction table.  The exact finite question for each proposed
arithmetic-twisted root is simply whether its measured `d_beta` is odd; the
group action proves that a positive answer gives the odd 3-divisible
annihilator `3*d_beta`, but it does not supply that answer.

## 4. Complete finite enumeration and acceptance contract

A stage receipt must freeze the following finite data without lossy labels:

```text
stage:
  exact isolated K <= H <= M manifests, inclusion maps, ordinary indices,
  finite PB3/PB4 quotient multiplication and canonical representatives
roof:
  X multiplication, the 972 canonical keys, row-19 key/word, reduction maps
arithmetic_models:
  both lambda signs, all three complement twists, all 324 A coordinates,
  the 108 cyclotomic-generator corrections, and their actual typed preimages
chief:
  factor multiplication; for an elementary factor, marked bases, full T,
  beta, correction/gauge maps and syzygies; for S^t, ordered group tables
cofaces:
  all five raw A.18 maps with their source/target relator images and digests
candidates:
  arithmetic correction, root side/order, exponent, correction vector or
  ordered nonlinear correction tuple, and canonical reconstructed (m,f)
```

For each elementary candidate the producer enumerates the finite sets in
lexicographic canonical order:

```text
sign in {+,-}; twist in F3;
a in {1} or in the 108-element cyclotomic arithmetic set;
every actual source representative over the chosen roof;
1 <= n <= the bound (3);
every chief correction vector and every required representative witness.
```

The final gate must directly replay, in the declared multiplication order:

1. both PB3 hexagons and their source/target relation ideals;
2. the literal five-factor A.18 pentagon using all five independently
   reconstructed cofaces — never a reverse-rho norm surrogate;
3. every coface well-definedness and relation-syzygy condition;
4. exact marking, the heart and charming conditions, and onto-ness of the
   induced source maps;
5. representative independence for every quotient operation;
6. the canonical reductions `ML(K)->ML(H)->ML(M)` and their composition;
7. the outside test in all six `(sign,twist)` models; and
8. lossless deduplication of the resulting roof values.

Acceptance is the reconstructed pair in the finite definition of `ML(K)`
after all eight gates pass.  A zero Magnus/Burau vector, a norm-zero flag, an
element of a necessary residual kernel, or an ambient `C2^24` vector is never
an accepted witness.  An independent checker must reconstruct the five
cofaces, group operations, action, obstruction, candidates, and every gate;
it must not import producer helpers or trust producer booleans.

One accepted outside witness is already stronger than the 325 count:
`A <= I_K`, subgroup closure, and `[X:A]=3` imply `I_K=X`.  If the legacy 325
receipt is desired, the arithmetic subgroup together with that outside
witness supplies at least 325 distinct roof values, but the checker should
use the one-outside implication directly.

## 5. Nonabelian chief factors

For a factor `S^t` there is no additive norm and no legitimate expression
`S_n(T) beta`.  The complete finite selector is instead:

1. enumerate every actual element in the finite root fibre and every actual
   arithmetic correction in the fixed canonical order;
2. enumerate the exponent modulo the actual finite order of the corrected
   root (or the certified exponent of the finite extension);
3. enumerate every ordered correction tuple in `S^t`, retaining the declared
   coordinate and multiplication order;
4. multiply the candidate in the actual finite extension, reconstruct its
   marked `(m,f)`, and run the eight direct gates of §4; and
5. choose the lexicographically first full pass, otherwise return a complete
   finite no-pass table.

This is exhaustive for a supplied finite stage and does not pretend that a
centerless factor has a linear transfer/norm.  A positive output is an actual
typed lift certificate; a negative output is only failure at that named
stage unless accompanied by the independently checked exhaustive tables.

## 6. Uniform directed-system lemma

The primary facts used here are the already audited statements in
2008.00066: isolated objects are cofinal and closed under finite
intersections (Corollary 3.5 and Proposition 3.6), the maps
`ML_{K,H}` are homomorphisms and compose (Proposition 3.7), the inverse limit
over the full isolated system is the ordinary profinite object (Theorem
3.8), and the arithmetic maps and genuineness criterion are compatible
(Proposition 3.11 and Corollary 3.13).

The exact uniform lemma is:

> For every isolated `K <= M`, if the selector produces one actual
> `z_K in ML(K)` whose image in `X=ML(M)` is outside `A`, then
> `im(ML_{K,M})=X`.  Consequently every fixed `x in X` has a nonempty finite
> fibre at every isolated `K`.  For a finite collection `K_1,...,K_r`, apply
> the same assertion to the isolated intersection
> `J=K_1 intersect ... intersect K_r`; reduction from one lift at `J`
> supplies a compatible point over that entire finite diagram.  The finite
> fibres therefore have the finite-intersection property.  Compactness gives
> a point in their full inverse limit, and Theorem 3.8/Corollary 3.13 makes
> `x` genuine.

This directed finite-intersection formulation avoids selecting or proving
cofinality of one special global chain.  It does **not** remove the universal
quantifier: the selector must pass at every isolated intersection below `M`,
with the actual Proposition-3.7 maps and prefix-stable typed gates.

## 7. Why the present data do not prove the uniform selector

The six coset models and the order data alone cannot force one of the two
norm tests to succeed.  A concrete abstract countermodel is the sign module

```text
O = F3,    a 3-cycle acts as +1,    every reflection acts as -1,
beta = 1, correction map = 0.
```

It is an honest `S3` module compatible with the quotient action in §1.  For
the pure-axis root, every outside exponent has `3 not dividing n`, but

```text
S_n(+1) beta = n != 0 in F3.
```

For a moving reflection, every outside exponent is odd, but

```text
S_n(-1) beta = 1 != 0 for every odd n.
```

Thus neither root has an outside annihilating power.  Allowing all complement
twists does not help because every reflection has the same sign action.  This
does not assert that the actual B4 obstruction is the sign module; it proves
that the accepted roof structure and coset action do not by themselves imply
the desired uniform absorption theorem.

The minimal missing theorem/data are therefore precise:

1. a correctly typed first B4 chief cell for the canonical roof, including
   the full B4 action, complete literal A.18 obstruction/correction complex,
   and row-19 reduction (the current four-deletion `M^[4] < M` cell is not
   it); and
2. for every later isolated chief refinement, either a theorem excluding the
   countermodel obstruction and proving one selector branch passes, or the
   corresponding complete finite stage receipt and a uniform extension
   theorem covering the full isolated directed system.

A finite run on the coarse `C2^6` cell can confirm its already favorable
`n=2` norm, but cannot decide these two missing assertions.  For that reason
the three optional implementation files were deliberately not created: with
the present inputs their positive output would certify only a necessary
ambient/coarse calculation, not an actual typed `ML(K)` lift and not B4-B.

AXIS_CHIEF_SELECTOR_BLOCKED
