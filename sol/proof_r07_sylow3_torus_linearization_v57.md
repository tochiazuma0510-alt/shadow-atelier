# R07 Sylow-3 torus linearization of PSL strips v57

Author: Sol / 2026-08-25

Status: conditional paper theorem and finite preflight; `verified=false`,
`cross_checked=false`.  The theorem gives an exact positive solver when the
actual v48 strip labels preserve compatible Sylow-3 tori.  It does not claim
that every R07 strip has that property.

Put

$$
S=PSL(2,8).
$$

Every Sylow $3$-subgroup of $S$ is cyclic of order nine.  Hence a Sylow
$3$-subgroup of $S^u$ is $C_9^u$.  This makes the generator-lifting target
of v50 potentially much smaller than the full $504^u$ strip search.

Consider one active chief step in the v48 normal form.  Its correction
variables are $v=(v_1,\ldots,v_u)\in S^u$, and its joint
theta/tau/pentagon constraints have ordered automorphic occurrences as in
v48 (3.9) and v52 (1.1).

Assume that one can choose Sylow subgroups

$$
P_i\le S\quad(1\le i\le u),
\qquad
R_a\le S\quad(a\text{ a constraint coordinate})
\tag{0.1}
$$

such that, after the fixed conjugations have been absorbed exactly as in
v48,

1. every nontrivial occurrence map in constraint $a$ sends its source
   $P_i$ isomorphically onto the same target subgroup $R_a$;
2. the fixed defect of constraint $a$ lies in $R_a$.

Call this the **torus-alignment gate**.  Under this gate the complete
nonabelian ordered relation system, restricted to
$P_1\times\cdots\times P_u$, is exactly one sparse affine linear system
over $\mathbf Z/9$.

## 1. Cyclic coordinates

Choose generators $z_i$ of $P_i$ and $r_a$ of $R_a$.  Write

$$
v_i=z_i^{e_i},\qquad e_i\in\mathbf Z/9.
\tag{1.1}
$$

Every nontrivial automorphic occurrence
$P_i\to R_a$ is an isomorphism between cyclic groups of order nine.
Therefore it has a unique unit label

$$
\mu_{a,j}\in(\mathbf Z/9)^\times
\tag{1.2}
$$

such that the occurrence sends $z_i$ to $r_a^{\mu_{a,j}}$.  Inversion
changes the sign of this label.  Write the fixed defect as

$$
d_a=r_a^{c_a},\qquad c_a\in\mathbf Z/9.
\tag{1.3}
$$

All factors in the ordered constraint now lie in the one cyclic group
$R_a$.  Keeping their printed order but adding their exponents gives

$$
\sum_i M_{a,i}e_i=-c_a\pmod9,
\tag{1.4}
$$

where $M_{a,i}$ is the signed sum of the unit labels of all occurrences of
$v_i$ in constraint $a$.  Repeated occurrences are retained in this sum;
none is silently identified or dropped.

### Theorem 1.1 (SYL3-STRIP-LIN)

Under the torus-alignment gate, restriction to
$P_1\times\cdots\times P_u$ identifies the exact joint printed relation
fibre with

$$
\boxed{\{e\in(\mathbf Z/9)^u:Me=-c\}.}
\tag{1.5}
$$

#### Proof

V48 expresses every constraint as an ordered product of fixed coefficients
and automorphic variable occurrences.  The alignment hypotheses put the
absorbed defect and every variable occurrence in the same cyclic group
$R_a$.  Equations (1.1)--(1.3) therefore turn equality of that ordered
product with the identity into (1.4), and the conversion is reversible in
each coordinate. $\square$

This is an exact group-level statement.  It is not a linearization of
arbitrary elements of $S$ and uses no logarithm or associated-graded
approximation.

## 2. Integral decision and explicit words

Lift $M$ and $c$ to integer entries and compute Smith normal form

$$
UMV=\operatorname{diag}(d_1,\ldots,d_s,0,\ldots,0).
\tag{2.1}
$$

The system (1.5) is soluble exactly when every zero row of $Uc$ vanishes
modulo nine and

$$
\gcd(d_i,9)\mid (Uc)_i
\qquad(1\le i\le s).
\tag{2.2}
$$

Back substitution gives explicit exponents $e_i$, hence an explicit
correction tuple $(z_i^{e_i})_i$.  The exact relative correction-domain
theorem v37 then gives one source word for that tuple.  Thus a positive
torus solve produces a literal chief-step lift rather than only a
cardinality prediction.

The special forest/matching case needs no Smith computation.  Every leaf
pivot has coefficient in $(\mathbf Z/9)^\times$, so the reverse-peeling
argument of v52 solves it uniquely for that pivot.  Therefore:

$$
\boxed{
\text{torus-aligned forest + constraint-covering matching}
\Longrightarrow\text{relation fibre nonempty for every aligned defect}.}
\tag{2.3}
$$

## 3. The split onto bit on the same torus

At a nonsplit chief extension, v27 makes onto automatic after descent.  At
a split chief extension, v27 says that it is enough to exhibit one
$v\in S^u$ with $T(v)\ne1$.

The torus data give a cheap positive certificate.  Evaluate $T$ on one
chosen order-nine generator $z_i$.  If

$$
T(z_i)=z_{i'}^{b}\ne1
\quad\text{in one target simple factor},
\tag{3.1}
$$

then $T|_{S^u}$ is nontrivial and hence $T$ is an automorphism by v27.
Only one nonzero exponent $b\pmod9$ is needed.  Failure of this one test is
not a negative certificate; to prove the bad branch one must still show
that $T$ kills the whole minimal normal subgroup.

## 4. Why this is the relative-dihedral bridge

The normalizer of a Sylow $3$-subgroup of $S$ is a dihedral-type extension
of $C_9$, while automorphisms stabilizing the torus act by units of
$\mathbf Z/9$.  Thus the old dihedral calculations do not disappear in
the nonabelian chief problem: after torus alignment they become precisely
the unit coefficients $\mu_{a,j}$ in (1.2).

This supplies a rigorous version of the proposed generalization strategy:

1. use the relative-dihedral theorem to construct and normalize the local
   Sylow-generator representatives;
2. record how every actual theta/tau/coface occurrence transports their
   cyclic tori;
3. if the target tori align, solve the whole noncommutative strip by the
   exact mod-nine system (1.5);
4. glue different primary layers by the explicit power interpolation of
   v56.

The first missing finite datum is consequently small and sharply typed:
for every active strip component, output the source/target Sylow subgroups,
the occurrence images, the unit labels, and the fixed defect membership.
If one constraint contains occurrences in incompatible target tori, the
alignment gate fails and that component returns to the full v48/v52
$PSL(2,8)$ solver.  Such a failure is not a lift obstruction.

No actual cofinal R07 strip roster has yet passed this gate.  Therefore
v57 is a constructive reduction, not a fake certificate or an Ihara
witness.
