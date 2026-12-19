# R07 A0: explicit normalized-kernel words (v459)

Author: Sol / 2026-09-03

Status: candidate paper theorem strengthening v458.  It replaces the two
existential preimages in v458 by two literal words assembled from the pinned
nineteen-relator presentation of `Q0`.  It proves no physical terminal and
declares no A0, COMMON, compatible lift, fake, or Ihara witness.
`verified=false`.

## 1. Pinned setting

Let

\[
 F=F(x,y),\qquad \Theta:F\twoheadrightarrow\Delta,
 \qquad \Omega=\ker\Theta .                         \tag{1.1}
\]

The full coarse quotient is

\[
 Q_0=\Delta/\Gamma,\qquad
 \Omega_0=\ker(F\to Q_0),\qquad
 \Gamma=\Theta(\Omega_0)\cong\Omega_0/\Omega .     \tag{1.2}
\]

The complete raw presentation words `q_1,...,q_19` are the roster in
`scratchpad/a0_v2_words.json`, whose canonical roster digest is

```text
dcb8ce42c8324b0ce2a5018007f3d664da5568ee73182758a9f358deba84bc2a
```

Every `q_j` is in `Omega_0`; the independent reconstruction in
`scratchpad/a0_v2_words.py` evaluates all nineteen words to the identity in
the marked `Q0` model under all five registered substitutions.  The exact
finite-group computation recorded by `scratchpad/a0_paper_delta_v2.g` and its
output gives

\[
             \operatorname{Exp}(\Gamma)=9.          \tag{1.3}
\]

Only the following exponent vectors are needed below.  Here
`epsilon:F -> Z^2` is the ordinary exponent-sum map:

\[
\begin{array}{c|rrrrrr}
j&1&4&6&7&8&9\\ \hline
\epsilon(q_j)&(0,-40)&(0,52)&(0,-12)&(-4,-32)&(0,-54)&(18,144).
\end{array}                                         \tag{1.4}
\]

These are literal counts in the pinned words, not quotient coordinates.

## 2. Two short pre-normalizers

Define, in the displayed order,

\[
 r_x=q_1q_6^{-2}q_7^4q_9,
 \qquad
 r_y=q_8^{-1}q_4^{-1}.                              \tag{2.1}
\]

Both words belong to `Omega_0`.  Directly from (1.4),

\[
\begin{aligned}
 \epsilon(r_x)
  &=(0,-40)-2(0,-12)+4(-4,-32)+(18,144)=(2,0),\\
 \epsilon(r_y)
  &=-(0,-54)-(0,52)=(0,2).                          \tag{2.2}
\end{aligned}
\]

Free reduction with the convention used by `a0_v2_words.py` gives the
following reproducible word records.  Digests are SHA-256 of the compact
ASCII JSON list of signed generator numbers.

| word | reduced length | exponent | canonical SHA-256 |
|---|---:|---:|---|
| `r_x` | 1,058 | `(2,0)` | `82fa1ff07d5269e5228fb411b97321b61869791c49133aaa65161f44d16b6f2c` |
| `r_y` | 466 | `(0,2)` | `88657577db0338fd5c58f7edeec205c27ce5ff5ddba128b8af403167cb232ac0` |

Thus (2.1), together with the pinned `q_j` roster, is already a literal word
certificate; no Smith preimage or unspecified choice remains.

## 3. Ninth powers land in the actual kernel

Put

\[
                 c_x=r_x^9,\qquad c_y=r_y^9.        \tag{3.1}
\]

Since `r_x,r_y` lie in `Omega_0`, their `Theta`-images lie in `Gamma`.
Equation (1.3) therefore implies

\[
                 c_x,c_y\in\Omega.                  \tag{3.2}
\]

There is no abelianization-lifting step here: (3.2) is equality of the
literal ninth powers in the marked finite group `Delta`.

The full quotient `Q0` maps onto the order-54,432 rung

\[
 Q_2=P\times(C_3^3\rtimes C_2^2),
\]

so `Omega_0` is contained in `Omega_2=ker(F -> Q_2)`.  In
`H_1(Omega_2;F_3)`, therefore,

\[
 [c_i]=[r_i^9]=9[r_i]=0\qquad(i=x,y).                \tag{3.3}
\]

The rung Fox map `J:Omega -> H_1(Omega_2;F_3)` is this inclusion on first
homology.  Hence

\[
                    J(c_x)=J(c_y)=0.                \tag{3.4}
\]

Finally (2.2) gives exact integer equalities

\[
 \epsilon(c_x)=(18,0),\qquad
 \epsilon(c_y)=(0,18).                              \tag{3.5}
\]

For `nu(c)=epsilon(c)/18 mod 3`, this is

\[
                   \nu(c_x)=e_x,\qquad
                   \nu(c_y)=e_y.                   \tag{3.6}
\]

### Theorem 3.1 (literal two-plane certificate)

\[
 \boxed{\nu(\ker J)=\mathbf F_3^2,\qquad e_2=2.}    \tag{3.7}
\]

In particular, v458's conclusion no longer depends on choosing abstract
preimages in `Gamma_2^ab`; (2.1) and (3.1) are explicit witnesses.

The fully reduced ninth powers have the following check values:

| word | reduced length | exponent | canonical SHA-256 |
|---|---:|---:|---|
| `c_x` | 9,522 | `(18,0)` | `2935d479d5896360e71b66aa95bcb964cdb04d9716f27c06f492034b5ac98abb` |
| `c_y` | 4,194 | `(0,18)` | `c1f3ebec1ef6c448b854b216f8473e674a67a3b5d3a3059888af016293a1a6dd` |

## 4. Exact consequence and boundary

Once the finite premises (the pinned raw-relator roster and
`Exp(Gamma)=9`) are independently accepted, the order-54,432 legal source
has exactly five transgression rows and no extra normalized-exponent row:

\[
 S_2=K_2,\qquad \dim S_2=54,428.                     \tag{4.1}
\]

The total later cap deficit in v457 is then exactly three.  The words above
only normalize a correction without changing its rung Fox class.  They do
not solve the remaining physical fibre or any of the six grade equations.

```text
LITERAL NORMALIZERS c_x,c_y:             EXHIBITED
NORMALIZED KERNEL E2:                    FULL F3^2 (candidate paper theorem)
LEGALITY ROWS AT ORDER 54,432:           EXACTLY 5, conditional on audit
GRADE-ONE PHYSICAL TERMINAL / A0:        NOT DECIDED
COMMON / COMPATIBLE LIFT / FAKE / IHARA: NOT DECLARED
verified:                                false
```

R07_EXPLICIT_NORMALIZER_WORDS_V459_PAPER_CANDIDATE
