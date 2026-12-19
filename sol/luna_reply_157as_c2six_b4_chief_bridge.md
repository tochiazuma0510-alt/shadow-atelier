# Luna reply 157as: the C2^6 B4 chief bridge

## 0. Status and source boundary

I attempted the bridge using the actual PB4 cofaces.  I did not identify the
old 158 normal closure with a B4 quotient: that construction has no proved
central quotient, no reverse Tietze map, and no B4 normal-core certificate.

The finite `E` data are nevertheless exact at the PB3 level.  The pinned
producer/checker pair gives

```text
|E| = 32256,  V = ker(E -> P), |V| = 64,
P = PSL(2,8), |P| = 504,
E perfect, V irreducible over F2, and the extension nonsplit.
```

The relevant input hashes are:

| input | SHA-256 |
|---|---|
| `search/d972_phase2b_nonsplit_v1.py` | `6D6F77C1D2A6AF82098915CF33C48DB659E06D9314FC2F2D33AB8460CBF84884` |
| `search/check_d972_phase2b_nonsplit_v1.py` | `EA34D20E6DD9A3DB71E3FDE4F068C2CFADAB4D5416D0A4FCF63063AE71BA9D2B` |
| `search/certs/d972_phase2b_nonsplit_v1_20260813.json` | `648335000FF70F37D357C9C27EC5054CD4366B281C616F0391C4C7580CD4BCB9` |
| `search/certs/d972_phase2b_nonsplit_v1_check_20260813.json` | `90DB0FC500EB44BD905059D7A00DFAF4920C8C9890ED151D773141456FD059BB` |
| `docs/notes/d972_phase2b_nonsplit_report_v1.md` | `56F2465ED73C6299026C129FC70FCBE9EBBAB028342687D8A18D0E625E1E27E7` |
| `sol/luna_reply_157aq_first_chief_325_design.md` | `B649E5A80F5089D675A630D56CB5DE02EF744697419EAEDF382A9455D29C75AC` |
| `sol/luna_reply_152_a18_k05_pb4_bridge_v1.md` | `5CBFDFA5C4A7C2D3E893441E7BD14BC9F3175A3A22F0D95CB2B8C53F6B47126F` |
| `sol/luna_reply_152_b4_158_typed_audit.md` | `15893AECA3D924B7D4D135186271959FE8FAA35119510A8571FA0524D63CA371` |
| `sol/luna_reply_152_b4_158_pentagon_semantics.md` | `99CAFF9675AB015B955C436F54D5CFF07F5A0028E79960F677C7EB24E9D3EBD6` |
| `sol/luna_reply_152_b4_158_a18_paperproof.md` | `A398253FA5851BA2522724D0746C35A9ABF48AC0883836E2258044AB9B70D45E` |

The primary PDF used for the page-image check is
`papers/2008.00066-what-are-gt-shadows.pdf`, SHA-256
`C44EBA890F83C1AC84A44A5B52FD5C6849250B242331D7EAAFF9DD983167FB33`.
The images confirm A.2/A.5 on p.44, the five homomorphisms and Proposition
A.2 on p.48, the generator values in A.18 on p.49, and equations
(2.18)-(2.20) on p.13.

## 1. Exact PB3 epimorphisms

Let `P=PSL(2,8)` and let `pi:E -> P` be the quotient by the pinned normal
subgroup `V`.  The producer's marked elements are

```text
S = accbxbccb,  T = cacaccwb,
X = (S*T^-1)^2,  Y = S^-1*X*S.
```

Thus define marked epimorphisms, with the central PB3 generator sent to one,

```text
psi_E : PB3 = <x12,x23> x <c3> -> E,
         x12 |-> X, x23 |-> Y, c3 |-> 1,
psi_P = pi o psi_E : PB3 -> P.
```

Since `c3=x23*x12*x13` (p.44, A.5), the marked value of `x13` is
`Z=(Y*X)^-1`; this is a definition, not an inferred abelian formula.  Put
`N_E=ker(psi_E)` and `N_S4=ker(psi_P)`.  Then `N_E <= N_S4` exactly, because
`psi_P=pi o psi_E`.  The receipt/checker establishes this marked quotient,
the order and irreducibility data, and the 432 source shadows.  It does not
establish a B4 object.

## 2. Literal cofaces and an actual B4 candidate

The paper's maps all point from PB3 to PB4.  With the six pure generators in
the order `(x12,x13,x14,x23,x24,x34)`, the page-49 A.18 formulas are

```text
phi123       : (x12,x23,x13) |-> (x12,          x23,          x13)
phi234       : (x12,x23,x13) |-> (x23,          x34,          x24)
phi12,3,4    : (x12,x23,x13) |-> (x13*x23,      x34,          x14*x24)
phi1,23,4    : (x12,x23,x13) |-> (x12*x13,      x24*x34,      x14)
phi1,2,34    : (x12,x23,x13) |-> (x12,          x23*x24,      x13*x14).
```

These are homomorphisms PB3 -> PB4 by Proposition A.2, not maps PB4 -> PB3.
For `Q` equal to `E` or `P`, define the actual PB4 epimorphism from the
paper's Proposition 3.9 construction:

```text
tilde_psi_Q : PB4 -> Q
x12 |-> psi_Q(x12), x23 |-> psi_Q(x23), x13 |-> psi_Q(x13),
x14 |-> 1,          x24 |-> 1,          x34 |-> 1.
```

The PB4 pure-braid relations A.3 are the defining relations used here; the
three last assignments are not a raw 158 normal closure.  Set

```text
L_E = ker(tilde_psi_E),  L_P = ker(tilde_psi_P).
```

Then `L_E <= L_P <= PB4`, both are finite-index and PB4-normal, and

```text
L_P/L_E ~= ker(pi) = V
```

because `tilde_psi_E` is onto and the restriction of it to `L_P` has image
`V`.  This is the exact one-chief-factor statement before imposing the full
B4 action.

For each literal coface define the pullback kernels
`N_{Q,i}=ker(tilde_psi_Q o phi_i) <= PB3`.  On the marked triple
`(x12,x23,x13)`, their E-images are:

| coface | images in E |
|---|---|
| `123` | `(X,Y,Z)` |
| `234` | `(Y,1,1)` |
| `12,3,4` | `(Z*Y,1,1)` |
| `1,23,4` | `(X*Z,1,1)` |
| `1,2,34` | `(X,Y,Z)` |

The P table is obtained by applying `pi` to every entry.  In particular
`N_{E,123}=N_E` and `N_{P,123}=N_S4`; the intersection of all five pullbacks
is contained in the corresponding `123` kernel.  This is the literal
five-coface construction in the proof of Proposition 3.9.  It is not the
old raw-158 assertion that a cyclic rho orbit equals the A.18 images.

To make the candidate B4-normal, take the exact finite cores

```text
C_E = Core_B4(L_E) = intersection_{b in B4} b L_E b^-1,
C_P = Core_B4(L_P) = intersection_{b in B4} b L_P b^-1.
```

The intersections can be taken over representatives of `B4/PB4 ~= S4`,
because `L_E` and `L_P` are PB4-normal.  They satisfy
`C_E <= C_P <= PB4`, are finite-index, and are normal in B4.  This is the
candidate pair `(K0,H0)=(C_E,C_P)`.  It is the only B4-normal pair obtained
here without fabricating a quotient.  The intended D972 upper object
`M_B4` would still need a separately typed B4-normal isolated construction;
the old PB3 notation `K^(9) intersect N_S4` is not that certificate.

## 3. What the relative kernel actually is

Before taking cores, `L_P/L_E` is exactly one irreducible F2[E]-module `V`.
After taking B4 cores, the result is not justified as one copy of V.  For
each `s in B4/PB4`, let

```text
V_s = s L_P s^-1 / s L_E s^-1 ~= V.
```

There is a canonical B4-equivariant injection

```text
iota : C_P/C_E -> product_{s in B4/PB4} V_s,
       h*C_E |-> (h*(s L_E s^-1))_s.
```

Its kernel is exactly `C_P intersect (intersection_s s L_E s^-1)=C_E`.
Consequently `C_P/C_E` is an explicitly computable B4-stable submodule of
`V^24`.  The five cofaces provide five pullback constraints, but do not
identify this core quotient with `V^5`; the full S4 core can introduce up to
24 coordinates.  No dimension, surjectivity, or nonzero projection is
guessed here.

The exact chief filtration is therefore the following finite calculation:
compute the image `W=iota(C_P/C_E)` over F2, compute all minimal nonzero
B4-stable submodules of W, and recursively quotient by one such module.  A
first factor is `W_1/W_0` for a minimal stable `W_1`; it is an irreducible
F2 module.  It is a single `V` only if the calculation proves dimension 6
and the marked action is the pinned E-action.  If it is a proper submodule or
a subdirect module, that is the actual chief factor.  The current receipt
contains no B4 core permutation action and hence cannot perform this
calculation.

## 4. The exact linear A.18 complex for one factor

Assume a first factor `W1/W0` has been obtained and write it as `V0`.  Fix a
marked H-level pair `(m,f)` and a section of the quotient.  Use right-error
coordinates in `V0` for every marked generator appearing in the PB4
presentation and the operadic generators.  Let `S` be that finite generator
set and let `R0` be the exact PB4 A.3 relators plus the marked B4 action rows.
Define

```text
C0 = V0                              (gauge)
C1 = V0^S                            (generator corrections)
C2 = V0^R0 + V0^Hex1 + V0^Hex2 + V0^Pent5
C3 = V0^Syzygies                     (identities among all C2 rows).
```

The maps are concrete Fox derivatives evaluated in the marked quotient:

```text
d0(a)_s = (1 - T_s)a,
d1      = right-error Fox Jacobian of every row in C2,
d2      = evaluation of every finite relation syzygy among those rows.
```

Thus `C1bar=C1/im(d0)` and the complete obstruction quotient is

```text
Q = ker(d2) / image(d1 : C1bar -> ker(d2)).
```

The two hexagon rows are the literal derivatives of the paper's equations
(2.18) and (2.19), not a rho shortcut:

```text
Hex1 = sigma1*x12^m*f^-1*sigma2*x23^m*f
       *(f^-1*sigma1*sigma2*(x13*x23)^m)^-1,
Hex2 = f^-1*sigma2*x23^m*f*sigma1*x12^m
       *(sigma2*sigma1*(x12*x13)^m*f)^-1.
```

Each evaluates to one in the H-level quotient before its row is linearized.
The five pentagon coface rows are retained as five separate factors

```text
u1 = phi234(f),       u2 = phi1,23,4(f),  u3 = phi123(f),
u4 = phi1,2,34(f),    u5 = phi12,3,4(f),
Pent = (u4*u5)^-1*u1*u2*u3.
```

The `Pent5` part of `d1` is the five-component right-error Fox derivative of
this exact word; it is not the derivative of `rho^4(jf)...jf` unless a
separate word-level equality has been proved.  The rows for the 158 seeds,
if used as a diagnostic, enter only after their five coface images and PB4
normal closure have been replayed.

All syzygies among A.3, Hex1, Hex2, and the five Pent factors are included in
`C3`.  Representative changes are exactly `d0` boundaries.  The induced
action is

```text
T_y(v) = y^-1*v*y in V0,
```

computed from the marked B4 quotient.  If `beta_y` is the class in Q of the
complete residual vector, then the crossed-cocycle identity follows by
induction in this exact quotient:

```text
beta_(y^n) = (1 + T_y + ... + T_y^(n-1))*beta_y.
```

A zero norm class proves a typed lift only after a correction representative
is reconstructed and all PB4 rows, both hexagons, all five Pent rows,
syzygies, marking, charming/heart, onto, representative independence, and
reduction to H have passed.  A zero matrix residual is not sufficient.

## 5. Exponent query

The action order must be derived from the exact matrices of `T_y` on the
computed chief factor.  For each source y, the lossless procedure is:

1. compute `d_y=ord(T_y)` and the order of the marked roof element from the
   independently checked D972 power table;
2. evaluate `N_n(T_y) beta_y` in Q for every requested n;
3. include the source-dependent residue classes and, when a roof loop is
   required, the lcm with the roof order; and
4. accept a lift only when the complete typed correction passes, not merely
   when a scalar norm vanishes.

For characteristic two, `T_y^d=1` implies
`N_(2d)(T_y)=0`, since each d-term orbit is repeated twice.  Therefore the
proposed set `{2,3,4,7,9}` is only a direct-test set: 2 and 4 are theorem-safe
for action orders dividing 1 and 2 respectively, while 3, 7, and 9 are not
safe in general characteristic two.  The fallback set

```text
{2,4,6,14,18} = {2*d : d in {1,2,3,7,9}}
```

is theorem-safe for those five possible action orders, conditional on the
computed order list.  If an action order d outside `{1,2,3,7,9}` occurs,
the fallback must be enlarged to `2d` (and to the required roof lcm).  No
candidate set is promoted without the exact quotient action and source
residues.

## 6. One missing lemma, stated with all data

The remaining bridge is the following single, explicit theorem for the fixed
marked maps above.

**C2SIX B4 core-and-coface chief lemma.**  For the specific epimorphisms
`psi_E,psi_P` and the five maps `phi_i` displayed in Sections 1-2, there
exist finite-index subgroups

```text
K <= H <= M_B4 <= PB4,
K,H,M_B4 in NFI_PB4^isolated(B4),
K <= C_E,  C_P <= H,
```

such that the induced maps on every five coface pullback are well-defined
and representative-independent, `H/K` has a nonzero first B4-stable chief
factor `V0`, and the five coface pentagon and both hexagon maps descend to
that factor.  Moreover, for every marked charming/heart/onto pair r in
`ML(H)`, every accepted correction in the quotient `V0` has a typed lift in
`ML(K)` exactly when its complete class in the Q above vanishes, and the
reduction `ML(K)->ML(H)->ML(M_B4)` is the paper's functorial reduction.

This is a quantified finite-group/typed-operad statement, not a label.  The
current artifacts prove neither the B4 core action and isolation assertions,
the existence/nonzero nature of `V0`, nor the coface descent and lift clause.
Proposition 2.5/3.9 supplies existence of some isolated refinements below a
PB3 kernel; it does not identify these specific cores or provide the claimed
chief section.  Proposition A.2 supplies the five homomorphisms; it does not
make the raw 158 orbit a coface quotient.

## 7. Bounded implementation after the lemma

The smallest versioned follow-up would be:

```text
search/d972_c2six_b4_bridge_v1.py
search/check_d972_c2six_b4_bridge_v1.py
search/certs/d972_c2six_b4_bridge_v1.json
```

Inputs: the pinned E/P generator arrays and hashes; exact PB4 A.3 relators;
the five A.18 word maps; B4/PB4=S4 representatives; the computed core
quotients and B4 action; an isolated-object certificate for each level; and
the independent D972 multiplication/power table.  Outputs: lossless core
and chief-module matrices, coface pullback tables, Fox/syzygy matrices,
per-source correction witnesses, exact exponent residues, and a checker
replay digest.  It must fail closed on missing B4 normality, isolated typing,
core quotient, chief action, coface descent, or any typed gate.  A 325 count
is permitted only after complete `ML(K)` replay and canonical roof
deduplication.  A roof count or raw 158 norm never counts.

The finite core/module calculation should be bounded by the 24 S4 core
coordinates and the 64-dimensional V factors.  The per-source correction
replay is roughly 972 times the supplied exponent residues; a hard CI timeout
must return UNKNOWN rather than truncate witnesses.

No B4-B claim follows from this local construction.  Even after this lemma
and the 325 gate, a cofinal chief system and finite-fibre compatibility are
still required.

C2SIX_B4_CHIEF_BRIDGE_NEEDS_ONE_LEMMA: the explicit B4 core-and-coface chief lemma for the pinned E -> PSL(2,8) maps, including isolated K <= H <= M_B4, a nonzero chief section of C_P/C_E, and typed descent of all five A.18 cofaces.
