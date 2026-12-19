# R07 uniform prime-to-3 extension lift v20

Author: Sol / 2026-08-25

Status: paper-proof candidate; `verified=false`, `cross_checked=false`.

This note turns the exponent $10$ in v19 into an all-stage formula. The
single profinite word

$$
\boxed{F_{3'}:=f_b^{e_3}}
\tag{0.1}
$$

simultaneously lifts R07 through every compatible marked extension of the
$PSL(2,8)$ factor whose kernel has order prime to $3$. Applying the
four-forget theorem v19 gives compatible $B_4$ components at all such
stages.

Thus the scalar/relative strategy closes the entire prime-to-$3$
four-forget direction. The unresolved direction is genuinely $3$-primary
and coupled to the $PSL(2,8)$ factor.

## 1. Finite CRT form

Let

$$
S=PSL(2,8)
\tag{1.1}
$$

and let

$$
1\longrightarrow K\longrightarrow \widetilde S
\stackrel{\rho}{\longrightarrow}S\longrightarrow1
\tag{1.2}
$$

be a compatible finite marked quotient: the marked generators of
$\widetilde S$ map to the pinned marked generators of $S$. Assume that
$K$ has exponent $e$ with

$$
\gcd(e,3)=1.
\tag{1.3}
$$

Take an explicit R07 base word from v12--v13,

$$
f_b=\chi[A_b,S_0], \qquad
q_{G_{36}\times S\times C_3}(f_b)=(g_{07},1,0),
\tag{1.4}
$$

where the symbol $S_0$ in the commutator formula is the free word used
there, not the finite simple group in (1.1).

The image $h=q_{\widetilde S}(f_b)$ lies in $K$, because its $S$ image is
the identity. Choose an integer $n_e$ satisfying

$$
n_e\equiv1\pmod9, \qquad n_e\equiv0\pmod e.
\tag{1.5}
$$

Such an integer exists by (1.3). Then

$$
h^{n_e}=1, \qquad g_{07}^{n_e}=g_{07}.
\tag{1.6}
$$

Therefore

$$
\boxed{
q_{G_{36}\times\widetilde S\times C_3}(f_b^{n_e})
=(g_{07},1,0).}
\tag{1.7}
$$

Let

$$
Q_{\widetilde S}:=
\operatorname{im}\bigl(
F\longrightarrow G_{36}\times\widetilde S\times C_3
\bigr)
\tag{1.8}
$$

be the marked image (it is the full product whenever the three factors have
no common nontrivial quotient). The pair
$(m,f)=(0,f_b^{n_e})$ is a settled $B_3$ shadow in
$Q_{\widetilde S}$: the $G_{36}$ coordinate is exactly R07 and the other
two coordinates are the identity shadow. Both hexagons hold
coordinatewise. The coordinatewise induced map preserves
$Q_{\widetilde S}$; it is injective as a restriction of the product
automorphism, hence bijective because the group is finite.

### Theorem 1.1

Under (1.2)--(1.3), $f_b^{n_e}$ gives an exact R07 $B_3$ lift. The same
word gives an exact $B_4$ component in

$$
Q_{\widetilde S}^{,4}
\tag{1.9}
$$

under the four-forget quotient.

#### Proof

The $B_3$ assertion is (1.7), coordinatewise. The $B_4$ assertion is v19,
Theorem 3.1. $\square$

For the perfect extension $E$ of v19, Goursat gives the full marked product,
$e=2$, and the least positive simultaneous solution of (1.5) is
$n_e=10$, recovering $f_b^{10}$.

## 2. One profinite exponent for all prime-to-3 kernels

Let

$$
e_3\in\widehat{\mathbf Z}=\prod_p\mathbf Z_p
\tag{2.1}
$$

be the idempotent with $3$-adic coordinate $1$ and every other primary
coordinate zero. For every finite group element $h$ of order prime to
$3$,

$$
h^{e_3}=1,
\tag{2.2}
$$

while for the order-nine element $g_{07}$,

$$
g_{07}^{e_3}=g_{07}.
\tag{2.3}
$$

Consequently the single word $F_{3'}=f_b^{e_3}$ satisfies

$$
q_{G_{36}\times\widetilde S\times C_3}(F_{3'})
=(g_{07},1,0)
\tag{2.4}
$$

for every compatible extension (1.2) with $3'$ kernel.

### Theorem 2.1 (uniform $3'$ four-forget lift)

For any inverse system of compatible marked extensions

$$
\{\widetilde S_i\twoheadrightarrow S\}_i
\tag{2.5}
$$

whose kernels are finite $3'$ groups, the one profinite word
$F_{3'}=f_b^{e_3}$ gives:

1. the exact R07 marked value at every stage;
2. a settled $B_3$ shadow at every stage;
3. an ordered-pentagon $B_4$ component in every four-forget product; and
4. compatibility under every reduction in the system.

#### Proof

Equations (2.2)--(2.4) prove the first two statements. V19 proves the third.
All components are evaluations of one word, so reduction compatibility is
automatic. $\square$

## 3. Exact boundary: why the next obstruction is 3-primary

If the kernel exponent is divisible by $3$, the congruences

$$
n\equiv1\pmod9, \qquad n\equiv0\pmod3
\tag{3.1}
$$

are incompatible. Hence the scalar annihilation used above cannot cross a
nontrivial $3$-primary kernel. This is not a weakness of the chosen
integer; it is the exact local obstruction to the scalar method.

The first lower-central $3$-primary gate is nevertheless positive: v15--v16
prove

$$
\operatorname{rank}_{\mathbf F_3}\mathcal D_5=5
\tag{3.2}
$$

and hence the existence of an integral class-five correction preserving the
R07 mark. What remains open is not that first Lie-algebra gate, but a
compatible cofinal correction through $3$-primary extensions whose ambient
quotients already carry the $PSL(2,8)$ factor.

Combining v18--v20 gives the current sharp localization:

$$
\boxed{
\begin{array}{l}
\text{all quotients without a }PSL(2,8)\text{ factor: passed (v18)},\\
\text{all four-forget }PSL(2,8)\text{ extensions with }3'\text{ kernel:
passed (v20)},\\
\text{first degree-five }3\text{-primary correction: passed (v16)},\\
\text{cofinal }PSL(2,8)\text{-coupled }3\text{-primary tower: open.}
\end{array}}
\tag{3.3}
$$

An infinite compatible branch in the last line would produce the desired
Ihara witness. A complete empty typed fibre in that line would prove the
corresponding branch fake.

The theorem is deliberately limited to compatible marked extensions and
their four-forget $B_4$ components. It does not claim that every arbitrary
prime-to-$3$ chief step below an already nonsolvable $B_4$ quotient is of
this form.
