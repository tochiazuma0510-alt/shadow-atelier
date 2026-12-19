# R07 A0 seed-1 central-C3 norm reduction v435

Author: Sol / 2026-09-02

Status: paper reduction with a bounded finite premise.  It identifies the
single compact relator which supplied all 100 accepted A0 successor rows as a
central order-three power relation and factors its complete conjugacy orbit
through a quotient by that central three-cycle.  The finite premise is being
independently replayed in Task535.  This note does not prove target membership,
COMMON, a compatible lift, a fake, or an Ihara witness.  `verified=false`.

The frozen finite inputs are the cross-checked Task157ee joint receipt

```text
ci/b345_157ee_artifacts_32359956713/
  d972_b345_joint_kernel_qstar_closure_v1.json
bytes  = 2166036
sha256 = 1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df
```

and the q3 receipt

```text
ci/b345_157ee_artifacts_32359956713/
  d972_b345_q3_chief_v1.json
bytes  = 231570
sha256 = 3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72.
```

## 1. The first compact generator is a central three-cycle

Let

\[
  1\longrightarrow \Gamma\longrightarrow \Delta_0
  \longrightarrow Q_0\longrightarrow 1                         \tag{1.1}
\]

be the marked roof extension used in v397.  The frozen orders are

\[
 |Gamma|=243,\qquad |Q_0|=1{,}469{,}664,
 \qquad |\Delta_0|=357{,}128{,}352.                              \tag{1.2}
\]

The deterministic index-three chain of the compact owner chooses Gamma
states

\[
 (1,30,12,60,3),qquad
 |H_i|=3^i\quad(0\leq i\leq5).                                  \tag{1.3}
\]

Write \(s\) for state 1.  Direct multiplication-table readback gives

\[
 s^3=1,quad s\ne1,qquad
 g_i^{-1}sg_i=s\quad(i=1,\ldots,5).                             \tag{1.4}
\]

The five states in (1.3) generate Gamma, so (1.4) makes \(s\) central in
Gamma.  The four stored action rows for record 1 give

\[
 x^{-1}sx=s=xsx^{-1},qquad y^{-1}sy=s=ysy^{-1}.                 \tag{1.5}
\]

Since Gamma together with the marked lifts of \(x,y\) generates
\(\Delta_0\), equations (1.4)--(1.5) imply

\[
 \boxed{C:=\langle s\rangle\cong C_3,qquad C\leq Z(\Delta_0).} \tag{1.6}
\]

This is stronger than inferring centrality from the first step of a
subnormal PC chain: that inference alone would be invalid.  Equation (1.6)
uses the literal conjugates by every PC generator and both marked actors.

Let \(w\in F(x,y)\) be the source word for state 1.  Frozen readback gives

```text
w                 = correction record 1
length(w)         = 68
exponent pair(w)  = (24,0)
w                 = v^2 as a freely reduced word
v                 = correction record 2, length 34
rho(w)            = s, rho(v)=s^2.
```

The first internal PC relator is literally

\[
 \boxed{r_1=w^3},qquad |r_1|=204,qquad
 \operatorname{exp}(r_1)=(72,0).                               \tag{1.7}
\]

There is no collected correction factor on the right of (1.7), because the
third power of state 1 is the identity normal form.

As an independent component check, the q3 PC model evaluates record 1 at

\[
 s_3=(0,0,0,1),                                                 \tag{1.8}
\]

whereas the PB3 braid centre used by v401 is

\[
 z_3=(1,1,1,0).                                                 \tag{1.9}
\]

Both are central of order three and \(\langle s_3\rangle\cap
\langle z_3\rangle=1\).  Thus the new central cycle is not the braid-centre
cycle already removed by v401.

## 2. Fox factorization of seed 1

Put \(k=\mathbf F_3\) and \(\Lambda=k[\Delta_0]\).  In the frozen
left-prefix Fox convention,

\[
 J(uv)=J(u)+\rho(u)J(v).                                       \tag{2.1}
\]

Using \(\rho(w)=s\) and (1.7),

\[
 \boxed{J(r_1)=J(w^3)=(1+s+s^2)J(w).}                          \tag{2.2}
\]

Write

\[
 N_C=1+s+s^2.
\tag{2.3}
\]

In characteristic three,

\[
 N_C=(s-1)^2,qquad (s-1)N_C=s^3-1=0.                          \tag{2.4}
\]

For any source word \(d\), the relator identity \(\rho(r_1)=1\) gives

\[
 J(dr_1d^{-1})=\rho(d)J(r_1)=\rho(d)N_CJ(w).                   \tag{2.5}
\]

Because \(s\) is central, \(sN_C=N_C\).  Hence

\[
 J((dw^j)r_1(dw^j)^{-1})=J(dr_1d^{-1})qquad(j=0,1,2).         \tag{2.6}
\]

Equation (2.6) is an equality of actual Fox columns, not a probabilistic
collision or a short-word heuristic.

## 3. Seven occurrences and the normalized exponent coordinate

Let \(V_1\) be the full separately tagged eleven-occurrence seed-1 row in the
partial boundary quotient \(\bar U\) of v405.  Every occurrence substitution,
fixed prefix translation, sign, v401/v402 normal map, and physical aggregation
is equivariant for the common diagonal source action.  Therefore (2.2)--(2.6)
hold occurrence by occurrence and survive all those maps.

One qualification is load-bearing.  The A0 row also retains the normalized
exponent pair.  From (1.7),

\[
 \eta(r_1)=\left(72/18,0\right)=(1,0)\in k^2.                  \tag{3.1}
\]

The diagonal group acts trivially on this summand.  Thus the full row is not
obtained by multiplying an *admissible extended row for* \(w\) by \(N_C\):
\(w\) itself does not have exponent pair divisible by 18, and \(N_C\) acts as
zero on a trivial characteristic-three summand.  The correct formula is

\[
 dV_1=\bigl(\rho(d)N_CJ_{\rm occ}(w),\ (1,0)\bigr),            \tag{3.2}
\]

with all quotient/prefix maps understood in the first component.
Nevertheless \(sV_1=V_1\), because \(sN_C=N_C\) on the Fox part and the
exponent part is trivial.  Consequently the complete seed-1 orbit map factors
canonically as

\[
 \boxed{
 k[\Delta_0/C]\longrightarrow\bar U,qquad
 \bar d\longmapsto dV_1.}                                    \tag{3.3}
\]

For a coefficient \(\lambda=\sum a_dd\), the exponent component of its
image is \((\sum a_d,0)\).  This augmentation term must be retained in every
MEMBER replay; deleting it would change A0.

Equivalently, as a \(\Lambda\)-cyclic module,

\[
 \Lambda(s-1)\subseteq\operatorname{Ann}_\Lambda(V_1),qquad
 \Lambda V_1\text{ is a quotient of }k[\Delta_0/C].            \tag{3.4}
\]

It may have a larger annihilator.  No freeness or injectivity assertion is
made here.

## 4. Exact norm module and the smaller membership equation

Choose one representative of each coset of \(C\) in \(\Delta_0\).  Since
\(C\) is central,

\[
 \Lambda=\bigoplus_{t\in\Delta_0/C}t,k[C].                    \tag{4.1}
\]

On every regular \(k[C]\)-summand,

\[
 \operatorname{im}N_C=\ker(s-1)=kN_C,qquad
 \ker N_C=(s-1)k[C].                                         \tag{4.2}
\]

Hence

\[
 \Lambda N_C=\Lambda^C\cong k[\Delta_0/C],qquad
 \ker(\Lambda\xrightarrow{\cdot N_C}\Lambda)=\Lambda(s-1).  \tag{4.3}
\]

Now let \(R\) contain the complete orbit images of compact seeds 2--44 and
the remaining six physical action families, and pass to

\[
 \mathcal Y=\bar Z/R.                                         \tag{4.4}
\]

Write \(v\) for the image of \(V_1\) and \(t\) for the image of the A0
target.  The residual A0 question is exactly the single finite cyclic
membership problem

\[
 \boxed{-t\in k[\Delta_0/C]v.}                                \tag{4.5}
\]

Thus no seed-1 computation may enumerate all \(357{,}128{,}352\) marked
conjugators.  Its exact registered universe has at most

\[
 |\Delta_0/C|=119{,}042{,}784                                \tag{4.6}
\]

distinct columns, and actor paths differing by \(w\) or \(w^2\) are literal
duplicates after replay.  More importantly, (4.5) is a principal-left-ideal
problem, so it can be attacked by the module structure rather than by a
radius/rank scan.

The dual form is equally exact.  For \(\lambda\in\mathcal Y^*\), define

\[
 \mathcal C_\lambda(\bar d)=\lambda(dv).                       \tag{4.7}
\]

Then

\[
 -t\in k[\Delta_0/C]v
 \quad\Longleftrightarrow\quad
 \lambda(t)=0\text{ for every }\lambda
 \text{ with }\mathcal C_\lambda=0.                           \tag{4.8}
\]

Unlike a truncated candidate search, an identically zero correlation
function in (4.7) is a complete seed-1 annihilation statement.

## 5. Further PB3 reduction on the live branch

In either PB3 physical block, v401 first quotients by the independent braid
centre \(\langle z_3\rangle\).  By (1.8)--(1.9), \(s_3\) still acts freely in
the regular `b` and `c` coordinate modules indexed by
\(H/\langle z_3\rangle\).  Those modules decompose into three-point
\(s_3\)-orbits, and (4.2) gives

\[
 \operatorname{im}N_{s_3}=\ker(s_3-1)                         \tag{5.1}
\]

on each such coordinate module.  Hence the seed-1 PB3 `b` component is
represented by one coefficient per quotient

\[
 H/\langle z_3,s_3\rangle,                                   \tag{5.2}
\]

not by three separate physical entries.  A direct extraction from the
rank-43 profile checkpoint sees exactly this shape in block 1: its 168
seed-1 `b` entries form 56 equal-coefficient triples.  This numerical pattern
is supporting candidate evidence; equation (5.1), not that observation, is
the paper justification.

The rank-143 profile reports that the current stored functional has support
only in PB3 block-1 `b` (44 support keys), with zero exponent and tau
coefficients.  Subject to the chronological-dual audit of Task534, its
seed-1 correlation can therefore be computed wholly in the doubly quotiented
module (5.2).  No PB4 coordinate and no normalized-exponent term contributes
to that particular pairing.

## 6. What is and is not closed

The 100 accepted literal sources all use seed 1, coordinate 0 and exact
exponent pair `(72,0)`.  Equations (1.7)--(5.2) explain why this is a coherent
single cyclic lane rather than 100 unrelated accidents.  They also give the
correct next paper target:

\[
 \boxed{
 \text{compute the principal left ideal generated by the projected }
 J_b(w)\text{ in }k[H/\langle z_3,s_3\rangle],
 \text{ and test the projected }t.}                            \tag{6.1}
\]

The rank-43 extraction rules out the unit shortcut.  The 168 entries are 56
three-point orbits: 28 quotient coefficients are (1), and 28 are (2).
Consequently the augmentation of the projected coefficient is

\[
 28+2\cdot 28=84=0\quad\hbox{in }\mathbf F_3.                 \tag{6.2}
\]

Augmentation is a unital ring homomorphism, so a unit must have nonzero
augmentation.  Thus the coefficient in (6.1) is **not** a unit.  The only
remaining seed-1 route is genuine membership in its nonunit principal left
ideal (or an equivalent direct relation-module identity); 100 rank rises and
centrality alone do not establish that membership.  Fable's independent
coarse obstruction now gives the stronger conclusion that this membership
cannot solve the complete A0 target, because the whole seed-1 lane is blind
to a surviving coarse functional; that bridge is recorded separately rather
than silently promoted here.

```text
SEED 1 = CENTRAL C3 POWER RELATION:          PAPER REDUCTION / TASK535 AUDIT
FULL SEED-1 ORBIT FACTORS THROUGH Delta0/C:  PAPER PROOF
NORMALIZED EXPONENT AUGMENTATION TERM:       RETAINED EXACTLY
PB3 z3-THEN-s3 DOUBLE ORBIT QUOTIENT:         PAPER PROOF
RANK143 STORED DUAL ANNIHILATION:             TASK534 DUAL_ORDER_SOUND
PRINCIPAL-IDEAL TARGET MEMBERSHIP (6.1):      OPEN
A0 ACTUAL COMMON:                             0/1
COMPATIBLE LIFT / FAKE / IHARA:               NOT DECLARED
```

`R07_A0_SEED1_CENTRAL_C3_NORM_REDUCTION_V435_PAPER_CANDIDATE`
