# R07: repaired residual-targeted primal/dual grade-two decision (v474)

Author: Sol / 2026-09-03

Status: versioned repair of v472 under independent Task624. This note proves
an exact result-dependent decision procedure conditional on an independently
accepted fresh grade-two residual and authenticated forward/adjoint operators.
It does not produce that residual, run the procedure, or decide any grade.
No A0, COMMON, compatible cofinal lift, fake, or Ihara claim is made.
`verified=false`.

## 1. Typed decomposition of the actual correction image

Work over `k = F3`. Let

```text
P = k^48384       physical grade-two row space,
L = k^32260       physical lower/auxiliary row space,
V_a = k^36288     one complete source Fourier-character slice.
```

The coordinates of `V_a` retain all six occurrence tags, both Fox
components, all six degree-two monomials, and all 504 PSL positions. For each
character `a`, let `T[a,t] : V_a -> V_a`, in actor order
`t = (x,x^-1,y,y^-1)`, be the exact associated-grade action.

For every one of the exact `44 + 4*8059 = 32280` v451 defects, first prove
that its lower and auxiliary coordinates vanish and then take its v453 direct
character slice `d[a,o] in V_a`. Put

```text
H_a = span { T[a,w](d[a,o]) : every defect o and every actor word w }.
```

If `i_a` injects the character slice into the complete source row and `Agg2`
is the registered degree-two occurrence/PB3/physical aggregation, define the
genuine linear map

```text
B_a = Agg2 composed with i_a : V_a -> P.
```

The lower-zero assertion is a premise for taking the pure-grade slice. It is
not folded into `B_a` as a nonlinear test.

It remains to type the lower-dependent connections. Let `E = k^8059` with
ordered basis `e_i`. The precision-two lift and physical aggregation of the
`i`-th v451 `B1` row define linear maps

```text
ell : E -> L,   ell(e_i) = lower row ell_i,
g   : E -> P,   g(e_i)   = grade companion g_i.
```

Run the fixed lower-first echelon in offer order. If offer `i` reduces with
coefficients `q[i,p]` against earlier accepted lower pivots and is accepted
as pivot `j` with scale `sigma_i`, recursively set

```text
u_j = sigma_i * (e_i - sum_p q[i,p] u_p).
```

The stored normalized lower pivot and companion are exactly `ell(u_j)` and
`g(u_j)`. If offer `i` is dependent below, set

```text
k_i = e_i - sum_p q[i,p] u_p,
c_i = g(k_i).
```

The vectors `k_i` for dependent offers form a basis of `ker(ell)`: each has
coefficient one at its own previously unused offer index, and ordered
elimination expresses every relation by them. Let `Conn` be the finite
ordered list of their physical rows `c_i`. Therefore

```text
span(Conn) = g(ker(ell)).
```

### Proposition 1.1

The Task565 physical grade-two correction image is exactly

```text
M2 = span(Conn) + sum_a B_a(H_a)  <= P.                 (1.1)
```

Proof. The first Task565 physical phase performs the displayed lower-first
elimination on all 8,059 lifted `B1` rows. Its dependent lower offers are
exactly `g(ker(ell))`, including every coefficient and accepted-pivot scale.
The second phase inserts the physical images of all four actor-closed source
spaces `H_a`. Normalization and insertion order change their bases but not
their spans. Conversely, every Task565 physical generator occurs in one of
these two phases. This proves (1.1).

`Conn` is used only for this finite ordered list. It is not the character
group and not an already accepted module artifact.

## 2. Finite dual-orbit criterion and exact word order

For a physical functional `lambda in P*`, define

```text
q[a,empty] = B_a^dual(lambda) = lambda composed with B_a,
T[a,t]^dual(q) = q composed with T[a,t].
```

Let `K_a(lambda)` be the least subspace of `V_a*` containing `q[a,empty]`
and invariant under the four `T[a,t]^dual`.

### Theorem 2.1

The following are equivalent:

```text
lambda(M2) = 0;                                         (2.1)
```

and

```text
lambda(c) = 0 for every c in Conn,
q(d[a,o]) = 0 for every q in K_a(lambda), a, and o.      (2.2)
```

Proof. If (2.1) holds, it kills every connection and every row
`B_a T[a,w] d[a,o]`; pulling the functional back gives (2.2). Conversely,
(2.2) kills every generator in (1.1), hence all of `M2`.

The certificate is finite. Starting at `q[a,empty]`, offer all four adjoint
children of each accepted raw representative to a deterministic echelon
basis. Finish only when its FIFO is empty and every child is dependent. At
most 36,288 dual pivots are accepted for one character. Pair every accepted
raw representative with all 32,280 ordered defects.

Word order is load-bearing. For the stored tuple
`w = (t_1,...,t_m)`, use exactly Task565's convention

```text
T[a,w] = T[a,t_1] ... T[a,t_m],
q[a,w] = B_a^dual(lambda) composed with T[a,w].
```

Right extension is

```text
q[a,w+t] = T[a,t]^dual(q[a,w]).                       (2.3)
```

The same tuple evaluates the primal counterexample

```text
B_a T[a,w] d[a,o].                                    (2.4)
```

An echelon-normalized dual pivot is normally a linear combination of several
raw `q[a,w]`; it must not be labelled by one word. Store separately:

1. the normalized row used for reduction; and
2. an unreduced raw independent representative `q[a,w]` with its exact word,
   used for pairings and child generation.

The raw accepted representatives are still a basis of the same dual orbit.
If an implementation instead tests a normalized combination, the emitted
primal counterexample must be the matching linear combination of all rows
(2.4). Only these two alternatives preserve the nonzero pairing used below.

## 3. Counterexample-guided exact decision

Let `rho2 in P` be an independently accepted fresh residual. Maintain an
authenticated physical echelon span `S <= M2`; it may start empty or with a
generated prefix of `Conn`.

1. Solve exactly, in fixed coordinate order,

   ```text
   lambda(S) = 0,   lambda(rho2) = 1.                (3.1)
   ```

2. If (3.1) is inconsistent, back-substitute the same transcript to express
   `rho2` in `S`, expand every raw origin, independently replay all 48,384
   coordinates, and return MEMBER.
3. Otherwise choose the canonical `lambda`. Stream every connection not yet
   certified. Then, one character at a time, exhaust `K_a(lambda)` and all
   its pairings with the complete ordered defect roster.
4. If every connection and defect test is zero, return NONMEMBER with
   `lambda`, the connection EOF receipt, and four exhausted dual-orbit
   transcripts.
5. At the first nonzero test append the corresponding raw connection or the
   exact primal row (2.4) to `S` and repeat. A batch may append every
   linearly independent violation found during the pass.

### Theorem 3.1

If `r0 = dim(S_initial)`, unlimited exact arithmetic needs at most
`48384-r0+1` separator solves and returns exactly one valid terminal.

Proof. On a failed certificate the current `lambda` kills `S` but not the
new explicit row `g in M2`; hence `g` is independent of `S`, so its dimension
rises strictly. This can happen at most `48384-r0` times. On the following
pass, inconsistency of (3.1) is equivalent to `rho2 in S`, whereas success of
all tests gives by Theorem 2.1 a functional killing `M2` and taking value one
on `rho2`. The two terminals are disjoint and exhaustive.

Any wall, RSS, durable-byte, iteration, dependency, or checker cap instead
returns `UNKNOWN_RESOURCE`. An incomplete orbit or origin scan is never a
NONMEMBER certificate.

## 4. Exact MEMBER ancestry

Every row inserted into `S` carries its full origin.

- A connection carries its lifted-`B1` offer, ordered lower reductions, every
  recursively used lower-pivot scale, and the v451 lift/DAG literal.
- An orbit row carries character, exact defect ID, exact actor word in (2.3),
  and the complete seed/transition defect expression. A combined
  counterexample carries all coefficients and words.
- Physical insertion carries its ordered earlier reductions and normalization
  scale.

At MEMBER, back-substitution expands in the reverse order: physical echelon,
orbit words, complete defects and lifts, then connections through the
lower-first recursion. The checker independently evaluates the resulting
literal instruction tree and compares all 48,384 entries with `rho2`.
Anonymous generated rows or a digest-only span equality are insufficient.

## 5. Structural adjoints, not sampled canaries

The forward and adjoint maps must be generated from, or checked entry by
entry against, the same complete authenticated sparse coordinate maps. In
particular, for every coordinate they establish

```text
<T[a,t]^dual q, v> = <q, T[a,t] v>,
<B_a^dual lambda, v> = <lambda, B_a v>.              (5.1)
```

An independent checker reconstructs the maps from the pinned action,
occurrence and quotient data and checks every permutation, scalar, prefix,
sign, character, tag, component, monomial and PSL index. Full-coupled
canaries remain useful regression tests but do not replace this structural
proof.

No row oracle may secretly build a Task565 character block or the full
physical module. Charged primitive calls are exactly: construct one requested
defect slice, apply one forward or adjoint actor, apply one forward or adjoint
physical map, advance the canonical lower-first connection prefix by one
offer, and perform one exact packed reduction or pairing.

## 6. Result-dependent gain and honest bounds

MEMBER may stop as soon as the generated physical span contains `rho2`.
NONMEMBER may stop with four small transpose orbits even if the primal
closures are large. This is a genuine result-dependent alternative to
materializing all of `M2` first.

There is no uniform speedup. A successful NONMEMBER must reach EOF on all
connections, all four dual closures, and every defect pairing. A maximal one-
character dual closure has at most `1+4*36288 = 145153` offers and requires
up to `32280*36288` defect pairings. Across four characters that is at most
4,685,506,560 pairings in one outer pass. Repeating maximal closures can be
slower than the full primal calculation.

Raw packed ceilings are

```text
physical S basis                  585,252,864 bytes,
one source-character dual basis   329,204,736 bytes,
all 8,059 connection rows          97,481,664 bytes.
```

Producing connections can additionally require the lower basis and companion
stores, with raw maximum 650,393,860 bytes. Only one character dual basis is
resident. These are row-byte counts, not RSS promises; reduction/origin
transcripts need separate caps and must not be Python pair forests.

## 7. Minimal authenticated interface and Task568 boundary

A future implementation needs:

1. the accepted 48,384-trit / 12,096-byte Task623 residual and complete v471
   lower-zero/parent receipt;
2. the complete authenticated v451 grade-one split presentation, including
   actual leads, nonzero normalized rows, prior-only DAGs, scales, all seed
   reductions and four transitions per row;
3. a streaming precision-two lift/defect constructor for the entire roster;
4. all signed action, occurrence crossed-cochain, PB3/PB4, prefix,
   normalized-exponent, character and aggregation data;
5. complete forward/adjoint maps, the sequential connection transducer, and
   packed echelon/pairing primitives; and
6. an independently reconstructed checker plus wall/RSS/transcript caps.

Task565 remains a useful specification of the forward arithmetic, but it is
not a trusted oracle: it has no accepted transpose interface, does not expose
connections independently of completed source blocks, and retains the known
nested-metadata/repeated-decode/shared-floor problems.

Omitting Task565's stored `H2` blocks and final physical module bypasses the
false-rank and forward-DAG holes only for those omitted artifacts. It does not
bypass structural authentication of the upstream grade-one presentation and
lift DAG used to create the defects and connections. The old Task565 MEMBER-
join hole is bypassed only after Task623 independently authenticates `rho2`.
Connection generation may still require all 8,059 ordered lower-prefix
offers, and NONMEMBER always charges the complete successful origin scan.

## 8. Claim boundary

```text
M2 TYPED GENERATOR/ACTION FORM:        PAPER-CLOSED; ACTUAL REPLAY REQUIRED
FINITE DUAL-ORBIT CRITERION:           PAPER-CLOSED
TARGETED EXACT MEMBER/NONMEMBER LOOP:  PAPER-CLOSED
UNIFORM ADVANTAGE OVER FULL CLOSURE:   NOT CLAIMED
ACTUAL TASK623 RHO2:                   NOT YET PRODUCED
ACTUAL GRADE-TWO DECISION:             NOT RUN
REMAINING FIRST RUNG / ORDER 54432:    NOT COMPLETE
A0 / COMMON / COFINAL / FAKE / IHARA: NOT DECLARED
verified:                              false
```

`R07_RHO2_CEGAR_DUAL_DECISION_REPAIR_V474_CANDIDATE`

