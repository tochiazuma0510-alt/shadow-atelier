# Luna task 161 v3 — canonical-order correction and literal commutator normalization

Author: Sol / 2026-08-25

This is a versioned semantic correction to
`sol/luna_task_161_r07_exact_residual_class4.md` and
`sol/luna_task_161_r07_exact_residual_class4_v2.md`.  Read all three files,
but where they conflict, this v3 is authoritative.  Also read
`sol/proof_r07_constant_core_relative_lift_v5.md` and
`sol/proof_r07_cofinal_branch_attempt_v6.md` in full.  Do not use v4 of the
constant-core proof as a mathematical source.

Reply remains:

```text
sol/luna_reply_161_r07_exact_residual_class4.md
```

## 1. Canonical formula correction

Replace task v1 §3 by the Week-1 canonical formulas

```text
H10(f)   = f * theta(f)
H11_m(f) = tau^2(g) * tau(g) * g
g        = y^m * f

theta(x)=y, theta(y)=x
tau(x)=y, tau(y)=y^-1*x^-1
```

The old formulas

```text
theta(f)*f
g*tau(g)*tau^2(g)
g=f*y^m
```

must be retained as registered mutants and must not be used as the producer
definition.  The full original equations (3.3) and (3.4) from the canonical
definition must be replayed independently as an arbiter; agreement with only
the simplified implementation is insufficient.

## 2. Normalize the R07 representative before computing lift residuals

The immutable raw word and its SHA remain an input/replay control.  Its signed
word is

```text
[1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-1,-1,2,-1,-1,
 -2,-1,-1,-2,-1,-1,2,-1,1,2,1,1,-2,1,-1,-2,-1,-1,2,-1]
```

and its required abelianization check is

```text
(-8,-4)
```

Therefore do not use that BFS word as though it were literally in
`[F2,F2]`.  First evaluate `chi07` in all three marked factors.  The paper
audit gives

```text
chi07 marked class = (G36 [[4,0],[32,0],[0,0]], PSL Y, C3 0)
Y = [2,6,7,5,8,4,1,9,3]
```

whereas R07 has identity PSL component.  Independently replay this equality;
a mismatch is fail-closed.  Then construct an explicit freely reduced word

```text
ftilde07 in [F2,F2]
```

whose image is exactly the same R07 element in every marked factor of K2.
The receipt's finite `charming_commutator` gate proves existence, not a choice
of preimage.  The output certificate must contain:

1. the lossless signed word, length, SHA-256, and abelianization `(0,0)`;
2. an explicit commutator decomposition or an independently checked derived-
   subgroup certificate in the free group;
3. exact equality of `ftilde07` and the raw R07 class in every marked K2
   factor, including the full G36, PSL(2,8), and C3 coordinates;
4. destructive controls changing one marked coordinate, source order,
   generator convention, and commutator convention.

Use the following pinned constructive route rather than an unbounded free-word
search.  The ordinary preregistration gives G36-kernel words

```text
k1 = [-1, 2,-1,-1,-2,-1]
k2 = [-1,-2,-1,-1, 2,-1]
```

with residual images

```text
k1 -> ([5,1,4,8,7,6,3,2,9], 1) in PSL(2,8) x C3
k2 -> ([1,9,6,3,4,2,5,8,7], 1) in PSL(2,8) x C3
closure order = 1512 = 504*3
```

Enumerate the 504 PSL elements by right-Cayley BFS with step order
`k1,k1^-1,k2,k2^-1`; enumerate ordered pairs by their BFS indices.  Find the
lexicographically first pair of lifted words `R,S` satisfying

```text
[image(R),image(S)] = Y^-1 in PSL(2,8).
```

Set

```text
v        = [R,S]
ftilde07 = chi07 * v
utilde07 = v.
```

Certify `v` has G36 identity, PSL `Y^-1`, C3 zero, and literal free
abelianization zero.  The checker must reconstruct the Cayley words and
commutator pair from the immutable marked maps, not import the producer's
table.  A full 504-by-504 exhaustive check also supplies a finite proof of the
needed single-commutator assertion without importing a general Ore-theorem
implementation.

Also freely reduce `chi07^-1*ftilde07` and require exact equality with `v`;
certify both `utilde07 in [F2,F2]` and identity of its G36 dihedral image.
Keep the v1 decomposition using the raw word only as a historical replay
control; all constructive lambda-one residuals use `ftilde07`.

## 3. Exact residual bundle

For each of `chi07`, `utilde07`, and `ftilde07`, compute in the literal orders
of §1:

1. both exact freely reduced B3 residual words;
2. the same residuals from the unsimplified canonical (3.3),(3.4) equations;
3. the exact ordered five-coface PB4 pentagon residual from v1 §4;
4. the first nonzero lower-central/Magnus degree through degree 8, with exact
   integer coefficients and reductions modulo 2,3,5,7;
5. a second implementation sharing neither the word-substitution helper nor
   the Magnus/coface helper.

The paper calibration that must be observed is

```text
chi07 = [[x,y],x^-1*y^-1]
chi07 in gamma_3
degree_4(log chi07) = 0
H10(chi07) in gamma_5
H11_0(chi07) in gamma_5
```

These are calibration assertions, not permission to overwrite a disagreeing
result.  A disagreement is a fail-closed convention incident.  In particular,
do not use the false shortcut that the canonical H11 product telescopes.

## 4. One-step correction audit

Independently replay the exact identities, with `a^g=g^-1*a*g`,

```text
H10(f*w)
 = H10(f) * w^theta(f) * theta(w)

H11_0(f*w)
 = H11_0(f)
   * tau^2(w)^(tau(f)*f)
   * tau(w)^f
   * w
```

using random finite noncommutative controls as well as free reduction.  Export
the actual induced maps on the first elementary abelian chief factor.  Stack
both hexagon rows and the canonical ordered pentagon row into one affine
system in the same correction variable.  Do not solve or report the rows
independently as if their witnesses could differ.

## 5. First informative target, not a presupposed class-4 target

The task filename is historical.  Determine rather than assume the first
degree at which the **normalized complete R07 residual bundle** is nonzero.

1. Class 4 is first used as a calibration window.  The two core hexagon rows
   are expected to vanish there by the paper proof.
2. Replay the canonical ordered pentagon exactly.  Do not promote the existing
   p=7 class-4 observation across conventions or primes.
3. If every class-4 residual is zero, continue to class 5 and then upward; do
   not terminate with `CLASS4_TARGET_READY` merely because class 4 was tested.
4. At the first nonzero degree, construct the smallest exact typed B4-normal
   isolated window detecting it, or return the exact missing typing datum.
5. Materialize the complete R07 fibre required by task v1 §5, including all
   `s` and all correction classes.  Separately report the normalized
   constant-core subfibre
   ```text
   s=0,
   correction in K2_F2 intersect [F2,F2],
   utilde07*correction in K^(Q)_F2.
   ```
6. One representative, a bounded search, or separate per-relation solutions
   do not replace the full joint fibre.

## 6. C-13 bridge fields

Record the exact reduction key of every candidate and compare it, without
identifying types by name alone, to the frozen C-13 fixed-base key:

```text
m=0
exponent=2
G9=[[4,0],[5,0],[0,0]]
PSL identity
C3=0
historical roof row 37 one-based = row 36 zero-based
```

If the keys agree, this is only a pin.  To use C-13 as a negative certificate,
the reply must separately establish or list as missing:

1. an exact typed B4-normal window below K2;
2. equality of the relevant canonical coface residual with frozen
   `target6 = hexagon_1_coface_0`;
3. a sound map sending every legal typed R07 correction into the C-13
   over-approximating correction span and every boundary into full `im D2`.

Completeness is not required for this NO-direction implication, but soundness
and exact target identification are.  Without them, report `BRIDGE_OPEN`; do
not call R07 fake from the shared row key.

## 7. Firewall, claims, and terminal

All immutable pins, producer/checker separation, full-fibre requirements,
command/runtime/SHA accounting, forbidden promotions, and `verified=false`
requirements of task v1 remain in force.  Add explicit mutant results for the
three old formulas in §1 and for the raw-word-as-commutator error in §2.

Permitted terminals are:

```text
R07_NORMALIZED_REPRESENTATIVE_AND_RESIDUALS_CROSS_CHECKED
R07_FIRST_INFORMATIVE_TYPED_FIBRE_SURVIVES__ONE_WINDOW_ONLY
R07_FIRST_INFORMATIVE_TYPED_FIBRE_EMPTY__ONE_WINDOW_ONLY
R07_C13_TYPED_SOUNDNESS_BRIDGE_KILLS__ONE_WINDOW_ONLY
R07_STOP_NORMALIZATION_TYPING_OR_RESOURCE_EXACT
R07_FAIL_CLOSED_CANONICAL_ORDER_MISMATCH
```

No terminal here means genuine, all-prime, cofinal, 648-wide, or Ihara
counterexample.
