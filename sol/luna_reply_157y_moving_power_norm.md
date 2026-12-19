# Luna reply 157y — moving-root power/norm audit

## Verdict

The fixed-root CRT move cannot kill a nonzero genuine cocycle obstruction.
The repair is to move first, (y=ax) with (a\in A), and then search exact
norm-zero powers (z=y^n), checking that (z) remains outside (A) and that
every typed A.18 condition holds. This is conditional finite safety-game
machinery, not a B4-A/B result. It agrees with replies 157o/q/s/t and the
arithmetic-transport audit: the actual arithmetic image, its normality, and
the full typed lifting theorem remain UNKNOWN.

## 1. Cocycle power law and the paradox

Let (X) act on an additive (V), write the action of (x) as (T_x), and
let (b:X\to V) be a crossed 1-cocycle:

\[
b(uv)=b(u)+T_u b(v),\qquad b(1)=0.
\]

Induction gives

\[
b(x^n)=S_n(T_x)b(x),\qquad S_n(T)=1+T+\cdots+T^{n-1}. \tag{1}
\]

If (d=\operatorname{ord}(x)) and (n=1+qd), then (x^n=x), hence

\[
b(x^n)=b(x).
\]

Indeed (b(x^d)=0), so (S_d(T_x)b(x)=0), and

\[
S_{1+qd}(T_x)b(x)=b(x)+qS_d(T_x)b(x)=b(x).
\]

The tempting scalar formula (S_n(T_x)b(x)=n b(x)) is valid only if
(T_xb(x)=b(x)). In that special case (0=b(x^d)=d b(x)), so
(n b(x)=b(x)) for (n\equiv1\pmod d); it is not zero unless the original
value was zero. Evaluation changes by ((T_x-1)v) under a coboundary, but its
class in (V/(T_x-1)V) is well-defined and is likewise unchanged. Therefore
a claimed fixed-root cancellation is either vacuous (the class was already
zero) or ill-typed (a scalar shortcut replaced the actual norm, or a
non-loop groupoid arrow was powered).

## 2. Exact (S_n(T)\beta=0)

For finite-order (T), let (d=\operatorname{ord}(T)) and (n=qd+r),
(0\le r<d). Then

\[
S_n(T)=qS_d(T)+S_r(T). \tag{2}
\]

Over an algebraic closure, on a generalized eigenspace with
(\lambda\ne1), (T-1) is invertible and

\[
S_n(T)=(T^n-1)(T-1)^{-1};
\]

thus (S_n(T)\beta_\lambda=0) iff (T^n\beta_\lambda=\beta_\lambda),
including all Jordan terms. On a (\lambda=1) Jordan block, (T=1+N),
(N^e=0), and

\[
S_n(1+N)=\sum_{j=0}^{e-1}{n\choose j+1}N^j. \tag{3}
\]

So the exact condition is the vanishing of (3) on the chosen vector; (p\mid n)
alone need not kill higher nilpotent terms.

In the semisimple case (N=0), this reduces to the familiar condition that
each nonzero λ-component has λ^n=1, while a nonzero 1-component requires
(p\mid n).

The universal identity is true for finite-order (T\in GL(V/\mathbf F_p)):

\[
S_{p\operatorname{ord}(T)}(T)=0. \tag{4}
\]

Indeed (S_{pd}(T)=pS_d(T)=0) when (T^d=1). It is not an unqualified
statement for infinite-order operators, and it does not preserve an outside
arithmetic coset.

## 3. The moving-root reset and required data

Use

\[
y=ax,\quad a\in A,\qquad z=y^n. \tag{5}
\]

If (A) is a subgroup of the same fixed-object group, (y=ax) is outside
(A) whenever (x) is: otherwise (x=a^{-1}y\in A). Normality is not
needed for this one-sided fact. But (y^n) must be checked directly.

At an elementary-abelian chief step the receipt must contain the exact finite
shadow group (X), authenticated (A=\operatorname{Im}(Ih_M)), (a,x,y),
the chief module and action (T_y), the full typed class beta(y), an integer
exponent (n) with exact norm (S_n(T_y)\,\beta(y)=0), and all five A.18
coface, correction, representative, marked, onto, source/target, and
compatible-prefix gates. If the strategy requires (p\mid n), that condition
must remain attached to (n).

The roof group can provide multiplication, powers, orders, coset-action
images, and candidate (z). It cannot provide (A), an Ihara image, the
chief action/class, or the full A.18 lifting complex. For finite (T), norm
candidates repeat modulo (p\operatorname{ord}(T)); to preserve the output
shadow as well, enumerate modulo

\[
L=\operatorname{lcm}(p\operatorname{ord}(T),\operatorname{ord}(y)).
\]

## 4. Index-three behavior

The following is conditional because the current arithmetic subgroup and its
normality are not authenticated.

If (A\triangleleft X) and (X/A\cong C_3), every outside (y) has quotient
order 3 and (y^n) is outside exactly when (3\nmid n). An even power can
remain outside when (n\equiv1) or (2\pmod3); every 3-divisible power
enters (A). Thus a required even (p=2) edge may use (n\equiv2\pmod3), but
no required 3-divisible edge can remain outside.

If (A) is non-normal, its transitive action on three cosets has image
(S_3), with (A) the stabilizer of the base coset. An outside 3-cycle stays
outside exactly when (3\nmid n). An outside transposition moving the base
point stays outside exactly when (n) is odd; its even powers enter (A).
A transposition fixing the base point is already in (A). Consequently an
even p=2 edge can use an outside 3-cycle with (n\equiv2\pmod6), while an
odd multiple of 3 can keep an outside moving transposition. These are only
coset necessary conditions: (a) changes the image of (y=ax), and norm,
membership, and A.18 gates must be replayed for every (a).

## 5. Exact-norm safety game

Let (X) be finite, (A\le X) authenticated, and (P) a finite set of chief
labels. Call

\[
x\xrightarrow p(a,n,z),\qquad z=(ax)^n,
\]

an admissible edge if (a\in A), (z) is outside (A), the exact
shadow/groupoid conditions hold, and the full typed chief obstruction
vanishes by the exact norm (or by an explicitly replayed nonlinear condition
for a nonabelian factor). Include compatible-prefix evidence in the edge,
not just a roof table.

Set (W_0=X\setminus A) and

\[
W_{r+1}=\{x\in W_r:\forall p\in P\ \exists\text{ an admissible edge }x\to z
\text{ with }z\in W_r\}. \tag{6}
\]

This descending sequence stabilizes in at most (|X|) rounds. If its fixed
point (W) is nonempty, retained edges give a strategy outside (A) for
every finite label sequence in (P). If finite path sets are prefix-stable,
finite, and the edges act on the current prefix, König's lemma supplies an
infinite compatible branch.

The identity (4) gives an algebraic norm-zero candidate but not necessarily a
safe edge: it may land in (A), collapse the outside coset, or fail a side
condition. Hence elementary p=2,3 stages remain genuine exact edge searches.
For nonabelian chief factors there is no linear (T) or (S_n); one must use
the ordered product of transported kernel corrections and the nonlinear joint
A.18 equations. The sound terminal label is

\[
\boxed{\texttt{MOVING-ROOT-EXACT-NORM-SAFETY-GAME-CONDITIONAL; B4-A/B UNKNOWN}}
\]
