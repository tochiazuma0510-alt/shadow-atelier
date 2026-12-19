# R07 actual pointed-row sign / full-cokernel bridge v239

Author: Sol / 2026-08-28

Status: paper interface theorem.  This note identifies, without overloading
the symbol `e1`, the exact rows supplied by the task193 affine successor and
the rows required by the v214/v238 pointed gate.  The corrected task193 defect
is the negative of the pointed residual, while the original target is a row
in the full Fox cokernel and need not be a cycle at the upper shadow.  The
note fixes the minimal actual A5 adapter and supersedes any executable
contract which requires `D1(d1)=0`.  No actual task192/task193 production
receipt, pointed multiplier, compatible lift, fake certificate, or Ihara
witness is declared.  `verified=false`.

## 1. Keep the full cokernel and homology separately typed

Put \(k=\mathbf F_3\).  In each of the two PB3 blocks and the PB4 block,
let

\[
 C_{2,B,1}\xrightarrow{D_{2,B,1}}C_{1,B,1}
 \xrightarrow{D_{1,B,1}}C_{0,B,1}
\tag{1.1}
\]

be the complete cellular Fox complex over the first relative Frattini
shadow \(E_{B,1}\).  Keep the three printed blocks disjoint and define

\[
 \mathcal Z_1^{\rm full}
 =\bigoplus_{B=H1,H2,P}
   C_{1,B,1}/\operatorname{im}D_{2,B,1},
\tag{1.2}
\]

whereas the genuine second-rung defect module is the subspace

\[
 \mathcal H_1
 =\bigoplus_{B=H1,H2,P}
   \ker D_{1,B,1}/\operatorname{im}D_{2,B,1}
 \subseteq \mathcal Z_1^{\rm full}.
\tag{1.3}
\]

The inclusion in (1.3) is canonical because
\(D_{1,B,1}D_{2,B,1}=0\).  V145's \(\beta_1\) belongs to
\(\mathcal H_1\).  V214's two named rows \(d_1,e_1\), however, are first
formed in \(\mathcal Z_1^{\rm full}\).  Only the corrected residual row is
automatically in (1.3).

This distinction is load-bearing.  The relation words of the corrected word
are identities in \(E_{B,1}\), but the relation words of the uncorrected base
word need only be identities in \(E_{B,0}\).

## 2. Two literal words and one unambiguous raw-row map

Use the v225 notation

\[
 g_0=g_{760},\qquad a=c_{\rm exact},\qquad f=g_0a,
\tag{2.1}
\]

with the authenticated right-correction convention.  For any source word
\(w\), let

\[
 \mathscr D_1(w)=
 \bigl(
  [\delta R_{H1}(w)],
  [\delta R_{H2}(w)],
  [\delta R_P(w)]
 \bigr)\in\mathcal Z_1^{\rm full}
\tag{2.2}
\]

denote the three separately tagged raw Fox rows evaluated through the same
task193 affine-prefix arithmetic and reduced only by the complete translated
PB presentation boundary.  Formula (2.2) is meaningful even when a relation
word is not the identity in \(E_{B,1}\); in that case its endpoint is retained
rather than incorrectly forced to zero.

Define the actual upper direct-change row by the literal two-word difference

\[
 B_1a=\mathscr D_1(f)-\mathscr D_1(g_0).
\tag{2.3}
\]

This is the upper-shadow specialization of v225 (1.3).  It is a definition
through the frozen eleven A.18 occurrences, not an assertion that an arbitrary
nonlinear relation constructor is a homomorphism in \(w\).

## 3. Exact sign dictionary

There are three historically overloaded rows.  Give them distinct names:

\[
 \boxed{
 d_1^{\rm pt}:=-\mathscr D_1(g_0),
 \qquad
 e_1^{\rm pt}:=d_1^{\rm pt}-B_1a,
 \qquad
 e_1^{\rm aug}:=B_1a-d_1^{\rm pt}.}
\tag{3.1}
\]

The superscripts mean `pointed` and `augmented`; they are not additional
mathematical choices.

### Theorem 3.1 (TASK193 / V144 / V214 SIGN BRIDGE)

With (2.1)--(3.1),

\[
 \boxed{
 e_1^{\rm pt}=-\mathscr D_1(f),
 \qquad
 e_1^{\rm aug}=\mathscr D_1(f),
 \qquad
 e_1^{\rm aug}=-e_1^{\rm pt}.}
\tag{3.2}
\]

If an actual task193 production receipt is accepted for the same literal
word \(f\), then its three block-tagged raw rows satisfy

\[
 \boxed{
 \beta^{193}_1=\mathscr D_1(f)=e_1^{\rm aug},
 \qquad
 e_1^{\rm pt}=-\beta^{193}_1.}
\tag{3.3}
\]

#### Proof

Substitute (2.3) into (3.1), without changing the order of either term:

\[
\begin{aligned}
 e_1^{\rm pt}
 &=-\mathscr D_1(g_0)
   -\bigl(\mathscr D_1(f)-\mathscr D_1(g_0)\bigr)
  =-\mathscr D_1(f),\\
 e_1^{\rm aug}
 &=\bigl(\mathscr D_1(f)-\mathscr D_1(g_0)\bigr)
   +\mathscr D_1(g_0)
  =\mathscr D_1(f).
\end{aligned}
\tag{3.4}
\]

Task193 defines `beta1_H1`, `beta1_H2`, and `beta1_P` as the raw Fox rows
of the corrected relation words, with no leading minus sign.  This is exactly
(2.2) for \(f\), proving (3.3).  V144 defines its transverse error as
`correction change minus finer target`, which is the second formula in
(3.1).  V174/v214 use `signed target minus correction change`, which is the
first.  Hence the two conventions differ by precisely one minus sign.
\(\square\)

The equality (3.3) is blockwise.  It does not allow H1 and H2 to be merged,
even though they use the same PB3 presentation.

## 4. The correct endpoint tests

Fox's endpoint identity gives, blockwise,

\[
 \boxed{
 D_1d_1^{\rm pt}=1-R(g_0),
 \qquad
 D_1\beta^{193}_1=R(f)-1,
 \qquad
 D_1e_1^{\rm pt}=1-R(f).}
\tag{4.1}
\]

An accepted task192 word reaches the first relative Frattini shadow, so
\(R_B(f)=1\) in every \(E_{B,1}\).  Therefore

\[
 \beta^{193}_1,e_1^{\rm pt}\in\mathcal H_1.
\tag{4.2}
\]

There is no corresponding premise that \(R_B(g_0)=1\) in
\(E_{B,1}\).  In general

\[
 \boxed{d_1^{\rm pt}\in\mathcal Z_1^{\rm full},
 \quad D_1d_1^{\rm pt}\text{ is retained and need not vanish}.}
\tag{4.3}
\]

Thus a producer or checker must replay the first equality in (4.1), not
replace it by `D1(d1)=0`.  Requiring zero would either reject the genuine
original target or silently replace it by a different cycle.

### Corollary 4.1 (SUPERSEDED OLD ROW CONTRACT)

The `termwise D1=0 for both rows` requirement in the old task195/task196
contracts is invalid for \(d_1^{\rm pt}\).  Those tasks are not the current
v220 production path, and that clause must not be inherited by an A5 adapter.
The corrected word row still requires exact zero endpoint, while the base
row requires the literal nonzero endpoint in (4.1).

## 5. Relation between the two successor questions

V145's next-correction question is

\[
 \exists c\in A_1:\qquad B_1^{\rm corr}c=-\beta^{193}_1
 =e_1^{\rm pt}.
\tag{5.1}
\]

V214/v238 instead ask for the class-specific factorization

\[
 \exists\mu_1\in I_0:\qquad
 \mu_1d_1^{\rm pt}=e_1^{\rm pt},
\tag{5.2}
\]

together with the matching endpoint condition.  Equations (5.1) and (5.2)
have the same target row but different source domains:

\[
 A_1\xrightarrow{B_1^{\rm corr}}\mathcal H_1,
 \qquad
 I_0\xrightarrow{\mu\mapsto\mu d_1^{\rm pt}}
 \mathcal Z_1^{\rm full}.
\tag{5.3}
\]

Consequently an arbitrary positive solve of (5.1) does not manufacture a
multiplier in (5.2), and an arbitrary failure of a bounded search in one
domain says nothing about the other.  The point of the relative-dihedral /
pointed route is precisely to seek the stronger structured factorization
(5.2).  Once its coefficient is compiled to a literal roof-fibre word-pair
and the universal boundary identity is replayed, v191 and v174 promote that
structured factorization to all relative pro-3 rungs.

## 6. Minimal actual A5 row adapter

After positive actual inputs exist, the row adapter is deterministic:

1. authenticate the exact common triple \((g_0,a,f)\) and the accepted
   task193 receipt for that same \(f\);
2. independently reconstruct \(\mathscr D_1(f)\) and compare it blockwise
   with all three task193 `beta1` rows;
3. evaluate the three relation words of \(g_0\) through the same affine
   prefixes, allowing nonidentity terminal affine values, and form
   \(d_1^{\rm pt}=-\mathscr D_1(g_0)\);
4. form \(B_1a\) by the literal difference (2.3) and replay both
   \(e_1^{\rm pt}=d_1^{\rm pt}-B_1a\) and
   \(e_1^{\rm pt}=-\beta^{193}_1\);
5. replay all three identities in (4.1), with complete boundary ancestry and
   no H1/H2 key collision; and
6. export the two rows in \(\mathcal Z_1^{\rm full}\), the embedded cycle
   certificate for \(e_1^{\rm pt}\), and their common diagonal action.

The adapter needs task193's arithmetic and an actual positive word, but it
does not need a second correction search or a complete \(\Delta_1\) state
roster.  The word-independent A4 kernel basis then supplies the generators of
\(I_0\), and A2/A3 supply the projected endpoint package and its seed.

## 7. Consequence for the v238 affine slice

Let an A3 pass return the literal lift \(\kappa_0\in I_0\) fixed in v238 and
put

\[
 \Phi(\kappa)=C(\kappa\odot w),\qquad H=\ker\Phi.
\tag{7.1}
\]

The correctly typed pointed residual for the sliced A5 test is now

\[
 \boxed{
 r_0=e_1^{\rm pt}-\kappa_0d_1^{\rm pt}
     =-\beta^{193}_1-\kappa_0d_1^{\rm pt}.}
\tag{7.2}
\]

Therefore v238's criterion is exactly

\[
 \boxed{r_0\in Hd_1^{\rm pt}.}
\tag{7.3}
\]

No sign choice remains at execution time.  A positive ancestry gives
\(\mu_1=\kappa_0+\theta\); a separating dual for (7.3) excludes every
endpoint-compatible pointed multiplier for this fixed lower word.  The fact
that \(d_1^{\rm pt}\) may have nonzero endpoint causes no type failure:
(7.3) is computed in the full cokernel, and the coefficient equation itself
forces the resulting product to equal the cycle \(e_1^{\rm pt}\).

## 8. Fixed frontier

```text
TASK193 RAW DEFECT = V144 AUGMENTED ERROR:          PAPER PROOF
V214 POINTED RESIDUAL = -TASK193 RAW DEFECT:       PAPER PROOF
ORIGINAL d1 LIVES IN FULL FOX COKERNEL:             PAPER PROOF
D1(d1)=0 REQUIREMENT:                              REJECTED / SUPERSEDED
V145 GENERAL PREIMAGE VS POINTED MULTIPLIER:       TYPE-SEPARATED
DETERMINISTIC ACTUAL A5 ROW ADAPTER:               PAPER CONTRACT
ACTUAL TASK192 / TASK193 POSITIVE INPUTS:           NOT AVAILABLE
ACTUAL d1/e1 ROW PACKAGE:                          NOT COMPUTED
ACTUAL V238 SLICE MEMBERSHIP / mu1:                NOT COMPUTED
COMPATIBLE COFINAL LIFT / FAKE / IHARA WITNESS:    NOT CONSTRUCTED
```

`R07_ACTUAL_POINTED_ROW_SIGN_COKERNEL_BRIDGE_V239_PAPER_GRADE`
