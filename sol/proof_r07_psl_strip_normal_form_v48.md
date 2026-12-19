# R07 nonabelian PSL-strip normal form v48

Author: Sol / 2026-08-25

Status: exact finite-group reduction; `verified=false`,
`cross_checked=false`.  This note sharpens the nonabelian chief step of
v3/v35--v39.  It is not an existence theorem for the remaining component
fibre.

Put

$$
S=PSL(2,8).
\tag{0.1}
$$

At an active nonabelian relative chief step, the correction kernel is a
direct power $V=S^u$, while the relation residual is evaluated in a direct
power $N=S^t$.  The five coface values are not five independent elements of
$N$.  Nevertheless their common-word correlation has a rigid normal form:
each coordinate of each coface is either trivial or an automorphic copy of
exactly one coordinate of $V$.

Consequently the literal pentagon equation is an exact finite constraint
system in $u$ variables taking values in the 504-element group $S$, and
each target-coordinate equation contains at most five variable
occurrences.  For $S=PSL(2,8)$ every occurrence is, up to an inner
conjugation, one of the three field twists

$$
z,\qquad z^{\mathrm{Fr}},\qquad z^{\mathrm{Fr}^2}.
\tag{0.2}
$$

This replaces the unstructured $504^u$ nonlinear search by a labelled
bounded-arity factor graph.  It does not imply that the graph has a
satisfying assignment.

## 1. Homomorphisms between powers of a simple group

Let $T$ be a nonabelian finite simple group and let

$$
\phi:T^u\longrightarrow T^t
\tag{1.1}
$$

be a homomorphism.  Write $p_a:T^t\to T$ for the $a$-th projection.

### Lemma 1.1 (one source factor per target coordinate)

For every $a\in\{1,\ldots,t\}$, exactly one of the following holds.

1. $p_a\phi$ is trivial.
2. There are a unique source index
   $\iota_\phi(a)\in\{1,\ldots,u\}$ and an automorphism
   $\alpha_{\phi,a}\in\operatorname{Aut}(T)$ such that

   $$
   p_a\phi(v_1,\ldots,v_u)
   =\alpha_{\phi,a}(v_{\iota_\phi(a)}).
   \tag{1.2}
   $$

#### Proof

Restrict $p_a\phi$ to the $b$-th direct factor $T_b$.  Its kernel is
normal in $T_b$, so simplicity says that the restriction is either
trivial or injective.  In the latter case it is an automorphism of the
finite group $T$.

Two distinct source factors commute.  If their two restrictions were both
nontrivial, their images would both be $T$ and would commute elementwise.
This would make $T$ abelian, a contradiction.  Thus at most one restriction
is nontrivial.  If all are trivial then $p_a\phi$ is trivial; otherwise
(1.2) follows, and both the index and automorphism are unique. $\square$

### Corollary 1.2 (joint-strip bound)

Let

$$
\phi_1,\ldots,\phi_r:T^u\longrightarrow T^t
\tag{1.3}
$$

and suppose the joint map

$$
\Phi=(\phi_1,\ldots,\phi_r):T^u\longrightarrow(T^t)^r
\tag{1.4}
$$

is injective.  Then every source index occurs in at least one of the
partial functions $\iota_{\phi_j}$ and

$$
\boxed{u\le rt.}
\tag{1.5}
$$

#### Proof

If a source factor occurred nowhere, that whole factor would lie in
$\ker\Phi$.  There are only $rt$ target positions. $\square$

This is the elementary direct-power form of the diagonal-strip theorem.
It is stronger for the present purpose than merely saying that the joint
image is a subgroup of $T^{rt}$: it records exactly which common source
coordinate is used at every occurrence.

## 2. The three outer labels for $PSL(2,8)$

For $S=PSL(2,8)$ one has

$$
\operatorname{Aut}(S)
=\operatorname{Inn}(S)\rtimes\langle\mathrm{Fr}\rangle,
\qquad |\langle\mathrm{Fr}\rangle|=3.
\tag{2.1}
$$

Here $PGL(2,8)=PSL(2,8)$ because the field has characteristic two, and
$\mathrm{Fr}$ is the automorphism induced by $a\mapsto a^2$ on
$\mathbf F_8$.  Hence every nontrivial coordinate in Lemma 1.1 has the
form

$$
\alpha(z)=c^{-1}\mathrm{Fr}^{e}(z)c,
\qquad c\in S,\quad e\in\{0,1,2\}.
\tag{2.2}
$$

The inner element $c$ may be retained as a label or absorbed into the
fixed coarse coefficients in the relation word.  Thus the only outer
twist datum is the three-valued label $e$.

## 3. Application to the five literal cofaces

Consider one chief lift after all lower data have been frozen.  Assume
that its active relative correction kernel is

$$
V=S^u
\tag{3.1}
$$

and that the pentagon residual is evaluated in

$$
N=S^t.
\tag{3.2}
$$

Let

$$
\phi_1,\phi_2,\phi_3,\phi_4,\phi_5:V\longrightarrow N
\tag{3.3}
$$

be the five maps obtained from the ordered A.18 cofaces, after restriction
to $V$.  The induced-kernel construction of v3 Lemma 6.1 makes their joint
map injective whenever $V$ is viewed inside the actual common-word
correction kernel.  Therefore Corollary 1.2 gives

$$
\boxed{u\le5t.}
\tag{3.4}
$$

Let $f$ be the frozen coarse word and put, as in v3 (6.4),

$$
\begin{aligned}
a_1&=\varphi_{234}(f),&
a_2&=\varphi_{1,23,4}(f),&
a_3&=\varphi_{123}(f),\\
a_4&=\varphi_{1,2,34}(f),&
a_5&=\varphi_{12,3,4}(f).
\end{aligned}
\tag{3.5}
$$

For $v\in V$, v3 (6.5)--(6.7) gives the exact noncommutative change
formula

$$
D(fv)=Q(v)^{-1}D(f)P(v),
\tag{3.6}
$$

where

$$
\begin{aligned}
P(v)&=\phi_1(v)^{a_2a_3}\phi_2(v)^{a_3}\phi_3(v),\\
Q(v)&=\phi_4(v)^{a_5}\phi_5(v).
\end{aligned}
\tag{3.7}
$$

Conjugation by each fixed $a_i$ is an automorphism of $N=S^t$ and hence
belongs to

$$
\operatorname{Aut}(N)
=\operatorname{Aut}(S)^t\rtimes\mathfrak S_t.
\tag{3.8}
$$

It can permute target coordinates, but after that permutation each target
coordinate is again of the form in Lemma 1.1.  Absorb these fixed
conjugations into five new occurrence maps
$\psi_1,\ldots,\psi_5:V\to N$.

Write $d_a=p_a(D(f))$.  Projecting $D(fv)=1$ to the $a$-th factor of
$N$ gives

$$
\boxed{
\psi_{5,a}(v)^{-1}\psi_{4,a}(v)^{-1}
d_a\,
\psi_{1,a}(v)\psi_{2,a}(v)\psi_{3,a}(v)=1,}
\tag{3.9}
$$

with harmless renaming of the two $Q$ occurrences according to (3.7).
Every $\psi_{j,a}(v)$ is either $1$ or

$$
c_{j,a}^{-1}\mathrm{Fr}^{e_{j,a}}
   (v_{\iota(j,a)})c_{j,a}.
\tag{3.10}
$$

Thus (3.9) contains at most five variable occurrences.  Repeated
occurrences may use the same source variable, as they must when the five
cofaces are correlated.  No commutative reordering is used.

### Theorem 3.1 (PSL-STRIP-PENT)

Under (3.1)--(3.3), the literal nonabelian pentagon correction problem is
equivalent to the $t$ equations (3.9) in the $u$ variables

$$
(v_1,\ldots,v_u)\in S^u,
\qquad |S|=504,qquad u\le5t.
\tag{3.11}
$$

The data needed to specify the system are finite:

1. a partial incidence function
   $\iota:\{1,\ldots,5\}\times\{1,\ldots,t\}
   \to\{1,\ldots,u\}$;
2. five outer labels $e_{j,a}\in\mathbf Z/3$ where the incidence is
   defined;
3. the inner labels $c_{j,a}$ and fixed defects $d_a$.

#### Proof

Equation (3.6) is the literal ordered pentagon change formula.  Apply
Lemma 1.1 after each fixed conjugation and project to every simple factor
of $N$.  Equality in $N=S^t$ is coordinatewise, so the resulting system
is equivalent to $D(fv)=1$.  The bound follows from the injective joint
coface map and Corollary 1.2. $\square$

## 4. Exact factor-graph decomposition

Make a bipartite labelled multigraph $\mathcal G_P$ as follows.

- The variable vertices are $1,\ldots,u$.
- The constraint vertices are $1,\ldots,t$.
- For every nontrivial occurrence $\psi_{j,a}$, draw an edge from
  $\iota(j,a)$ to $a$, labelled by its position $j$, sign, field twist,
  and inner conjugation.

Each constraint vertex has degree at most five, counted with
multiplicity.  Equation (3.9) involves only variables in the same
connected component of $\mathcal G_P$.  Hence:

### Corollary 4.1 (componentwise exact solve)

The pentagon solution set is the direct product of the solution sets of
the connected components of $\mathcal G_P$.  In particular, if the
component variable counts are $u_1,\ldots,u_c$, an exact exhaustive solve
requires

$$
\sum_{i=1}^c504^{u_i}
\tag{4.1}
$$

component assignments rather than one undifferentiated table of
$504^u$ assignments, before combining the component solutions.

The same construction incorporates the two literal hexagons: add one
constraint vertex for each target coordinate of each hexagon residual and
one labelled edge for every occurrence of the correction word in the
printed hexagon formula.  The resulting graph gives the exact joint
theta/tau/A.18 relation system.  Unlike a product of five independent
coface searches, it preserves the common-word condition by construction.

Charming and onto remain side gates.  V38 makes the commutator condition
automatic on the relative residual.  V27 makes onto automatic at a
nonsplit chief extension; at a split extension its one-bit endomorphism
test must be imposed on the componentwise relation solutions.  Therefore
Corollary 4.1 is an exact full ONE-STEP-REL decomposition whenever those
side gates are automatic, and otherwise an exact relation solve followed
by the stated finite side-gate filter.

## 5. Consequences for the R07 obstruction tree

V38 shows that the head of every nontrivial finite $S$-formation residual
is a power $S^u$.  V35 shows that every sufficiently small active
nonabelian chief factor is again a power of the same $S$.  At each such
head or chief step, Theorem 3.1 gives the following deterministic
procedure.

1. Compute the five actual common-word coface maps, not five independent
   images.
2. Extract their partial source-index functions and the
   inner/field-automorphism labels.
3. Form the joint theta/tau/A.18 factor graph.
4. Solve its connected components exactly and then impose the v27 side
   gate.

For a one-factor correction layer $V=S$, only 504 common-word values are
possible regardless of how many target coordinates occur.  For a
one-factor residual target $N=S$, injectivity gives $u\le5$.  These are
finite bounds, not sampled search spaces.

This result removes two invalid enlargements from the nonabelian step:

$$
\text{five arbitrary elements of }N
\quad\text{and}\quad
\text{an arbitrary subgroup map }S^u\to S^t.
\tag{5.1}
$$

It does not prove that (3.9), together with the hexagons and side gate,
has a solution.  A failed assignment for one fixed branch is not a fake
certificate; a complete empty fibre at a typed finite stage is.  A
compatible solution through every stage would prove the R07 Ihara
witness.  Neither terminal is asserted here.

