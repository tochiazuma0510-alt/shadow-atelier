# The full ambient lower-central Brunnian kernel of $PB_4$ v30

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

Let

$$
B=\operatorname{Brun}_4
=\bigcap_{i=1}^4\ker(d_i:PB_4\to PB_3),
\qquad \Gamma_r=\gamma_rPB_4.
\tag{0.1}
$$

The phrase "graded Brunnian layer" must use the filtration induced from
$PB_4$, rather than the intrinsic lower central series of $B$.  Define

$$
\operatorname{br}^{PB_4}_r(B)
:=
\frac{(B\cap\Gamma_r)\Gamma_{r+1}}{\Gamma_{r+1}}
\leq \operatorname{gr}_rPB_4.
\tag{0.2}
$$

Put

$$
a=x_{14},\qquad b=x_{24},\qquad c=x_{34},
\tag{0.3}
$$

and let $L_{i,j,k}(a,b,c)$ denote the integral multihomogeneous component
of the free Lie ring in which $a,b,c$ occur respectively $i,j,k$ times.
The main result is

$$
\boxed{
\operatorname{br}^{PB_4}_r(B)
=
\ker\left(
\operatorname{gr}_rPB_4
\stackrel{\Delta_r}{\longrightarrow}
(\operatorname{gr}_rPB_3)^4\right)
=
\bigoplus_{\substack{i,j,k\geq1\\i+j+k=r}}
L_{i,j,k}(a,b,c).}
\tag{0.4}
$$

Here $\Delta_r=((d_1)_*,(d_2)_*,(d_3)_*,(d_4)_*)$.  Formula (0.4) is
integral and holds in every degree $r\geq1$, with the right side understood
as zero when $r<3$.

Thus v28 and v29 are the first two consequences of one uniform statement:
the first nonzero layer is degree three, where it has rank two.

## 1. Fadell--Neuwirth coordinates

Forgetting strand four gives the almost-direct product

$$
PB_4\cong F(a,b,c)\rtimes PB_3.
\tag{1.1}
$$

The $PB_3$ action on the abelianization of the free fibre is trivial.
The commutator proof of the integral almost-direct lower-central lemma in
v12 does not use freeness of the acting group for the splitting itself.
It therefore gives, for every $r$,

$$
\operatorname{gr}_rPB_4
\cong L_r(a,b,c)\oplus\operatorname{gr}_rPB_3.
\tag{1.2}
$$

The deletion $d_4$ kills the first summand and is the identity on the
second summand.  Consequently an element in $\ker\Delta_r$ has zero
$PB_3$ component and lies in $L_r(a,b,c)$.

For $r\geq2$, the central degree-one factor of $PB_3$ has disappeared and

$$
\operatorname{gr}_rPB_3\cong L_r(u,v).
\tag{1.3}
$$

On the fibre summand, the other three deletions are, up to relabelling and
an integral change of the two target generators,

$$
\begin{array}{c|c}
\text{deletion}&L(a,b,c)\longrightarrow L(u,v)\\ \hline
d_1&a\mapsto0,\quad(b,c)\mapsto(u,v)\\
d_2&b\mapsto0,\quad(a,c)\mapsto(u,v)\\
d_3&c\mapsto0,\quad(a,b)\mapsto(u,v).
\end{array}
\tag{1.4}
$$

The possible signs caused by the relabelling are automorphisms of the
target free Lie ring and do not change a kernel.

## 2. The integral kernel in every degree

The free Lie ring has the direct multigrading

$$
L_r(a,b,c)
=
\bigoplus_{i+j+k=r}L_{i,j,k}(a,b,c),
\qquad i,j,k\geq0.
\tag{2.1}
$$

Setting $a=0$ kills exactly the summands with $i>0$ and is injective on
the direct sum of those with $i=0$.  Hence

$$
\ker(a\mapsto0)
=\bigoplus_{\substack{i>0\\i+j+k=r}}L_{i,j,k}.
\tag{2.2}
$$

Intersecting the three analogous kernels gives

$$
\bigcap_{\ell\in\{a,b,c\}}\ker(\ell\mapsto0)
=
\bigoplus_{\substack{i,j,k\geq1\\i+j+k=r}}L_{i,j,k}.
\tag{2.3}
$$

Equations (1.2)--(1.4) prove, for $r\geq2$,

$$
\ker\Delta_r
=
\bigoplus_{\substack{i,j,k\geq1\\i+j+k=r}}L_{i,j,k}.
\tag{2.4}
$$

In degree one the four-deletion map is injective: every linking-number
coordinate $e_{ij}$ survives after deleting either of the two strands not
in $\{i,j\}$.  Thus (2.4), with both sides zero, also holds for $r=1$.

For $r\geq2$ the proof supplies more than the kernel.  The summands whose
support is exactly $\{a,b\}$, $\{a,c\}$, and $\{b,c\}$ map isomorphically
to the $d_3,d_2,d_1$ targets respectively, while the base summand maps
isomorphically to the $d_4$ target.  Under $d_1,d_2,d_3$ that base
summand factors through $PB_2$; its image is therefore zero in degrees
$r\geq2$.  Consequently

$$
0\longrightarrow\ker\Delta_r
\longrightarrow\operatorname{gr}_rPB_4
\stackrel{\Delta_r}{\longrightarrow}
(\operatorname{gr}_rPB_3)^4
\longrightarrow0
\tag{2.5}
$$

is an integrally split exact sequence.

## 3. Every kernel class is represented by a literal Brunnian braid

It remains to distinguish the kernel of the graded deletion map from the
graded image of the literal group kernel $B$.

Choose a multihomogeneous Hall basis of $L_r(a,b,c)$.  Every basis
commutator in the right side of (2.4) contains all three letters.  Replace
its Lie brackets by group commutators with the same bracketing.  The
resulting word lies in $\gamma_rF(a,b,c)$.

It is also Brunnian.  Deleting strand four kills all three fibre letters.
Deleting strand one, two, or three sets respectively $a,b,c$ equal to the
identity.  In a nested commutator, killing any leaf kills the bracket
containing it and then every bracket on the path to the root.  Since each
of $a,b,c$ occurs, every deletion kills the whole word.

The class of this group commutator modulo $\Gamma_{r+1}$ is the chosen Hall
commutator.  Products and integral powers realize every integral linear
combination in (2.4).  Hence

$$
\ker\Delta_r
\subseteq\operatorname{br}^{PB_4}_r(B).
\tag{3.1}
$$

The reverse inclusion follows directly from $d_i(B)=1$ for all $i$.
This proves (0.4), including integral saturation; no passage to
$\mathbf Q$ or reduction modulo a prime is involved.

## 4. Closed rank formula

Let

$$
W_s(r)=\frac1r\sum_{d\mid r}\mu(d)s^{r/d}
\tag{4.1}
$$

be the Witt rank of degree $r$ in the free Lie ring on $s$ letters.  By
inclusion--exclusion on the three supports, (0.4) gives

$$
\boxed{
\operatorname{rank}\operatorname{br}^{PB_4}_r(B)
=W_3(r)-3W_2(r)+3W_1(r).}
\tag{4.2}
$$

Since $W_1(r)=0$ for $r\geq2$, the first values are

$$
\begin{array}{c|rrrrrr}
r&1&2&3&4&5&6\\ \hline
\operatorname{rank}\operatorname{br}^{PB_4}_r(B)
&0&0&2&9&30&89.
\end{array}
\tag{4.3}
$$

For $r\geq2$, rank additivity in (2.5) is the identity

$$
\bigl(W_3(r)-3W_2(r)\bigr)+4W_2(r)
=W_3(r)+W_2(r)
=\operatorname{rank}\operatorname{gr}_rPB_4.
\tag{4.4}
$$

## 5. Compression of the pentagon target

Let $H_r^{\mathbf Z}$ be the common integral homogeneous hexagon kernel in
degree $r$:

$$
H_r^{\mathbf Z}
=\ker(1+\theta_*)\cap\ker(1+\tau_*+\tau_*^2)
\subseteq L_r(x,y).
\tag{5.1}
$$

BRUN-DEF says that once the two hexagons hold, every deletion of the
ordered pentagon defect is trivial.  Linearizing that identity in degree
$r\geq2$ therefore gives an integral map

$$
\boxed{
P_r:H_r^{\mathbf Z}\longrightarrow
\operatorname{br}^{PB_4}_r(B),}
\tag{5.2}
$$

rather than merely a map to the whole $\operatorname{gr}_rPB_4$.  Thus the
pentagon rows outside the full-support summand are forced by the hexagon
rows and carry no independent obstruction.

In degree five,

$$
\operatorname{rank}\operatorname{gr}_5K(0,5)
=W_3(5)+W_2(5)=48+6=54,
\tag{5.3}
$$

where removing the central full-twist factor does not change degrees
$r\geq2$.  But the exact Brunnian target has rank

$$
W_3(5)-3W_2(5)=48-18=30.
\tag{5.4}
$$

The remaining $24=4W_2(5)$ coordinates are deletion-visible and vanish
identically after the hexagons are imposed.  Consequently the degree-five
calculation of v16 may be viewed in a $30$-row integral target.  Its
certificate

$$
[AABAC]P_5(W)=2
\tag{5.5}
$$

lies in multidegree $(3,1,1)$ and hence in precisely the full-support
Brunnian summand identified here.

Likewise, v12's statement

$$
D(f_{07}^{(4)})\in\gamma_5PB_4
\tag{5.6}
$$

means that the R07 jet kills all $2+9=11$ possible Brunnian coordinates in
degrees three and four before meeting the first live rank-$30$ ambient
layer.

## 6. Boundary

Formula (0.4) computes every Brunnian layer seen by the lower central
series of $PB_4$.  It does not assert that this lower-central filtration is
cofinal in the finite-index topology of $B$, and it does not absorb an
arbitrary element of the rank in (4.2) by a two-generator correction.

In particular, it does not remove the arbitrary finite Brunnian chief
factors isolated in v25.  Its exact contribution to the explicit-lift
program is narrower and useful: at each nilpotent stage it identifies the
literal integral target of the pentagon correction and removes every
deletion-visible row before any saturation calculation is attempted.
