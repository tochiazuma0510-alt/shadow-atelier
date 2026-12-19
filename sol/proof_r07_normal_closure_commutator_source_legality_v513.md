# R07 normal-closure commutator source legality v513

Author: root Sol / 2026-09-04

Status: paper corollary of v511 for the direct nested-kernel route. It closes
the accumulated-kernel and normalized-exponent legality of the literal
commutator trees used by v398. It does not prove their eleven-occurrence
physical image, filtered depth increase, the actual value right lift, full
`PHYSICAL-JET-SATURATION`, a compatible lift, fake, or Ihara.
`verified=false`.

## 1. The source-relative domain

At one accumulated level write

\[
 \Psi_n:F(x,y)\twoheadrightarrow H_n,
 \qquad U_n=\ker\Psi_n.                                  \tag{1.1}
\]

Let \(\mathcal R_n\) be a complete finite relator roster for this marked
quotient, so

\[
 \langle\!\langle\mathcal R_n\rangle\!\rangle_F=U_n.    \tag{1.2}
\]

Use the word-bearing syntax of v511: relator leaves, arbitrary actor words,
conjugation, ordered product and inverse. Its compiler \(m_n\) is literal,
not a coefficient-level section. V511 proves

\[
 m_n(\operatorname{Syn}(\mathcal R_n))\subseteq U_n.     \tag{1.3}
\]

At a finer joint image

\[
 H_{n+1}\mathop{\twoheadrightarrow}^{\pi_{n+1,n}}H_n,
 \qquad \Psi_n=\pi_{n+1,n}\Psi_{n+1},                   \tag{1.4}
\]

the direct source-relative value domain is

\[
 D^{\rm src}_{n+1,n}:=\Psi_{n+1}(U_n)
                     =\ker\pi_{n+1,n}.                  \tag{1.5}
\]

This is v64's complete formation-free one-step domain. Hexagon, pentagon,
PB-boundary and localization equations are conditions on the physical image
of a point in (1.5); they are not extra reasons to reject a literal word from
the source domain.

## 2. Literal commutators need no new source solver

For an actor syntax \(P\) with compiled word \(p\in F\), and a reached
relative syntax \(A\) with compiled word \(a=m_n(A)\in U_n\), define

\[
 \operatorname{Comm}(P,A)
 :=\operatorname{Prod}\bigl(\operatorname{Act}(P,A),A^{-1}\bigr).
                                                               \tag{2.1}
\]

Its compiled word is exactly

\[
 m_n(\operatorname{Comm}(P,A))
 =p a p^{-1}a^{-1}=[p,a].                                \tag{2.2}
\]

### Theorem 2.1 (NORMAL-CLOSURE COMMUTATOR ADMISSION)

For every \(p\in F\) and every reached \(a\in U_n\),

\[
 \boxed{[p,a]\in U_n.}                                  \tag{2.3}
\]

Consequently its finer value is automatically relative:

\[
 \boxed{\Psi_{n+1}([p,a])\in D^{\rm src}_{n+1,n}.}       \tag{2.4}
\]

Moreover (2.1), including its exact actor path and noncommutative order, is a
word-bearing certificate of both assertions.

#### Proof

The kernel \(U_n\) is normal. Hence \(pap^{-1}\in U_n\), while
\(a^{-1}\in U_n\); subgroup closure gives (2.3). Applying (1.4) gives

\[
 \pi_{n+1,n}\Psi_{n+1}([p,a])=\Psi_n([p,a])=1,
\]

which is (2.4). Formula (2.1) is already a legal v511 syntax tree, so it is
the requested ancestry rather than an existence-only proof. \(\square\)

No actor membership hypothesis is needed: \(p\) may be any recorded moving
prefix. Thus actor words must be authenticated, but they do not have to be
separately reduced into \(U_n\).

### Corollary 2.2 (NORMALIZED EXPONENT)

Let

\[
 \bar\epsilon:F(x,y)\longrightarrow\mathbf F_3^2        \tag{2.5}
\]

be the normalized exponent map. Then

\[
 \boxed{\bar\epsilon([p,a])=0}                           \tag{2.6}
\]

for every \(p,a\). Hence every literal commutator in Theorem 2.1 lies in
\(U_n\cap\ker\bar\epsilon\), even before a normalized condition on \(a\)
is used.

#### Proof

The target of \(\bar\epsilon\) is abelian, so every group commutator maps to
zero. Equivalently, the exponent contributions of \(p,a,p^{-1},a^{-1}\)
cancel in the literal order (2.2). \(\square\)

Products, inverses and conjugates of already zero-normalized relative words
remain zero-normalized and relative. Therefore every finite tree generated
from the admitted commutators by those operations has the same source
legality. Coefficient two over \(\mathbf F_3\) is represented by literal
inverse, not scalar metadata detached from the word.

## 3. Naturality through all registered refinements

Let a compatible actor/correction pair be represented by the same syntax at
two adjacent levels. Evaluation and reduction preserve multiplication and
inverse, so

\[
 r^D_n\,\operatorname{ev}_{n+1}(\operatorname{Comm}(P,A))
 =\operatorname{ev}_n(\operatorname{Comm}(P,A)).          \tag{3.1}
\]

The proof is the one-node structural induction in v395, now with source
membership supplied by Theorem 2.1. Iterating it gives a single compatible
literal commutator history whenever \(P\) and \(A\) have compatible recorded
histories. There is no stagewise choice and no physical-to-P1 inverse join in
this construction.

This statement concerns source ancestry. Each of the eleven occurrences must
still evaluate the same tree with its own actor map and moving prefix. Equation
(3.1) does not identify those semilinear actions.

## 4. Effect on commutator subtraction

V398 starts from a literal path-bearing map \(c\) and the exact physical
identity

\[
 Bc=V+K,                                                  \tag{4.1}
\]

where \(V\) is the transported \((p-1)\delta(a)\) value part and \(K\) is
the complete connection part. It then assumes an actual same-operator value
preimage \(d_V\) satisfying

\[
 Bd_V=V.                                                  \tag{4.2}
\]

For the direct accumulated-kernel route, Theorem 2.1 and Corollary 2.2 close
the source half of the literal commutator hypothesis:

\[
 c(P,A)\in U_n\cap\ker\bar\epsilon.                      \tag{4.3}
\]

If the value preimage in (4.2) is itself returned with relative,
zero-normalized word ancestry, then subgroup closure gives

\[
 d_K:=c(P,A)d_V^{-1}\in U_n\cap\ker\bar\epsilon,          \tag{4.4}
\]

and v398's additive relative-layer notation reads

\[
 \boxed{B d_K=K.}                                        \tag{4.5}
\]

Thus there is no separate source-membership search for the connection
preimage. The same commutator tree minus the actual value preimage is already
its literal relative ancestry.

The load-bearing open premise is still (4.2) through the **same** complete
eleven-occurrence operator \(B\). A pure dihedral endpoint section does not
supply it. Nor does (4.3) prove PB/hexagon/localization equations; those are
checked when (4.1)--(4.2) are physically replayed.

## 5. What this removes from A4 and what remains

For the actual Task601 update, v511 has already placed every selected
correction tree in the current accumulated kernel. Theorem 2.1 now places
every actor-commutator of those trees in the same kernel and Corollary 2.2
gives normalized exponent zero. Hence the A4/physical-jet finite task need
not enumerate a new broad source closure merely to admit these commutators.

The reduced finite gate is:

1. replay the one actual literal commutator tree in all eleven occurrences;
2. replay (4.1), including both value and connection terms;
3. return a word-bearing actual \(B\)-preimage of the value part (4.2);
4. replay the subtraction (4.4)--(4.5); and
5. check the physical side, boundary, localization and reduction gates.

For v504, this closes only source-relative and normalized-exponent admission
of the commutator constructor. The proposition still needs the filtered
depth-raising assertion and physical image membership for each registered
remainder constructor. Those cannot be inferred from normality alone.

```text
TASK601 RELATIVE SOURCE WORDS:                         PAPER-CLOSED BY v511
ACTOR-COMMUTATOR ACCUMULATED-KERNEL LEGALITY:         PAPER-CLOSED BY (2.3)
ACTOR-COMMUTATOR NORMALIZED EXPONENT ZERO:             PAPER-CLOSED BY (2.6)
COMPATIBLE SOURCE ANCESTRY UNDER REDUCTION:            PAPER-CLOSED BY (3.1)
CONNECTION SOURCE PREIMAGE AFTER ACTUAL VALUE LIFT:    PAPER-CLOSED BY (4.4)
ELEVEN-OCCURRENCE Bc=V+K REPLAY:                       OPEN ACTUAL
ACTUAL SAME-B VALUE PREIMAGE:                          OPEN
FILTERED DEPTH / PHYSICAL-JET SATURATION:              OPEN
COMPATIBLE R07 LIFT / FAKE / IHARA:                    NOT CLAIMED
verified=false
```

`R07_NORMAL_CLOSURE_COMMUTATOR_SOURCE_LEGALITY_V513`
