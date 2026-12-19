# Luna reply 157t — arithmetic-reset power game

## Verdict

**CONDITIONAL PASS for the elementary-abelian game, not an unconditional
B4-A/B result.**  Under the stated hypotheses, the greatest safety set W
does give a finite-state strategy for arbitrary sequences of elementary
chief primes: primes outside the order of X have CRT self-loops, and labels
2 and 3 can be handled by certified arithmetic-reset edges.  The
repowered-prefix/König argument then supplies compatible finite paths only if
those edges act on the current prefix and the full typed power-cocycle theorem
includes every side condition.

The proposal is not sound from the 972/324 count alone.  A receipt for W must
use an authenticated arithmetic subgroup A, exact shadow multiplication, and
per-edge fixed-class/power-cocycle evidence.  The current D972 semantic notes
describe a finite calibration window, not a proved 972-element GT(M) with a
certified 324-element arithmetic subgroup.  Nonabelian chief factors remain
outside this result.

No GAP, heavy computation, implementation, workflow, git, push, or GHA
operation was used.

## 1. Multiplication order and arithmetic reset

Write a practical shadow as (x=(\lambda,f)), with \(\lambda=2m+1\), and
write (E_x(x_{12})=x_{12}^{\lambda}) and
(E_x(x_{23})=f^{-1}x_{23}^{\lambda}f).  The published law is

\[
 (\lambda_1,f_1)\circ(\lambda_2,f_2)
 = (\lambda_1\lambda_2,\ f_1E_{x_1}(f_2)).
\tag{1}
\]

This is the exact formula in
`papers/txt/2106.06645-gt-shadows-childs-drawings.txt:558-565` and
`papers/txt/2008.00066-what-are-gt-shadows.txt:1725-1751`.  Therefore a
left arithmetic reset is literally (a\circ x), with f-coordinate

\[
 f_{a\circ x}=f_aE_a(f_x),
\]

not (f_xE_x(f_a)).  The latter is the opposite multiplication order and
must not be substituted in a receipt.

Assume A is an authenticated subgroup of the fixed-object shadow group X and
that every (a\in A) has compatible global lifts.  If (x\notin A), then

\[
 ax\in A \Longrightarrow x=a^{-1}(ax)\in A,
\]

so (ax\notin A).  This uses only that A is a subgroup; normality is not
needed.  Closure of the shadow groupoid and compatible arithmetic lifts are
still needed to show that multiplying an entire finite path by a is a valid
path.  If the objects differ, (1) is a groupoid composition and the factor
must have the matching source/target; an arbitrary left factor is not legal.

The arithmetic reset changes the obstruction action.  Under a full crossed
cocycle, an arithmetic element has zero obstruction and

\[
 [\beta(a x)] = \Gamma_a[\beta(x)].
\tag{2}
\]

Thus it transports the class, but it does not automatically preserve the
property that the class is fixed by the new element (ax).  The required
condition for a p-edge is

\[
 \Gamma_{ax}[\beta(ax)]=[\beta(ax)]
\quad\text{in the actual equivariant cokernel}.
\tag{3}
\]

This must either be a uniform theorem for every outside row or be checked as
part of each edge.  Fixedness of \([\beta(x)]\) under \(\Gamma_x\) alone does
not imply (3), because \(\Gamma_a\) and \(\Gamma_x\) need not commute.

## 2. Why p dividing n is sufficient only with fixedness

For a full typed elementary-abelian obstruction class, the exact power law is

\[
 [\beta(y^n)]
 = (1+\Gamma_y+\cdots+\Gamma_y^{n-1})[\beta(y)].
\tag{4}
\]

If (and only if) the class is fixed by \(\Gamma_y\), then

\[
 [\beta(y^n)]=n[\beta(y)]=0
 \quad\text{in characteristic }p\text{ when }p\mid n.
\tag{5}
\]

The fixedness must be in the cokernel class, not merely in a selected
residual triple.  If \(\Gamma_y=1+N\) is nonsemisimple and a representative
is not fixed, the additional terms in the geometric sum need not vanish even
when (p\mid n).  Equation (4) also requires the full A.18 power-cocycle
identity, not just the existence of an untyped residual quotient.

The prior chief audits identify exactly this missing typed data: the actual
third component is the literal five-coface pentagon derivative, and the
marked, onto, charming, and representative conditions are not automatically
part of the relation cokernel
(`sol/luna_reply_152_b4_joint_cocycle_audit_v1.md:86-171`,
`sol/luna_reply_152_b4_chief_obstruction_v2.md:77-127`).

## 3. Safety set theorem

Let (X) be a genuinely supplied finite shadow group, A its authenticated
arithmetic subgroup, and (W\subseteq X\setminus A).  Define a certified
p-edge (x\xrightarrow{p}z) to consist of data (a\in A), a positive n,
and (y=ax), (z=y^n), together with:

1. exact replay of y and z from (1), with (z\notin A);
2. (p\mid n);
3. the full typed crossed-cocycle and side-condition gates;
4. fixedness (3) for the actual p-chief class, or a theorem proving (3)
   uniformly for every class at y; and
5. a compatible-prefix witness showing that the arithmetic lift of a and the
   power operation act on the current finite path.

For primes (p\nmid |X|), take (a=1) and choose

\[
 n\equiv1\pmod{\operatorname{exp}(X)},
 \qquad n\equiv0\pmod p.
\tag{6}
\]

CRT applies because (p\nmid\operatorname{exp}(X)), and then (x^n=x); this
is a certified self-loop provided the fixed-class gate holds.  Since

\[
 |X|=972=2^2 3^5,
\]

only labels 2 and 3 need non-self-loop finite checks.  The displayed factor
does not itself prove the order or multiplication table; those must be
receipt inputs.

Let W be the greatest fixed point of the two-label transition condition.  A
finite elimination algorithm is:

\[
 W_0=X\setminus A,
\]

\[
 W_{r+1}=\{x\in W_r:
 \exists(x\xrightarrow{2}z_2),\ z_2\in W_r,
 \text{ and }\exists(x\xrightarrow{3}z_3),\ z_3\in W_r\}.
\tag{7}
\]

Because X is finite, this stabilizes in at most |X| rounds at W.  If W is
nonempty, every x in W has a 2-edge and a 3-edge back into W.  Self-loops
cover every other prime label.  Induction on the length of a finite prime
sequence therefore gives a strategy that stays in W and outside A.

This proves the finite-state game claim under the certified-edge and full
typed obstruction hypotheses.  It does not prove that those hypotheses hold
for the current D972 artifact.

## 4. Exact receipt algorithm; no guessed 324 labels

An admissible W receipt should contain the following independently replayable
objects.

### A. Exact finite group and arithmetic set

* canonical keys for all X elements, the complete multiplication/inverse
  table, identity, order, and table digest;
* an authenticated arithmetic generator list or authenticated arithmetic
  element list, with provenance for each generator;
* A reconstructed by subgroup closure from those generators, with its order,
  membership digest, and an independent closure check; and
* a rejection if the asserted 324 count is used as a substitute for the
  authenticated generators/list.

The 324 arithmetic labels must never be guessed by taking a convenient subset
of the 972 rows.  The semantic bridge warns that the 972 rows are a finite
calibration ledger and that arithmetic exclusion is a separate lemma:
`sol/luna_reply_152_b4_semantic_bridge.md:191-239,352-380` and
`sol/luna_reply_152_b4_global_proof_v1.md:28-47,67-100`.

### B. Certified edges

For each x in (X\setminus A) and p in {2,3}, enumerate every (a\in A).
Set y=ax using (1), compute its exact order d, and enumerate the finite
residue candidates for n subject to p|n.  The power y^n depends only on
n modulo d, but divisibility must be retained:

* if p does not divide d, use the CRT residue (n\equiv1\pmod d),
  (n\equiv0\pmod p) when a self-loop is desired;
* if p divides d, enumerate residues r modulo d with p|r, using n=d rather
  than the zero representative when r=0; and
* more generally, enumerate modulo \(\operatorname{lcm}(d,p)), never merely
  reduce a chosen n modulo d and forget p|n.

For each candidate, replay z=y^n, check z outside A, then attach the fixed
class, full power-cocycle, full A.18/side-condition, and compatible-prefix
certificates.  Deduplicate edges by (x,p,a,n mod lcm(d,p),z), retaining all
witnesses needed for audit.

### C. W proof data

The receipt records every elimination round W_r (or a digest plus a replayable
sorted list), the final W, and for each x in W one retained 2-witness and
3-witness whose targets are also in W.  The checker recomputes (7) from the
complete edge list and fails closed on missing edges, guessed A labels,
outside-membership drift, or a witness target outside the final W.

## 5. Exponent reduction and arithmetic reset details

Reducing an exponent modulo \(\operatorname{exp}(X)\) preserves the finite
shadow output, but not automatically the constraint p|n.  The safe modulus is

\[
 L=\operatorname{lcm}(\operatorname{exp}(X),p),
\]

or, per edge, \(\operatorname{lcm}(\operatorname{ord}(ax),p)).  For
(p\nmid|X|), CRT gives a residue 1 modulo the group exponent and 0 modulo
p.  For p=2 or 3, if the selected y has order divisible by p, no residue
1 modulo ord(y) can also be divisible by p; a reset must find a different
outside output and must be checked explicitly.  Merely taking n=p is not a
proof: the result may be arithmetic, may fail fixedness, or may fail the
desired prefix condition.

## 6. König/compactness and terminal scope

The 157n audit gives the correct compactness condition: finite nonempty sets
of actual settled shadows, total coherent reduction maps, and a genuinely
nested typed/cofinal chain.  A compatible-prefix witness on every certified
edge makes the repowered transition tree prefix-closed.  Then a nonempty W
and arbitrary finite prime sequences yield finite compatible paths, and a
König branch follows if the tree has nodes at every depth
(`sol/luna_reply_157n_power_tower_audit.md:1-20,29-55`).

This only closes the elementary-abelian portion under the full typed
power-cocycle and receipt hypotheses.  It says nothing about nonabelian chief
factors, where there is no linear fixed class or p-divisibility annihilation;
the correction is an ordered nonlinear conjugate product and a joint A.18
intersection.  It also does not establish the authenticated arithmetic set,
the W edges, or the missing all-depth D972 fiber theorem.

## Terminal impact

The precise conditional result is:

> If X, A, and a nonempty W are authenticated by the exact receipt above; all
> W edges satisfy the full typed fixed crossed-cocycle and prefix gates; all
> non-dividing primes have CRT self-loops; and the 157n nested-tree hypotheses
> hold, then arbitrary finite sequences of elementary-abelian chief primes
> can be absorbed while retaining an outside D972 root.

This is an elementary-chief strategy theorem, not an A/B theorem.  Current
semantic evidence does not supply its premises, and nonabelian chiefs remain
unhandled.  The sound terminal label is

\[
\boxed{\texttt{ARITHMETIC-RESET-W-CONDITIONAL; ELEMENTARY-ONLY; B4-B UNKNOWN}.}
\]

