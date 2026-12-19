# The Brunnian kernel of $PB_4$ starts exactly in depth three v28

Author: Sol / 2026-08-25

Status: paper-proof candidate; verified=false, cross_checked=false.

V24 proves that the four-forget kernels are not cofinal because they all
kill the nontrivial Brunnian subgroup.  This note determines the first
lower-central depth at which that missing direction can occur:

$$
\boxed{\operatorname{Brun}_4\leq\gamma_3PB_4,
\qquad
\operatorname{Brun}_4\not\leq\gamma_4PB_4.}
\tag{0.1}
$$

Consequently every nilpotent $PB_4$ window of class at most two kills the
whole Brunnian subgroup and factors through the four-deletion image.
Class three is the first depth at which a genuinely new $B_4$ direction
can appear.

## 1. The degree-one kernel is zero

Put

$$
B=\operatorname{Brun}_4
=\bigcap_{i=1}^4\ker(d_i:PB_4\to PB_3).
\tag{1.1}
$$

The abelianization of $PB_4$ is free abelian on the six linking-number
classes

$$
e_{ij},\qquad1\leq i<j\leq4.
\tag{1.2}
$$

Fix a pair $\{i,j\}$ and choose one of the other two strands $k$.  Deleting
$k$ preserves the $e_{ij}$ coordinate.  If $b\in B$, then $d_k(b)=1$, so
the $e_{ij}$ coordinate of $b$ is zero.  This works for all six pairs.
Hence

$$
B\leq[PB_4,PB_4]=\gamma_2PB_4.
\tag{1.3}
$$

## 2. The degree-two deletion map is injective

Forget strand four.  The Fadell--Neuwirth splitting is

$$
PB_4\cong F(a,b,c)\rtimes PB_3,
\qquad
a=x_{14},\quad b=x_{24},\quad c=x_{34}.
\tag{2.1}
$$

The pure-braid action on the abelianization of the free fibre is trivial.
The almost-direct lower-central splitting therefore gives

$$
\operatorname{gr}_2PB_4
\cong\operatorname{gr}_2F(a,b,c)\oplus\operatorname{gr}_2PB_3.
\tag{2.2}
$$

An integral basis is

$$
\begin{aligned}
u_{124}&=[x_{14},x_{24}]=[a,b],&
u_{134}&=[x_{14},x_{34}]=[a,c],\\
u_{234}&=[x_{24},x_{34}]=[b,c],&
u_{123}&=[x_{12},x_{23}].
\end{aligned}
\tag{2.3}
$$

Indeed the first three elements are the standard basis of
$\operatorname{gr}_2F_3$, while the last is the standard generator of
$\operatorname{gr}_2PB_3\cong\mathbf Z$.

For each three-element subset $I\subset\{1,2,3,4\}$, deletion of the
complementary strand sends $u_I$ to a generator of
$\operatorname{gr}_2PB_3$.  It kills the other three displayed basis
elements.  Explicitly, up to the harmless sign caused by renumbering,

$$
\begin{array}{c|rrrr}
&u_{123}&u_{124}&u_{134}&u_{234}\\ \hline
d_4&1&0&0&0\\
d_3&0&1&0&0\\
d_2&0&0&1&0\\
d_1&0&0&0&1.
\end{array}
\tag{2.4}
$$

Here each $1$ denotes the integral generator of the corresponding copy of
$\operatorname{gr}_2PB_3$.  Thus

$$
\boxed{
\prod_{i=1}^4(d_i)_*:
\operatorname{gr}_2PB_4\longrightarrow
\bigl(\operatorname{gr}_2PB_3\bigr)^4
\text{ is an integral isomorphism}.}
\tag{2.5}
$$

If $b\in B$, (1.3) gives $b\in\gamma_2PB_4$, and all four degree-two
images of $b$ vanish.  Equation (2.5) makes its degree-two class zero.
Therefore

$$
\boxed{B\leq\gamma_3PB_4.}
\tag{2.6}
$$

## 3. Sharpness

Consider the explicit word

$$
b_4=[[x_{14},x_{24}],x_{34}]=[[a,b],c].
\tag{3.1}
$$

Deleting strand four kills all three letters.  Deleting strand one, two,
or three kills respectively $a$, $b$, or $c$.  Hence

$$
b_4\in B.
\tag{3.2}
$$

In the free fibre $F(a,b,c)$, the class of $[[a,b],c]$ is a nonzero basic
commutator in $\operatorname{gr}_3F_3$.  The almost-direct splitting used
in (2.2) holds in every degree, so

$$
\operatorname{gr}_3F_3\longrightarrow\operatorname{gr}_3PB_4
\tag{3.3}
$$

is injective.  Consequently

$$
b_4\notin\gamma_4PB_4.
\tag{3.4}
$$

Equations (2.6) and (3.4) prove (0.1).

## 4. Consequences for finite windows

Let $J\triangleleft B_4$ be a finite-index subgroup of $PB_4$ and put
$R_J=PB_4/J$.

### Corollary 4.1

If $R_J$ is nilpotent of class at most two, then

$$
B\leq J.
\tag{4.1}
$$

Hence $R_J$ is a quotient of

$$
PB_4/B
\cong
\operatorname{im}\left(
PB_4\stackrel{(d_1,d_2,d_3,d_4)}
\longrightarrow PB_3^4\right).
\tag{4.2}
$$

#### Proof

A class-two quotient kills $\gamma_3PB_4$, which contains $B$ by (2.6).
The factorization (4.2) is the first-isomorphism statement of v25.
$\square$

### Corollary 4.2

For every $f\in[F_2,F_2]$, BRUN-DEF and (2.6) give

$$
D(f)\in\gamma_3PB_4.
\tag{4.3}
$$

Thus the ordered pentagon is automatic in every class-two $PB_4$ quotient.
The first possible lower-central pentagon obstruction is in class three.

This statement concerns the ambient Brunnian support.  For the explicit
R07 jet, v12 proves additional cancellation: its pentagon defect vanishes
through class four, and v16 treats the first live degree-five arithmetic
gate.  There is no conflict between those stronger branch-specific facts
and the universal depth-three bound (4.3).

## 5. Boundary

The depth theorem does not make class-three or higher nilpotent windows
cofinal among all finite $B_4$ windows.  Nor does it prove that every
degree-three Brunnian element is an allowed pentagon correction.

Its exact contribution to the v25 normal form is:

$$
\boxed{
\begin{array}{c|c}
\text{finite window}&\text{Brunnian layer}\\ \hline
\text{nilpotency class }\leq2&\text{zero, hence four-forget is complete}\\
\text{nilpotency class }\geq3&\text{may be nonzero; the bound is sharp.}
\end{array}}
\tag{5.1}
$$
