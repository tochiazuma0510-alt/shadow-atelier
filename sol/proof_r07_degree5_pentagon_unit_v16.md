# R07 degree-five pentagon 3-adic unit v16

Author: Sol / 2026-08-25

Status: paper-proof candidate; the calculation below is integral and
machine-independent, but has not yet received an independent formal replay:
`verified=false`, `cross_checked=false`.

This note closes the last conditional gate in
`sol/proof_r07_degree5_p3_saturation_v14.md`.  The integral hexagon basis was
computed in `sol/proof_r07_degree5_integral_hexagon_v15.md`:

\[
H_5^{\mathbf Z}=\mathbf Z(U+2V)\oplus\mathbf ZW,
\qquad W=e-f.
\tag{0.1}
\]

Here it is shown directly that one coefficient of the ordered pentagon image
of \(W\) is exactly \(2\).  It is therefore a 3-adic unit.  Consequently

\[
\boxed{\operatorname{rank}_{\mathbf F_3}\mathcal D_5=5,}
\tag{0.2}
\]

and the class-five scalar-family correction asserted conditionally in v14
exists.

## 1. The pinned semidirect model

Use the integral semidirect decomposition

\[
\mathfrak t=\operatorname{Lie}(A,B,C)\rtimes
             \operatorname{Lie}(X,Y)
\tag{1.1}
\]

of \(\operatorname{gr}K(0,5)\).  Write \(D_X,D_Y\) for the two derivations
of the free Lie algebra on \(A,B,C\).  With

\[
q=[A,B],\qquad s=[A,C],\qquad r=[B,C],
\tag{1.2}
\]

the pinned action is

\[
\begin{array}{lll}
D_XA=q,&D_XB=-q,&D_XC=0,\\
D_YA=0,&D_YB=r,&D_YC=-r.
\end{array}
\tag{1.3}
\]

The coface map is \(j(x)=X,j(y)=Y\).  Put

\[
S=A+B+C,\qquad N=A+B,\qquad Z=X+N.
\tag{1.4}
\]

The pinned rotation has

\[
\rho(X)=-S,\qquad \rho(Y)=A,
\tag{1.5}
\]

and its five pairs are

\[
\boxed{
(\rho^iX,\rho^iY)=
(X,Y),\ (-S,A),\ (Y,Z),\ (A,X),\ (Z,-S)
\quad(0\le i<5).}
\tag{1.6}
\]

Indeed, (1.6) follows from the degree-one formulas

\[
\rho(A)=A+B+X,quad \rho(B)=C,quad
\rho(C)=-A-B-C-X-Y,
\tag{1.7}
\]

together with (1.5).  In particular, no convention concerning the order of
a nonlinear five-factor product enters the present homogeneous calculation:
the degree-five linearization is the sum of these five rotations.

## 2. The explicit hexagon vector

Recall

\[
e=[[x,y],[x,[x,y]]],\qquad
f=[[x,y],[y,[x,y]]].
\tag{2.1}
\]

For arbitrary \(u,v\) in a Lie algebra define

\[
\mathcal W(u,v)
=[[u,v],[u-v,[u,v]]].
\tag{2.2}
\]

Then \(W=e-f\) is exactly the Lie polynomial \(\mathcal W(x,y)\), and its
ordered pentagon image is

\[
P_5(W)=\sum_{i=0}^4
\mathcal W(\rho^iX,\rho^iY).
\tag{2.3}
\]

We shall extract only the multidegree \((3,1,1)\) in \((A,B,C)\).  Since
\(\operatorname{Lie}(A,B,C)\) is free and embeds integrally into
\(\mathbf Z\langle A,B,C\rangle\), one nonzero associative-word coefficient
is an exact certificate of nonvanishing.

## 3. Four of the five rotations

The term \(\mathcal W(X,Y)\) lies entirely in
\(\operatorname{Lie}(X,Y)\), so it contributes no \(A,B,C\) word.

For the second pair in (1.6),

\[
[-S,A]=q+s,qquad (-S)-A=-2A-B-C.
\tag{3.1}
\]

In multidegree \((3,1,1)\), the two occurrences of \(q+s\) must contribute
one \(q\) and one \(s\), and the remaining linear letter must be \(A\).
Therefore

\[
\mathcal W(-S,A)_{(3,1,1)}
=-2(z_1+z_2),
\tag{3.2}
\]

where

\[
z_1=[q,[A,s]],\qquad z_2=[s,[A,q]].
\tag{3.3}
\]

For the fourth pair,

\[
[A,X]=-q.
\tag{3.4}
\]

A direct use of (1.3) gives

\[
\mathcal W(A,X)
=-[q,[q,B+2A]].
\tag{3.5}
\]

It contains no \(C\), and hence has no component of multidegree
\((3,1,1)\).

For the fifth pair, (1.3) gives \(D_XS=0\) and

\[
[Z,-S]=-(s+r),\qquad D_X(s+r)=0.
\tag{3.6}
\]

Consequently

\[
\mathcal W(Z,-S)
=[s+r,[2A+2B+C,s+r]].
\tag{3.7}
\]

Both occurrences of \(s+r\) contain \(C\).  Every term in (3.7) therefore
has \(C\)-degree at least two, so again the \((3,1,1)\) component is zero.

## 4. The mixed third rotation

It remains to show that \(\mathcal W(Y,Z)\) does not alter (3.2).  Put

\[
H=[X,Y],\qquad D_0=D_Y-D_X.
\tag{4.1}
\]

For the pair \((Y,Z)\), its first commutator has components

\[
[Y,Z]=(r,-H)
\tag{4.2}
\]

in the semidirect decomposition, while \(Y-Z\) has components
\((-N,Y-X)\).  Let \(K\) be the \(\operatorname{Lie}(A,B,C)\)-component of

\[
[Y-Z,[Y,Z]].
\tag{4.3}
\]

Using (1.3) and the semidirect bracket formula gives the exact identity

\[
K=[r,A+2B+C]+2[q,C].
\tag{4.4}
\]

The \(\operatorname{Lie}(A,B,C)\)-component of the outer bracket in
\(\mathcal W(Y,Z)\) is therefore

\[
[r,K]-D_HK-[D_H,D_0]r.
\tag{4.5}
\]

For completeness, the signs in (4.5) follow from

\[
[Y-X,-H]_{\rm der}=[D_H,D_0].
\tag{4.6}
\]

We now use only multidegrees.  From (1.3),

\[
\begin{aligned}
D_HA&=-[A,r],\\
D_HB&=-[q,C]+[A,r],\\
D_HC&=[q,C].
\end{aligned}
\tag{4.7}
\]

Thus applying \(D_H\) replaces an occurrence of

\[
A, B, C
\quad\text{with increments}\quad
(0,1,1), (1,0,1), (1,1,0),
\tag{4.8}
\]

respectively.  The multidegrees occurring in \(K\) are only

\[
(1,1,1),\qquad(0,2,1),\qquad(0,1,2).
\tag{4.9}
\]

Hence neither \([r,K]\) nor \(D_HK\) can have multidegree \((3,1,1)\).

For the commutator of derivations in (4.5), the multidegrees in \(D_0r\)
are again precisely among those in (4.9), so \(D_H(D_0r)\) cannot
contribute.  The multidegrees in \(D_Hr\) are

\[
(1,1,2),\qquad(1,2,1).
\tag{4.10}
\]

Applying \(D_0\) adds one \(A\), \(B\), or \(C\) according to the
generator replaced; none of the resulting multidegrees is \((3,1,1)\).
Therefore

\[
\boxed{\mathcal W(Y,Z)_{(3,1,1)}=0.}
\tag{4.11}
\]

Combining Sections 3 and 4 yields

\[
P_5(W)_{(3,1,1)}=-2(z_1+z_2).
\tag{4.12}
\]

## 5. A literal 3-adic unit coordinate

Use the associative word order with the literal word

\[
\omega=AABAC.
\tag{5.1}
\]

The standard free-Lie embedding gives

\[
q=AB-BA,qquad s=AC-CA,
\tag{5.2}
\]

and

\[
[A,q]=AAB-2ABA+BAA.
\tag{5.3}
\]

In \(z_2=[s,[A,q]]\), the product
\((AAB)(AC)=AABAC\) occurs once in the subtracted term
\(-[A,q]s\), and no other product gives the same word.  Hence

\[
[\omega]z_2=-1.
\tag{5.4}
\]

On the other hand, the factors of
\(z_1=[q,[A,s]]\) are supported on

\[
q:\ AB,BA,qquad
[A,s]:\ AAC,ACA,CAA,
\tag{5.5}
\]

and none of their two possible concatenation orders is \(AABAC\).  Thus

\[
[\omega]z_1=0.
\tag{5.6}
\]

Equations (4.12), (5.4), and (5.6) give the promised exact integer:

\[
\boxed{[AABAC]P_5(W)=2.}
\tag{5.7}
\]

In particular,

\[
P_5(W)\not\equiv0\pmod3.
\tag{5.8}
\]

## 6. Closure of the class-five existence gate

V15 proves that the common hexagon kernel over \(\mathbf F_3\) is

\[
H_5(\mathbf F_3)=
\mathbf F_3(U-V)\oplus\mathbf F_3W
\tag{6.1}
\]

and hence the combined hexagon block has rank four.  Equation (5.8) says
that the pentagon adds at least one rank.  The integral joint matrix has
rational rank five by the pinned E-DIM calibration, so all its
\(6\times6\) minors vanish integrally and its reduction modulo 3 has rank
at most five.  Therefore

\[
\boxed{
\operatorname{rank}_{\mathbf F_3}\mathcal D_5=5,
\qquad
\dim_{\mathbf F_3}\ker\mathcal D_5=1.}
\tag{6.2}
\]

The hypothesis of v14 Theorem 3.1 is now discharged.  Combining v13--v16
gives the following unconditional paper conclusion.

### Theorem 6.1 (R07 scalar family lifts through class five)

There exist integers \(n\equiv1\pmod9\), \(b\), and

\[
c_5\in\gamma_5F_2\cap\ker q
\tag{6.3}
\]

such that

\[
f_b^{\,n}c_5
\tag{6.4}
\]

has the exact R07 marked value and satisfies both canonical hexagons and the
ordered pentagon modulo \(\gamma_6\).

This theorem proves existence at the first genuinely live stage.  It does
not yet print a literal correction word \(c_5\), choose the least scalar
\(n\), solve all higher cofinal stages, or establish an Ihara
counterexample.  Those are the next, strictly separated tasks.
