# Diagram-null exponent-lattice charming selector v90

Author: Sol / 2026-08-26

Status: paper proof.  The two-dimensional lattice certificate for the frozen
616-letter E3/E4 diagram has not yet been computed.  `verified=false`; no
cofinal lift or witness is declared.

## 1. Diagram-null source kernel

Let \(F=F(x,y)\), and let

\[
\phi_j:F\longrightarrow B_j\qquad(0\leq j<5)
\tag{1.1}
\]

be the five frozen coface substitutions followed by finite target maps.  Put

\[
N_\Delta=\bigcap_{j=0}^4\ker\phi_j\lhd F.
\tag{1.2}
\]

Let

\[
\operatorname{exp}:F\longrightarrow F^{\rm ab}\simeq\mathbf Z^2
\tag{1.3}
\]

be the signed exponent-sum map, and define the diagram-null exponent lattice

\[
L_\Delta=\operatorname{exp}(N_\Delta)\leq\mathbf Z^2.
\tag{1.4}

## 2. Explicit charming selector

### Theorem 2.1 (DIAGRAM-NULL-CHARMING)

Let \(f\in F\) and suppose

\[
e:=\operatorname{exp}(f)\in L_\Delta.
\tag{2.1}

Choose an explicit \(r\in N_\Delta\) with \(\operatorname{exp}(r)=e\), and
put

\[
\boxed{g=f r^{-1}.}
\tag{2.2}

Then

\[
g\in[F,F]
\tag{2.3}

and, for every coface,

\[
\phi_j(fg^{-1})=1.
\tag{2.4}

Thus \(g\) is an explicit free-commutator representative of the same element
as \(f\) in all five finite targets.

#### Proof

Equation (2.2) and the choice of \(r\) give

\[
\operatorname{exp}(g)=e-e=0.
\]

The kernel of (1.3) is exactly \([F,F]\), proving (2.3).  Moreover

\[
fg^{-1}=f r f^{-1}.
\]

Since \(r\in N_\Delta\) and every \(\ker\phi_j\) is normal, (2.4) follows.
\(\square\)

### Corollary 2.2 (TWO-DIMENSIONAL SMITH SELECTOR)

Suppose displayed words \(r_1,\ldots,r_s\in N_\Delta\) have exponent vectors
which generate \(L_\Delta\).  Form the integer matrix

\[
A=[\operatorname{exp}(r_1)\ \cdots\ \operatorname{exp}(r_s)]
\in M_{2\times s}(\mathbf Z).
\tag{2.5}

Smith normal form decides (2.1).  If \(Aa=e\), then

\[
r=r_1^{a_1}\cdots r_s^{a_s},
\qquad
g=f r^{-1}
\tag{2.6}

is a deterministic explicit witness after fixing the Smith section and the
ordered word list.

The computation is only a rank-at-most-two integer solve.  The load-bearing
work is proving that each \(r_i\) is diagram-null and that their exponent
vectors generate the complete lattice being claimed.

## 3. Frozen 616-letter application

For

\[
f=w_{23},
\qquad
\operatorname{exp}(f)=(108,-36),
\tag{3.1}

the first cheap candidate is

\[
r=x^{108}y^{-36},
\qquad
g=f r^{-1}=f y^{36}x^{-108}.
\tag{3.2}

If direct replay proves \(r\in N_\Delta\), (3.2) immediately closes the
explicit E4 charming witness.  If (3.2) fails, this is not an obstruction:
one computes \(L_\Delta\) from authenticated source/power relators and applies
Corollary 2.2.  A different word ordering with the same exponent vector may be
diagram-null even when (3.2) is not.

The certificate must include:

1. the exact words \(r_i\) and all five coface identity values;
2. their exponent matrix and Smith data;
3. the coefficient vector \(a\) for \((108,-36)\);
4. the materialized \(r,g\), with \(\operatorname{exp}(g)=(0,0)\);
5. direct five-coface replay of \(fg^{-1}\).

This construction is separate from the relative-Frattini correction
dictionary, whose registered words have exponent sum zero and therefore
cannot by themselves change (3.1).

```text
GENERAL DIAGRAM-NULL CHARMING SELECTOR:      PAPER_PROOF
616 EXPONENT TARGET:                         (108,-36)
SIMPLE POWER WORD r=x^108 y^-36:             PENDING DIRECT REPLAY
COMPLETE DIAGRAM-NULL EXPONENT LATTICE:       PENDING
616 EXPLICIT CHARMING WITNESS:                OPEN UNTIL ONE PASSES
```

