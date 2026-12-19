# R07 relative Sylow-cocycle torus reduction v68

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.
This note closes the group-theoretic **exhaustiveness** gap in the Sylow-3
torus lane, provided that the actual coupled B4 residual has first been
identified with one relative nonabelian cocycle problem.  It does not prove
that identification, and therefore does not yet prove correction-only
totality or the 972 witness.

The new point is the distinction

$$
\text{arbitrary nonabelian search}
\quad\rightsquigarrow\quad
\text{exhaustive Sylow-3 search}
\quad\rightsquigarrow\quad
\text{exact }\mathbf Z/9\text{ linear obstruction}.
\tag{0.1}
$$

V57--v59 established the second lane only as a sufficient solver for the
direct residual equations.  Theorems 1.1 and 2.1 below show that it is
exhaustive for a genuine (relative) crossed-cocycle problem.

## 1. Every nonabelian p-cocycle is Sylow-valued up to gauge

Let a finite $p$-group $P$ act on a finite group $N$, and write

$$
E=N\rtimes P.
\tag{1.1}
$$

Use the left cocycle convention

$$
z(ab)=z(a)\,a(z(b)).
\tag{1.2}
$$

Its graph

$$
P_z=\{(z(a),a):a\in P\}\le E
\tag{1.3}
$$

is a subgroup isomorphic to $P$.  Conjugating the graph by $n\in N$
replaces $z$ by the cohomologous cocycle

$$
z^n(a)=n^{-1}z(a)a(n).
\tag{1.4}
$$

### Theorem 1.1 (SYL-COCYCLE-RED)

There is a $P$-invariant Sylow $p$-subgroup $T\le N$, depending only on
the chosen standard copy of $P\le E$, such that every $z\in Z^1(P,N)$ is
$N$-cohomologous to a cocycle with values in $T$.  Equivalently, the map of
pointed sets

$$
\boxed{H^1(P,T)\longrightarrow H^1(P,N)}
\tag{1.5}
$$

is surjective.

#### Proof

Choose a Sylow $p$-subgroup $R_0\le E$ containing the standard $P$, and put

$$
T=R_0\cap N.
\tag{1.6}
$$

The projection $R_0\to P$ is onto, so $R_0=TP$ and

$$
|T|=|R_0|/|P|=|N|_p.
\tag{1.7}
$$

Thus $T$ is Sylow in $N$, and $P\le R_0$ normalizes it.

For a cocycle $z$, choose a Sylow $p$-subgroup $R_z\le E$ containing its
graph $P_z$.  Sylow conjugacy gives $e\in E$ with $R_z^e=R_0$.  Write
$e=np$ with $n\in N$ and $p\in P$.  Since $p\in P\le R_0$, it normalizes
$R_0$, and hence

$$
R_z^{np}=R_0\quad\Longrightarrow\quad R_z^n=R_0.
\tag{1.8}
$$

Consequently $P_z^n\le R_0=TP$.  Conjugation by $n$ does not change the
projection to $P$, so (1.4) takes values in $T$.  This proves (1.5). $\square$

The theorem says neither that $H^1(P,N)$ is trivial nor that a prescribed
cocycle is already torus-valued.  It says that a fixed Sylow lane contains a
representative of every cohomology class.

## 2. Relative version preserving the arithmetic subgroup

Let now $P$ be abelian, let $H\le P$, and consider the literal relative
cocycles

$$
Z^1(P,H;N)=\{z\in Z^1(P,N):z(h)=1\text{ for all }h\in H\}.
\tag{2.1}
$$

The permitted relative gauges are $n\in C_N(H)$: precisely for these $n$,
(1.4) remains trivial on $H$.  Denote the resulting pointed quotient by
$H^1(P,H;N)$.

If $z$ satisfies (2.1), its graph contains the standard $H$.  Since the graph
is isomorphic to the abelian group $P$, it centralizes $H$.  Therefore

$$
P_z\le C_E(H)=C_N(H)\rtimes P.
\tag{2.2}
$$

### Theorem 2.1 (REL-SYL-COCYCLE-RED)

There is a $P$-invariant Sylow $p$-subgroup $T$ of $C_N(H)$ such that every
literal relative cocycle is $C_N(H)$-cohomologous to a $T$-valued relative
cocycle.  Thus

$$
\boxed{H^1(P,H;T)\longrightarrow H^1(P,H;N)}
\tag{2.3}
$$

is surjective.

#### Proof

Apply Theorem 1.1 inside the semidirect product (2.2), with normal group
$C_N(H)$.  Both the standard $P$ and every $P_z$ lie in this centralizer.
The conjugating element supplied by the proof lies in $C_N(H)$, so it
preserves the literal condition $z|_H=1$. $\square$

This relative clause is load-bearing.  Applying Theorem 1.1 in all of $E$
and using an arbitrary $N$-gauge could destroy the fixed arithmetic
$H$-restriction.

## 3. Specialization to $PSL(2,8)^u$

Put

$$
S=PSL(2,8),\qquad N=S^u,qquad p=3.
\tag{3.1}
$$

A Sylow $3$-subgroup of $S$ is the cyclic nonsplit torus $C_9$; equivalently,
the 28 tori of v59 are the complete Sylow roster.  Hence a Sylow $3$-subgroup
of $N$ is

$$
C_9^u.
\tag{3.2}
$$

Every $3$-subgroup of $N$, in particular the $T\le C_N(H)$ supplied by
Theorem 2.1, is conjugate into (3.2).  It is therefore abelian of exponent at
most nine.  We obtain:

### Corollary 3.1 (PSL-TORUS-EXHAUSTIVE)

Every relative nonabelian $3$-cocycle with coefficients in
$PSL(2,8)^u$ has a relative-gauge representative in a $P$-stable abelian
$3$-group $T\le C_9^u$.  Consequently, after the cocycle typing is known,
the torus lane is exhaustive rather than merely sufficient.

The conclusion is about cocycles modulo gauge.  It does not turn an arbitrary
nonlinear three-residual map into a cocycle.

## 4. Exact cyclic relative obstruction over C9

Take

$$
P=C_9=\langle g\rangle,\qquad H=\langle g^3\rangle\cong C_3.
\tag{4.1}
$$

First let $T=C_9$ additively and let $g$ act by multiplication by $a$.
The $3$-part of $(\mathbf Z/9)^\times$ is

$$
a\in\{1,4,7\},\qquad a^3=1.
\tag{4.2}
$$

A cocycle is determined by $t=z(g)$.  The relative condition is

$$
0=z(g^3)=(1+a+a^2)t.
\tag{4.3}
$$

It already implies the $g^9$ cocycle relation.  Every $u\in T$ is fixed by
$H$ because $a^3=1$, and the relative coboundaries are $(a-1)u$.  Therefore

$$
\boxed{
H^1(C_9,C_3;C_{9,a})
=\frac{\ker(1+a+a^2)}{(a-1)C_9}.}
\tag{4.4}
$$

### Theorem 4.1 (C9-REL-H1)

The three scalar cases are

$$
H^1(C_9,C_3;C_{9,a})\cong
\begin{cases}
C_3,&a=1,\\
0,&a=4,\\
0,&a=7.
\end{cases}
\tag{4.5}
$$

#### Proof

For all three values in (4.2),

$$
1+a+a^2\equiv3\pmod9.
\tag{4.6}
$$

Thus the numerator of (4.4) is $3C_9$.  For $a=1$ the denominator is zero;
for $a=4$ it is $3C_9$; and for $a=7$ it is $6C_9=3C_9$. $\square$

This also gives a literal correction.  Write $t=3k$.  Under the gauge $u$,
the new value is

$$
t+(a-1)u.
\tag{4.7}
$$

It is killed by the canonical residue choices

$$
u\equiv
\begin{cases}
-k\pmod3,&a=4,\\
 k\pmod3,&a=7.
\end{cases}
\tag{4.8}
$$

For $a=1$, gauge does not change the nonzero elements of $3C_9$; the
surviving $C_3$ is a real relative obstruction inside the cocycle model.

More generally, let $T$ be any finite abelian group of exponent at most nine
and let $A$ denote the action of $g$.  Since $T\le C_N(H)$, one has $A^3=1$.
The exact relative group is

$$
\boxed{
H^1(C_9,C_3;T)
=\frac{\ker(I+A+A^2)}{(A-I)T}.}
\tag{4.9}
$$

Thus relative triviality is the finite equality

$$
\ker(I+A+A^2)=(A-I)T,
\tag{4.10}
$$

decidable by Smith reduction on the $C_9$ and $C_3$ invariant factors.
Equation (4.8) is the scalar closed form.  Nontrivial scalar actions are
automatically absorbed; trivial or nonsemisimple generalized $1$-parts are
the only possible survivors of (4.9).

## 5. Exact application contract for the coupled B4 step

Let $H_0/K_0\cong PSL(2,8)^u$ be an active chief layer in a row-9-marked
step.  The preceding theorems apply to that step only after the following
typed comparison has been proved.

### Predicate RC-TYPED

For the fixed prefix and its **single common correction word**, there are
$P=C_9$, $H=C_3$, an action on $N=PSL(2,8)^u$, and a bijection between:

1. the complete admissible correction fibre for the two hexagons and the
   ordered A.18 pentagon residual; and
2. relative gauges killing one cocycle $z\in Z^1(P,H;N)$,

such that reduction, the five cofaces, the row-9 mark, charming, and onto
commute with the bijection.

The word **one** is essential.  Three separately manufactured cocycles for
the two hexagons and pentagon do not imply that one common word kills all
three defects.

### Theorem 5.1 (TYPED-TORUS-CORRECTION)

Assume `RC-TYPED`.  Choose the first Sylow subgroup of $C_N(H)\rtimes P$
containing the standard $P$ in a fixed finite ordering, and put
$T=R_0\cap C_N(H)$.  Then the complete one-step correction problem is
equivalent to the abelian relative class

$$
[z_T]\in H^1(C_9,C_3;T),
\tag{5.1}
$$

where $z_T$ is obtained from $z$ by the Sylow conjugation in Theorem 2.1.
In particular:

1. no solution is lost by passing to the torus lane;
2. vanishing is decided by the exact finite Smith problem (4.9);
3. on scalar action $a=4$ or $7$, (4.8) gives a closed correction;
4. a nonzero class in (4.9), together with `RC-TYPED` and the side-gate
   bijection, is a complete one-step obstruction, not merely a failed lane.

#### Proof

Theorem 2.1 moves every relative class into the fixed $T$ by an allowed
relative gauge.  Corollary 3.1 makes $T$ abelian of exponent at most nine.
Relative correction is precisely triviality of the resulting class, and
(4.9) computes that class without loss.  The final statements follow from
Theorem 4.1 and the assumed typed bijection. $\square$

This theorem upgrades v59's warning.  Without `RC-TYPED`, an empty torus
lane is not a negative result.  With `RC-TYPED`, the same lane, enlarged to
the canonical $T$ and evaluated by (4.9), is complete.

## 6. Effect on the uniform correction-only programme

At any edge satisfying `RC-TYPED` and (4.10), a deterministic correction is
now available:

1. form the cocycle graph;
2. use the first Sylow conjugator in the fixed ordering to obtain $z_T$;
3. use Smith back-substitution, or (4.8), to obtain the first killing gauge;
4. transport it back through the typed bijection to a literal correction
   word; and
5. replay all literal B4 gates.

Call this edge selector $\kappa^{\rm tor}_{n+1}$.  It is correction-only on
its stated domain and is compatible with the nested-product construction of
v64 because its literal output lies in the accumulated old-level kernel.

This is not yet the desired safe class

$$
E_n^{(9)}\subseteq L_n^{(9)}.
\tag{6.1}
$$

The current edge satisfying the predicate does not by itself prove that the
next prefix satisfies it at every future chief step.  The remaining theorem
has now been reduced more sharply to:

1. **joint comparison:** prove `RC-TYPED` for the actual theta/tau/A.18
   residual system, rather than for three independent residuals;
2. **relative class:** prove (4.10) on every active $PSL(2,8)^u$ step, or
   absorb the surviving trivial/nonsemisimple $3$-part;
3. **abelian survivor:** remove the characteristic-three sign quotient
   already isolated in T-29, or show the actual A.18 complex does not contain
   it;
4. **other simple types and side gates:** give the analogous exhaustive
   absorption, and preserve charming/onto and the row-9 mark.

The scalar computation identifies why the abelian and $PSL(2,8)$ lanes meet
at the same bottleneck: the nontrivial torus actions $4,7$ absorb
automatically, while the root-centralized $C_3$ direction can survive.  Thus
the relative-dihedral construction has removed another genuinely
nonabelian search, but it has not yet proved that this final $3$-primary
class vanishes uniformly.

CAMPAIGN_STATUS: RELATIVE SYLOW-3 TORUS EXHAUSTIVENESS PAPER_PROOF

CAMPAIGN_STATUS: ACTUAL A18 JOINT-COCYCLE TYPING OPEN

CAMPAIGN_STATUS: UNIFORM CORRECTION-ONLY TOTALITY OPEN
