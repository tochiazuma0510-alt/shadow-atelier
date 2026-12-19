# Luna reply 157bb: exact deletion naturality

## Scope and primary-formula audit

I checked the load-bearing formulas against page images of
papers/2008.00066-what-are-gt-shadows.pdf:

* p.14, (2.25)--(2.26), gives the three arity-four and two arity-three
  braid-generator images;
* p.16, (2.28)--(2.29), gives the pure PB3 images and the central image;
* p.25, Definition 2.19, permits a charming representative
  f in [F2,F2] and requires the F2 restriction to be onto;
* pp.44 and 49, (A.2)--(A.6) and (A.16)--(A.18), give the pure-generator
  presentation and the five PB3-to-PB4 maps.

No coface naturality statement was used. In particular, (2.38) on p.19 is
not being read as a deletion theorem.

Put

~~~
X = x12,  Y = x13,  Z = x23       (in the target PB3),
k = 2*m+1,
B1 = sigma1*x12^m,
B2 = sigma2*x23^m,
u = phi123(f),
v = phi12,3,4(f),
A1 = B1,
A2 = u^(-1)*B2*u,
A3 = v^(-1)*(sigma3*x34^m)*v.
~~~

Here f is chosen in [F2,F2], as allowed by the charming definition. The
choice is important: a one-variable specialization of f is then trivial.

## The four deletion maps

The ordered maps use relabeling after the deleted strand is removed. On the
source generators (x12,x13,x14,x23,x24,x34), their images in target order
(X,Y,Z) are

~~~
d1: (1, 1, 1, X, Y, Z)
d2: (1, X, Y, 1, 1, Z)
d3: (X, 1, Y, 1, Z, 1)
d4: (X, Y, 1, Z, 1, 1).
~~~

Using (A.18), and then setting the deleted variable to 1, gives the only
four f reductions needed below:

~~~
             d_i(u)       d_i(v)
       i=1     1            f
       i=2     1            f
       i=3     1            1
       i=4     f            1.
~~~

For example, d1(u)=f(1,X)=1, whereas d1(v)=f(X,Z)=f after the ordered
relabeling. This is why the earlier apparent "extra conjugator" is not a
defect for a charming pair; it was the non-charming generic representative
that produced it.

## Explicit pure-generator calculation

From the p.14 formulas and the pure generators in (A.2)--(A.4), the six
images are, as pure words,

~~~
T4(x12) = A1^2
T4(x13) = A2*A1^2*A2^(-1)
T4(x14) = A3*A2*A1^2*A2^(-1)*A3^(-1)
T4(x23) = A2^2
T4(x24) = A3*A2^2*A3^(-1)
T4(x34) = A3^2.
~~~

The following deletion identities are direct consequences of (A.1)--(A.3)
and the displayed d_i table. They are identities on pure z; no deletion of
an isolated non-pure factor is being performed:

~~~
d1( sigma1*z*sigma1^(-1) ) = d2(z)
d2( sigma2*z*sigma2^(-1) ) = d3(z)
d3( sigma2*z*sigma2^(-1) ) = d2(z)
d3( sigma3*z*sigma3^(-1) ) = d4(z)
d4( sigma3*z*sigma3^(-1) ) = d3(z).
~~~

The powers x12^m, x23^m, x34^m commute with the corresponding sigma_i, and
are killed whenever the relevant adjacent pair contains the deleted strand.
Thus the same five identities hold with sigma_i replaced by the corresponding
A_i in the switched cases, using the four u,v values above. If the braid does
not move the deleted strand, the ordinary retained-strand equivariance
applies. For example, on pure z,

~~~
d1(A2*z*A2^(-1)) = B1*d1(z)*B1^(-1),
d4(A2*z*A2^(-1)) = f^(-1)*B2*d4(z)*B2^(-1)*f,
d1(A3*z*A3^(-1)) = f^(-1)*B2*d1(z)*B2^(-1)*f,
d2(A3*z*A3^(-1)) = f^(-1)*B2*d2(z)*B2^(-1)*f.
~~~

These equations can be checked on the six (A.2) generators using (A.3);
they are the generator-level deletion calculation, not an appeal to the
operad cofaces.

Define the arity-three pure shadow by the same pair (m,f):

~~~
tau(X) = B1^2 = X^k,
tau(Z) = f^(-1)*Z^k*f,
tau(Y) = f^(-1)*B2*X^k*B2^(-1)*f.
~~~

The last line is exactly the image of x13 obtained from the p.14 formula; it
is the p.16 formula (2.29), and may equivalently be written

~~~
tau(Y) = X^(-m)*sigma1^(-1)*f^(-1)*Z^k*f*sigma1*X^m
        = X^(-k)*C^k*f^(-1)*Z^(-k)*f,
~~~

in the PB3 quotient, with C=XYZ central and the GT-pair relations used in
the second equality.

Substitution of the six displayed T4 words into the five deletion identities
gives the complete table:

~~~
             x12       x13       x14       x23       x24       x34
d1*T4       1         1         1         tau(X)    tau(Y)    tau(Z)
d2*T4       1         tau(X)   tau(Y)    1         1         tau(Z)
d3*T4       tau(X)    1         tau(Y)    1         tau(Z)    1
d4*T4       tau(X)    tau(Y)   1         tau(Z)    1         1.
~~~

For an explicit nontrivial row, use
T4(x24)=A3*A2^2*A3^(-1). For d1, the retained-strand rule gives

~~~
d1*T4(x24)
 = f^(-1)*B2*(d1*T4(x23))*B2^(-1)*f
 = f^(-1)*B2*X^k*B2^(-1)*f
 = tau(Y).
~~~

For d4, the switched-strand rule gives
d4*T4(x24)=d3*T4(x23)=1. The same calculation with x14 uses
T4(x14)=A3*T4(x13)*A3^(-1) and gives respectively tau(Y) for d1,d2,d3
and 1 for d4. Thus the entries that contain the nested conjugators are also
covered; they are not being simplified by deleting non-pure factors.

Consequently, in the pure braid group (and hence after every target quotient),

~~~
d_i o T4_(m,f) = tau_(m,f) o d_i       (i=1,2,3,4).
~~~

There is no target automorphism or inner correction: after the ordered
relabeling, m_i=m, f_i=f, and a_i=id for all four coordinates.

## Passage to C_Q

Let pi_Q:PB3 -> Q have kernel N_Q, where Q is E or P, and put

~~~
F_Q = (pi_Q*d1, ..., pi_Q*d4),
C_Q = ker(F_Q) = intersection_i d_i^(-1)(N_Q).
~~~

Using the already pinned four-coordinate surjectivity certificate, F_Q is
onto for both Q=E and Q=P. Hence

~~~
PB4/C_Q  ~=  Q^4.
~~~

The coordinate map

~~~
bar_d_i : PB4/C_Q -> PB3/N_Q,
bar_d_i([g]) = [d_i(g)]
~~~

is well-defined and onto. If a charming B4 shadow at C_Q is represented by
(m,f), first take its charming commutator representative f in [F2,F2].
The PB3 kernel induced by the restriction along phi123 is contained in N_Q,
because d4*phi123=id. Therefore the same pair descends to N_Q; its
equations remain true after quotienting, and its F2-onto condition remains
true after passing to the coarser quotient. The table above then gives

~~~
bar_d_i o T4_(m,f) = T3_(m,f) o d_i,
~~~

where the right side is a valid charming PB3 shadow at N_Q. The table and the
the original charming F2-onto condition descends to the coarser quotient
N_Q. No onto assertion about the full B4 map T4 is needed here.

## Complete kernel argument, conditional only on the B3 isolation gate

Assume the separately required B3 result that N_Q is isolated, meaning every
charming PB3 shadow at N_Q has source kernel exactly N_Q. For every charming
B4 shadow S at C_Q, the preceding identity gives

~~~
ker(bar_d_i o T_S) = d_i^(-1)(N_Q).
~~~

Let Fbar_Q:PB4/C_Q -> Q^4 be the first-isomorphism isomorphism. Since it is
injective,

~~~
ker(T_S)
 = intersection_i ker(pr_i*Fbar_Q*T_S)
 = intersection_i ker(bar_d_i*T_S)
 = intersection_i d_i^(-1)(N_Q)
 = C_Q.
~~~

Thus, once the B3-isolation gate is supplied, C_E and C_P are isolated in
NFI_PB4(B4). Since N_E <= N_P, inverse images give C_E <= C_P; the
four-coordinate quotient certificate gives the expected C_P/C_E ~= V^4.

This does not yet produce an isolated ambient 972-element B4 roof (or a
certified isolated M_B4 above C_P). Core isolatedness and the ambient roof
are separate gates.

## Verdict boundary

The deletion condition (D) is proved for both E and P, indeed for every target
quotient for which the same charming pair is read. What is not present in the
pinned four-forget receipt is a verified B3-isolatedness certificate for N_E
and N_P; that gate must not be silently promoted from B3 normality. The
ambient 972 B4 roof is also still absent.

PARTIAL_DELETE_NATURALITY: E and P deletion naturality is proved exactly; complete core-isolation still requires the separately certified B3-isolation gate (and the isolated ambient 972 B4 roof remains missing)
