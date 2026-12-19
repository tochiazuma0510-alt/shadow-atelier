# R07: one literal normalizer for the whole coarse quotient tower (v460)

Author: Sol / 2026-09-03

Status: candidate corollary of v459.  It isolates exactly what the two
explicit ninth-power words do uniformly, and exactly what they do not do.
No physical fibre, A0, COMMON, cofinal profinite lift, fake, or Ihara witness
is declared. `verified=false`.

## 1. Tower-independent statement

Retain the notation of v459:

\[
 \Omega=\ker(F\to\Delta),\qquad
 \Omega_0=\ker(F\to Q_0),\qquad
 \Omega\subseteq\Omega_0,
\]

and the two fixed literal words

\[
\begin{aligned}
 r_x&=q_1q_6^{-2}q_7^4q_9,& c_x&=r_x^9,\\
 r_y&=q_8^{-1}q_4^{-1},& c_y&=r_y^9.                \tag{1.1}
\end{aligned}
\]

V459 gives

\[
 c_x,c_y\in\Omega,qquad
 \nu(c_x)=e_x,quad\nu(c_y)=e_y.                    \tag{1.2}
\]

Let `Q` be **any quotient of `Q0`**, and put

\[
 R_Q=\ker(F\to Q),\qquad
 J_Q:\Omega\longrightarrow H_1(R_Q;\mathbf F_3).   \tag{1.3}
\]

Because `Q0 -> Q`, one has `Omega_0 subset R_Q`.  Thus `r_x,r_y` belong to
`R_Q`, and in characteristic three

\[
 J_Q(c_i)=[r_i^9]=9[r_i]=0\quad(i=x,y).              \tag{1.4}
\]

This argument is independent of the order, presentation, character split,
or chief grade of `Q`.

### Theorem 1.1 (simultaneous coarse-tower two-plane)

For every quotient `Q` of `Q0`,

\[
 \boxed{\nu(\ker J_Q)=\mathbf F_3^2}.                \tag{1.5}
\]

In particular the *same two signed words*, not separately chosen preimages,
work at the 504, 2,016, 54,432, and full-`Q0` floors.

## 2. Closed-form normalization selector

For `c in Omega`, write

\[
 \nu(c)=(a,b)\in\mathbf F_3^2
\]

and choose the canonical representatives `a,b in {0,1,2}`.  Define the
single literal selector

\[
 \mathcal N(c)=c\,c_x^{-a}c_y^{-b}.                 \tag{2.1}
\]

Then, simultaneously for every quotient `Q` of `Q0`,

\[
 \nu(\mathcal N(c))=0,
 \qquad J_Q(\mathcal N(c))=J_Q(c).                  \tag{2.2}
\]

More generally, for a prescribed normalized exponent `t=(t_x,t_y)`,

\[
 \mathcal N_t(c)=c\,c_x^{t_x-a}c_y^{t_y-b}          \tag{2.3}
\]

has `nu(N_t(c))=t` and the same `J_Q`-class as `c`.  Formula (2.1) is not
claimed to be a homomorphism of nonabelian word groups; it is a deterministic
word-valued selector with the two stated additive invariants.

## 3. Compatibility under passage between floors

If `Q' -> Q` are two quotients of `Q0`, then

\[
 \Omega_0\subseteq R_{Q'}\subseteq R_Q.
\]

The inclusion-induced map on first homology sends `J_{Q'}(c)` to `J_Q(c)`.
Since (2.1) uses no stage-dependent choice, its equality (2.2) commutes with
this passage automatically.  Thus the normalized-exponent correction in the
entire finite coarse tower is made once, at the word level.

This is a genuine uniformity gain over choosing `(c_n)` independently at
each floor.  It removes the normalized-exponent coordinate from every coarse
floor at once.

## 4. Boundary: this is not yet the full relative-dihedral homotopy

The selector only changes `nu` while preserving the corresponding Fox
homology class.  It does **not** solve the physical pentagon residual, produce
a correction class whose `A_g` image is the target, or prove compatibility
for refinements whose kernel is smaller than `Omega_0`.  In particular it is
not by itself the inverse-limit homotopy requested for all cofinal
refinements.

What it does prove is that the previously stage-dependent-looking
normalization subproblem is no longer an obstruction anywhere in the exact
coarse tower.  The only remaining A0 work there is the physical/actor image
problem already being computed.

```text
SAME c_x,c_y AT 504/2016/54432/Q0:       YES (candidate theorem)
CLOSED-FORM ZERO-nu SELECTOR:             EXHIBITED
STAGE-BY-STAGE CHOICE FOR nu:              ELIMINATED
PHYSICAL PENTAGON RESIDUAL:                OPEN
REFINEMENTS BELOW Omega_0 / COFINAL LIFT:  OPEN
A0 / COMMON / FAKE / IHARA:                NOT DECLARED
verified:                                  false
```

R07_UNIFORM_COARSE_TOWER_NORMALIZER_V460_PAPER_CANDIDATE
