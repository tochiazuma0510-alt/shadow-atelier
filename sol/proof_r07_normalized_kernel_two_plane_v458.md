# R07 A0: the normalized kernel is the full two-plane (v458)

Author: Sol / 2026-09-03

Status: candidate paper theorem. It determines the scalar left open in v457
from the exact exponent lattices and the already computed abelianization of
the order-54,432 rung kernel. It proves that zero normalized exponent costs
no additional Fox dimension at this rung. It does not decide the physical
residual or produce the two literal adjustment words. No A0, COMMON,
compatible lift, fake, or Ihara witness is declared. verified=false.

## 1. The three groups and the Fox kernel

Let \(F=F(x,y)\), let \(\epsilon:F\to\mathbf Z^2\) be the exponent map, and
put

\[
 N=\Omega=\ker(F\to\Delta),\qquad
 R=\Omega_2=\ker(F\to Q_2),\qquad
 H=R/N=\Gamma_2.                                      \tag{1.1}
\]

Work over \(k=\mathbf F_3\). The right Fox map used in v457 is the
inclusion on first homology

\[
 J:N\longrightarrow H_1(R;k)
   \cong Z_1(\operatorname{Cay}(Q_2;x,y);k).           \tag{1.2}
\]

Thus \(J(c)=0\) exactly when the class of \(c\) in
\(R_{\rm ab}\otimes k\) is zero. Retain

\[
 \nu(c)=\epsilon(c)/18\pmod3,\qquad
 E_2=\nu(\ker J)\le k^2.                              \tag{1.3}
\]

The exact exponent-lattice theorem v156/v399 gives

\[
 \epsilon(N)=18\mathbf Z^2.                           \tag{1.4}
\]

## 2. Exponent lattice at the order-54,432 rung

The audited v442/v548 decomposition is

\[
 Q_2=P\times(V\rtimes A),\qquad
 P=PSL(2,8),\quad V=C_3^3,\quad A=C_2^2.              \tag{2.1}
\]

The group \(P\) is perfect. In the displayed sign action of \(A\), every
one of the three coordinate lines of \(V\) is inverted by at least one
element of \(A\). In the abelianization this gives \(v=-v\), hence \(v=0\),
because multiplication by two is invertible on \(C_3\). Therefore

\[
 Q_2^{\rm ab}\cong A\cong C_2^2.                     \tag{2.2}
\]

The marked images of \(x\) and \(y\) are the two independent parity
generators \(s_X,s_Y\) of \(A\). Consequently the kernel lattice of the
marked map \(\mathbf Z^2\to Q_2^{\rm ab}\) is

\[
 \epsilon(R)=2\mathbf Z^2.                            \tag{2.3}
\]

The rung computation in Fable's v2 errata R2, independently reproduced by
the workshop falsifier, gives

\[
 H_{\rm ab}=\Gamma_2^{\rm ab}
   \cong C_3^3\times C_9^2.                           \tag{2.4}
\]

In particular \(H_{\rm ab}\) has exponent nine. The exponent map on \(R\)
descends to a surjection

\[
 \bar\epsilon:H_{\rm ab}\twoheadrightarrow
 \epsilon(R)/\epsilon(N)
 =2\mathbf Z^2/18\mathbf Z^2\cong C_9^2.             \tag{2.5}
\]

Surjectivity here is a lattice identity, not an assumed splitting: every
element of \(2\mathbf Z^2\) is the exponent vector of an element of \(R\),
and changing that element by \(N\) changes its vector by
\(18\mathbf Z^2\).

## 3. Two independent elements in the Fox kernel

Choose \(r_x,r_y\in R\) whose exponent classes under (2.5) are respectively
\(2e_x\) and \(2e_y\) modulo \(18\mathbf Z^2\). Since \(H_{\rm ab}\) has
exponent nine,

\[
 9[r_x]=9[r_y]=0\quad\hbox{in }H_{\rm ab}.            \tag{3.1}
\]

The abelianization sequence

\[
 N\longrightarrow R_{\rm ab}\longrightarrow H_{\rm ab}
 \longrightarrow0                                      \tag{3.2}
\]

is exact. Hence there are \(c_x,c_y\in N\) with

\[
 [c_x]_{R_{\rm ab}}=9[r_x]_{R_{\rm ab}},\qquad
 [c_y]_{R_{\rm ab}}=9[r_y]_{R_{\rm ab}}.             \tag{3.3}
\]

After tensoring with \(k\), the right sides vanish. By (1.2),

\[
 J(c_x)=J(c_y)=0.                                     \tag{3.4}
\]

Write

\[
 \epsilon(r_x)=2e_x+18a,\qquad
 \epsilon(r_y)=2e_y+18b,\qquad a,b\in\mathbf Z^2.    \tag{3.5}
\]

Exponent is already defined on \(R_{\rm ab}\), so (3.3) gives exact integer
equalities

\[
 \epsilon(c_x)=18e_x+162a,\qquad
 \epsilon(c_y)=18e_y+162b.                            \tag{3.6}
\]

Dividing by 18 and reducing modulo three yields

\[
 \nu(c_x)=e_x,\qquad \nu(c_y)=e_y.                    \tag{3.7}
\]

### Theorem 3.1 (normalized-kernel two-plane)

\[
 \boxed{E_2=\nu(\ker J)=k^2,\qquad e_2=2.}           \tag{3.8}
\]

The proof is (3.4) and (3.7). Notice that it uses the exponent-nine
statement for the whole \(H_{\rm ab}\), not merely the existence of two
order-nine quotient factors. This prevents a hidden order-27 lift from
invalidating (3.1).

## 4. Exact consequences for v457

Substituting \(e_2=2\) in v457 gives

\[
 \dim\widehat K_2=54,430,\qquad
 S_2=J(\ker\nu)=K_2,\qquad
 \dim S_2=54,428.                                    \tag{4.1}
\]

The equality \(S_2=K_2\) also follows constructively at the homology level:
given any \(c\in N\), multiply its class by the appropriate linear
combination of \(c_x,c_y\); this changes \(\nu(c)\) arbitrarily while leaving
\(J(c)\) fixed. Therefore the exact zero-normalized legal Fox source is cut
out inside the 54,433-dimensional Cayley cycle space by exactly the five
coordinates of \(\tau_2\), with no sixth or seventh legality row.

For the filtered transition ranks, v457 (2.6) sharpens to

\[
 \boxed{\sum_{d=2}^{6}
   \bigl(C_d-\dim H^{[d]}\bigr)=3.}                   \tag{4.2}
\]

In particular

\[
 12,092\le\dim H^{[2]}\le12,095,                     \tag{4.3}
\]

and only three cap directions in total can be missing across all twenty
later character blocks.

## 5. Algorithmic and claim boundary

For a NONMEMBER terminal, the direct constrained-cycle formulation now needs
only the five \(\tau_2\) rows. For a MEMBER terminal, (3.2)--(3.7) give a
finite Smith/preimage procedure for producing literal adjustment words, but
the present theorem has not executed that procedure and does not print
\(c_x,c_y\). A literal correction certificate must still supply those words
or use the existing word-bearing transition presentation.

~~~text
NORMALIZED KERNEL E2:                    FULL k^2
e2:                                      2
ZERO-NORMALIZED RAW SOURCE S2:           K2, DIMENSION 54,428
LEGALITY ROWS INSIDE Z2:                 EXACTLY 5
TOTAL GRADE-2-THROUGH-6 CAP DEFICIT:      EXACTLY 3
LITERAL c_x,c_y ADJUSTMENT WORDS:         NOT YET EXPORTED
GRADE-ONE PHYSICAL TERMINAL / A0:         NOT DECIDED
COMMON / COMPATIBLE LIFT / FAKE / IHARA:  NOT DECLARED
verified:                                 false
~~~

R07_NORMALIZED_KERNEL_TWO_PLANE_V458_PAPER_CANDIDATE
