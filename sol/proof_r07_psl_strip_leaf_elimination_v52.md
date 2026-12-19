# R07 PSL-strip leaf elimination v52

Author: Sol / 2026-08-25

Status: exact finite-group reduction; `verified=false`,
`cross_checked=false`.  This note strengthens v48 by removing every
tree-like part of the nonabelian common-word constraint system.  It is a
sufficient solvability theorem for the relation equations, not for the
remaining onto side gate.

Let

$$
S=PSL(2,8),
\qquad |S|=504.
\tag{0.1}
$$

V48 rewrites an active $S$-power chief step as a finite labelled factor
graph.  Its variable vertices carry values $v_i\in S$, and each constraint
is an ordered equation in at most five automorphic occurrences of those
variables.  This note proves:

$$
\boxed{
\text{all variable leaves can be eliminated exactly; only the incidence
2-core can obstruct the relation solve.}}
\tag{0.2}
$$

In particular, if the incidence multigraph is a forest and has a matching
covering every constraint vertex, then the entire joint relation system is
soluble for every fixed defect.  No enumeration of $S$ is needed.

## 1. Ordered automorphic constraints

The argument applies simultaneously to the literal pentagon and to any
hexagon constraint blocks added in v48 Section 4.  Write one constraint as

$$
E_a(v)=
b_{a,0}\,alpha_{a,1}(v_{i_1})^{\epsilon_1}b_{a,1}
\cdots
\alpha_{a,d_a}(v_{i_{d_a}})^{\epsilon_{d_a}}b_{a,d_a}=1,
\tag{1.1}
$$

where

$$
d_a\le5,
\qquad
\epsilon_j\in\{1,-1\},
\qquad
\alpha_{a,j}\in\operatorname{Aut}(S),
\tag{1.2}
$$

and the $b_{a,j}\in S$ are fixed coefficients.  Repeated variables and
parallel occurrences are allowed.  The v48 equation

$$
\psi_{5,a}(v)^{-1}\psi_{4,a}(v)^{-1}d_a
\psi_{1,a}(v)\psi_{2,a}(v)\psi_{3,a}(v)=1
\tag{1.3}
$$

is of this form after absorbing the fixed inner conjugations into the
$\alpha_{a,j}$ and $b_{a,j}$.

Make the bipartite incidence **multigraph** $\mathcal G$: every occurrence
in (1.1) gives one edge between its variable and its constraint.  Thus a
variable repeated twice in the same equation has degree at least two.

## 2. One leaf is exactly soluble

### Lemma 2.1 (NONABELIAN-LEAF)

Suppose a variable vertex $i$ has degree one in the whole current system,
and let $a$ be its unique adjacent constraint.  For every assignment of all
other variables there is a unique value of $v_i\in S$ which satisfies
$E_a=1$.

#### Proof

The unique occurrence cuts the ordered word (1.1) as

$$
E_a=A\,\alpha(v_i)^{\epsilon}B,
\tag{2.1}
$$

where $A,B\in S$ are already determined by the other variable values.
The equation is equivalent to

$$
\alpha(v_i)^{\epsilon}=A^{-1}B^{-1}.
\tag{2.2}
$$

Both $\alpha$ and inversion are bijections of the underlying set of $S$.
Hence (2.2) has exactly one solution.  No factor is commuted past another.
$\square$

This elementary observation is the nonabelian analogue of eliminating a
unit pivot in a linear system.  Its coefficient is always a unit because
every nontrivial strip occurrence is an automorphism of $S$.

## 3. Exact peeling and the obstruction core

Perform the following deterministic operation.

1. Choose a variable vertex of degree one.
2. Record it as the pivot for its unique constraint.
3. Delete that variable, that constraint, and every edge incident with the
   deleted constraint.
4. Repeat until no variable leaf remains.

Fix a total order on labelled vertices and always choose the least
available leaf.  The output is then canonical.  Count the isolated
unpivoted variable vertices in the remaining graph; call their number
$f$.  Delete those isolated variables, but discard no remaining
constraint, and call the resulting graph

$$
\mathcal G_{\rm core}
\tag{3.1}
$$

the **obstruction core**.

### Theorem 3.1 (PSL-STRIP-PEEL)

Restriction to the nonisolated unpeeled variables gives a bijection

$$
\boxed{
\operatorname{Sol}(\mathcal G)
\simeq
\operatorname{Sol}(\mathcal G_{\rm core})\times
S^{f},}
\tag{3.2}
$$

where $f$ counts the variables which are unpivoted and have no remaining
constraint occurrence.  More invariantly: after values for every
unpivoted variable satisfying the core equations have been chosen, all
pivot variables are recovered uniquely in reverse peeling order.

#### Proof

At one peeling step, delete a leaf variable $i$ and its constraint $a$.
Any solution of the original system restricts to a solution of the reduced
system.  Conversely, assign all reduced variables.  Lemma 2.1 supplies the
unique value of $v_i$ satisfying the deleted equation, and $v_i$ occurs in
no other equation.  Thus restriction is a bijection at that step.

Iterate the bijections and reverse the recorded order.  Variables which
remain isolated occur in no core equation and are free, giving the factor
$S^f$. $\square$

### Corollary 3.2 (CORE-ONLY-SEARCH)

If the core has $u_{\rm core}$ nonisolated variable vertices, an exhaustive
exact relation solve needs at most

$$
504^{u_{\rm core}}
\tag{3.3}
$$

assignments before deterministic back-substitution, rather than
$504^u$.  If the core has no constraint vertex, the relation system is
nonempty for every fixed defect.

A remaining constraint of degree zero is an immediate literal obstruction
unless its fixed word is already the identity.  A nonempty core of minimum
variable degree at least two is the only genuinely coupled nonlinear part.

### Corollary 3.3 (core-size bound)

If the core has $c_{\rm core}$ constraint vertices and every constraint has
arity at most $d$, then

$$
\boxed{2u_{\rm core}\le |E(\mathcal G_{\rm core})|
\le d\,c_{\rm core}.}
\tag{3.4}
$$

For the pentagon block, $d=5$, so
$u_{\rm core}\le\lfloor5c_{\rm core}/2\rfloor$.  The first inequality is
exactly where peeling gains over the original bound: every nonisolated core
variable has degree at least two.  For a joint theta/tau/pentagon graph one
uses the actual number and arity of all retained constraint vertices in
(3.4).

## 4. Forest criterion

Regard parallel edges as cycles of length two, so a forest has no repeated
variable occurrence in one constraint.  A matching **covers the
constraints** if every constraint vertex is incident with exactly one
chosen edge and no two chosen edges share a variable vertex.

### Theorem 4.1 (FOREST-MATCH-SOLVE)

Assume $\mathcal G$ is a finite bipartite forest.  The following are
equivalent.

1. The leaf-peeling procedure removes every constraint vertex.
2. $\mathcal G$ has a matching covering every constraint vertex.

When these conditions hold, the ordered nonabelian relation system (1.1)
has a solution for every choice of the fixed coefficients and defects.

#### Proof

Every complete peeling order supplies a matching: pair each deleted
constraint with its pivot variable.  Pivot variables are distinct, so the
chosen edges cover all constraints.

Conversely, fix a matching covering all constraints.  In every nontrivial
forest component containing a constraint, some variable is a leaf.  To see
this, begin with any matched constraint and follow its matched edge to a
variable.  If that variable has another edge, follow such an unmatched edge
to the next constraint and then its matched edge.  A finite forest has no
cycle, so this path ends at a matched variable with no other edge.

Now peel any available variable leaf and its adjacent constraint.  Whether
or not that leaf was used by the chosen matching, deleting the adjacent
constraint and its one matching edge leaves a matching which still covers
every remaining constraint.  The remaining graph is again a forest.
Induction removes all constraints, including under the canonical least-leaf
rule.  The final solvability assertion follows from Theorem 3.1. $\square$

The matching condition is decidable in polynomial time.  Thus every
forest-shaped active $S^t$ relation layer receives an exact inexpensive
positive/negative structural preflight before any 504-valued enumeration.
Failure of the matching condition is not a negative lift verdict; it only
means that the universal leaf-solvability theorem does not apply.

## 5. Application to the R07 local lifting programme

At an active $S^u\to S^t$ step, first construct the joint literal
theta/tau/A.18 graph of v48.  Then:

1. reject any nonidentity zero-occurrence constraint;
2. peel all variable leaves;
3. if no constraint remains, the relation part of every selected Sylow-3
   generator lift is automatically soluble;
4. otherwise enumerate only the labelled core and recover the peeled
   values by the explicit formula (2.2).

This retains all common-word correlations and all field/inner automorphism
labels.  It does not replace five cofaces by independent coordinates.

Charming is already automatic on the relative perfect domain by v38.
At a nonsplit chief extension, onto is automatic by v27; at a split
extension the one-bit endomorphism test must still be imposed after
back-substitution.  Therefore an empty **relation** core is a complete
positive local lift only when the relevant side gate is automatic or has
also been checked.

The theorem does not say that every actual R07 strip graph is peelable.
A cyclic or higher-core component can still obstruct, and its actual
incidence labels must be computed.  Hence this note proves neither the
cofinal hypothesis of v50 nor an Ihara witness.
