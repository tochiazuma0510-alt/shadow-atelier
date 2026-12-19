# Admissible commutator rebasing of the 616-letter branch v91

Author: Sol / 2026-08-26

Status: paper proof.  The frozen admissible exponent lattice and its
\((108,-36)\) membership have not yet been computed.  `verified=false`; no
cofinal lift or witness is declared.

## 1. Enlarge the null kernel to every settled gate

Let \(F=F(x,y)\), and let \(\Psi\) be the finite list of all currently settled
literal maps which the base word must preserve.  It includes, with their fixed
markings and word conventions,

1. the G36 and PSL(2,8) roof factors;
2. the p2 and p3 source/five-coface factors from run `32808165839`;
3. the complete E3 value;
4. all five E4 coface values;
5. any additional finite side-gate value already declared immutable.

Define

\[
N_{\rm adm}=\bigcap_{\psi\in\Psi}\ker\psi\lhd F,
\qquad
L_{\rm adm}=\operatorname{exp}(N_{\rm adm})\leq\mathbf Z^2.
\tag{1.1}

This is stronger than the E4-only \(N_\Delta\) of v90.

## 2. Rebase theorem

### Theorem 2.1 (ADMISSIBLE-COMMUTATOR-REBASE)

Let \(f\in F\), put \(e=\operatorname{exp}(f)\), and suppose

\[
e\in L_{\rm adm}.
\tag{2.1}

Choose a displayed \(r\in N_{\rm adm}\) with
\(\operatorname{exp}(r)=e\), and define

\[
\boxed{f^{\rm com}=f r^{-1}.}
\tag{2.2}

Then

\[
f^{\rm com}\in[F,F]
\tag{2.3}

and

\[
\psi(f^{\rm com})=\psi(f)qquad(\psi\in\Psi).
\tag{2.4}

#### Proof

The exponent vector of (2.2) is zero, hence (2.3).  For every \(\psi\),
\(r\in\ker\psi\), so

\[
\psi(f^{\rm com})=\psi(f)\psi(r)^{-1}=\psi(f).
\]

This proves (2.4). \(\square\)

Thus every settled relation, mark, onto source tuple and coface value of the
616 word is retained literally at the finite targets, while the new raw word
is an actual free commutator word.

## 3. Why this removes a repeated all-stage side gate

Suppose later corrections \(c_n\) are also chosen in \([F,F]\), as in the
normalized Brunnian correction domain.  Then every finite partial product

\[
f^{\rm com}c_1\cdots c_n
\tag{3.1}

has exponent vector zero.  Its profinite limit therefore lies in the closed
commutator subgroup of \(\widehat F_2\).  Charmingness is no longer recovered
at each stage from finite power relations; it is built into the raw base and
preserved by the corrections.

This does not make the later two-hexagon, pentagon or onto gates automatic.
It removes only the abelianization/charming component of the recurrence.

## 4. Frozen R07 target

For the 616 word,

\[
e=(108,-36).
\tag{4.1}

The first candidate is

\[
r=x^{108}y^{-36},
\qquad
f^{\rm com}=w_{23}y^{36}x^{-108}.
\tag{4.2}

The required finite test is whether \(r\) is identity in **every** map in
\(\Psi\).  If not, compute a generating list for \(N_{\rm adm}\), take the
two-dimensional exponent matrix and use the fixed Smith section of v90 to
materialize another \(r\) with exponent (4.1).

If (4.1) is not in the computed complete lattice, only this 616 prefix fails
the admissible-rebase route.  It is not a proof that no R07 lift or no Ihara
witness exists.

```text
GENERAL ADMISSIBLE COMMUTATOR REBASE:        PAPER_PROOF
SETTLED FINITE VALUES PRESERVED:              FORMAL CONSEQUENCE
FUTURE RAW CHARMING PRESERVATION:             FORMAL CONSEQUENCE
(108,-36) IN COMPLETE L_adm:                  PENDING
EXPLICIT f_com:                               NOT YET MATERIALIZED
```

