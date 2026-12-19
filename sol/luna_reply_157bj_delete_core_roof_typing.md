# Luna reply 157bj — four-deletion core and the exact PB3 typing

## Verdict in one sentence

The four-deletion subgroup (C_N=igcap_i d_i^{-1}(N)) is indeed a
B4-normal finite-index subgroup, and B3 isolatedness of (N) is enough for
isolatedness of (C_N) by a coordinate-kernel argument.  However, its PB3
subgroup in the precise sense of the 2008 paper's (2.4) is **not** (N) for
any of (N_E,N_P,M): the central element (c) is a uniform strictness
witness.  Consequently the canonical (M)-roof with its 972 ((m,f))-keys
is not the induced roof of (C_M), and the typed first-chief-cell/325
conclusion does not follow.

No local GAP, Git, or GHA was run for this audit.

## 1. Primary conventions and exact object

The primary PDF was checked by page images, not only by text extraction:

* p. 9, equation (2.4), defines the PB3 subgroup induced by a B4 subgroup
  as the intersection of the five A.16 coface preimages;
* p. 10 gives (2.5) and the definition of (N^{\rm ord});
* pp. 48–49 give A.16, A.17, and the generator formulas A.18–A.19.

Write the four ordered strand deletions as

\[
d_i:PB_4\longrightarrow PB_3\qquad (1\leq i\leq4).
\]

For (N\triangleleft B_3), (N\leq PB_3), define

\[
C_N:=\bigcap_{i=1}^4d_i^{-1}(N).
\]

The phrase “the induced PB3 subgroup” below means **exactly** the object
obtained by applying 2008 (2.4) to the B4 subgroup (C_N), not merely
(C_N\cap PB_3).  If

\[
\Phi=\{\phi_{123},\phi_{12,3,4},\phi_{1,23,4},
       \phi_{1,2,34},\phi_{234}\}
\]

is the five-map set in A.16, then the exact formula is

\[
 N^{[4]}:= (C_N)_{PB_3}
 =\bigcap_{\phi\in\Phi}\phi^{-1}(C_N)
 =\bigcap_{\phi\in\Phi}\bigcap_{i=1}^4
       (d_i\circ\phi)^{-1}(N).                         \tag{1}
\]

Equation (1) is the lossless induced subgroup.  It has twenty, not one,
conditions.

## 2. (C_N) is B4-normal and finite index

Let (ho:B_4\to S_4) be the strand permutation map.  For (g\in B_4)
and a final deleted strand (i), delete from the braid diagram of (g) the
strand whose initial label is (ho(g)^{-1}(i)), and then perform the
order-preserving relabelling of the three surviving strands.  Denote the
resulting three-strand braid by \(\gamma_{g,i}\in B_3).  The elementary
diagrammatic conjugation identity is

\[
d_i(ghg^{-1})
 =\gamma_{g,i}\,d_{\rho(g)^{-1}(i)}(h)\,\gamma_{g,i}^{-1}
\qquad(h\in PB_4).                                      \tag{2}
\]

The relabelling is part of the definition of \(\gamma_{g,i}\); thus no
unrecorded permutation automorphism remains on the right side.  For a pure
g the same formula is simply homomorphism equivariance, with the deleted
strand of g supplying the conjugator.

If (h\in C_N), then every (d_j(h)) lies in (N).  Since (N) is normal
in (B_3), (2) puts every (d_i(ghg^{-1})) in (N).  Therefore

\[
gC_Ng^{-1}\subseteq C_N,
\]

and applying the same argument to (g^{-1}) gives equality.  Also
(C_N\leq PB_4), because every (d_i) maps (PB_4) to (PB_3) and
(N\leq PB_3).

For finite index, use the homomorphism

\[
D_N=(\pi_Nd_1,\pi_Nd_2,\pi_Nd_3,\pi_Nd_4):
PB_4\longrightarrow (PB_3/N)^4,
\]

where \(\pi_N:PB_3\to PB_3/N\).  Its kernel is (C_N), so

\[
[PB_4:C_N]\leq [PB_3:N]^4<\infty,
\qquad [B_4:C_N]=24[PB_4:C_N].                         \tag{3}
\]

No surjectivity of the joint map (D_N) is needed for (2) or (3).  If a
separate finite certificate proves (D_N) onto, then (and only then) one may
add (PB_4/C_N\cong(PB_3/N)^4).

## 3. Isolation transfer: what is true, and what is not being assumed

Assume (N) is isolated in the B3 charming groupoid.  Let (S) be any
charming B4 shadow with target (C_N), represented by ((m,f)), and write

\[
T_4:PB_4\longrightarrow PB_4/C_N
\]

for its pure source map.  The exact generator-level deletion calculation in
157bb gives, after ordered relabelling,

\[
d_i\,T_4=T_{3,(m,f)}\,d_i\qquad(i=1,2,3,4),                 \tag{4}
\]

where the right-hand expression is read in the corresponding PB3 target
quotient.  The same (f\in[F_2,F_2]) is used; no inner correction or changed
pair is hidden in (4).

There is always a well-defined onto coordinate map

\[
\bar d_i:PB_4/C_N\longrightarrow PB_3/N,
\qquad [h]\longmapsto[d_i(h)]_N,                           \tag{5}
\]

because (C_N\subseteq d_i^{-1}(N)) and (d_i) is onto.  The joint map

\[
PB_4/C_N\longrightarrow(PB_3/N)^4
\]

need not be onto and is not used here.

The right side of (4), followed by \(\pi_N\), is a valid charming B3
shadow with target (N):

* its hexagon equations are the deletion of the B4 equations;
* (fin[F_2,F_2]) is unchanged;
* the F2 map remains onto after passing from the finer quotient
  (F_2/(N^{[4]}\cap F_2)) to the coarser quotient (F_2/(N\cap F_2));
* friendliness also descends, since the induced PB2 index for the finer
  subgroup is a multiple of the index for (N).

This is a map **from (PB_3) into (PB_3/N)**, as in 2008 (2.34); it is
not an assertion that (T_{3,(m,f)}) factors through (PB_3/N) on its
source.  That source/target distinction is essential here.

By B3 isolation,

\[
\ker(\pi_NT_{3,(m,f)})=N.                                \tag{6}
\]

Combining (4)–(6),

\[
\ker(\bar d_iT_4)=d_i^{-1}(N).                            \tag{7}
\]

The coordinate map from (PB_4/C_N) to the product of the four quotients
is injective even without joint surjectivity: if all four coordinates of
\([h]) are trivial, then (d_i(h)\in N) for all i, hence (h\in C_N).
Therefore

\[
\begin{aligned}
\ker(T_4)
 &=\bigcap_{i=1}^4\ker(\bar d_iT_4)\\
 &=\bigcap_{i=1}^4d_i^{-1}(N)\\
 &=C_N.
\end{aligned}                                                   \tag{8}
\]

Thus the implication

\[
N\text{ B3-isolated}\quad\Longrightarrow\quad C_N\text{ B4-isolated}
                                                               \tag{9}
\]

is valid under the exact deletion naturality (4).  It does **not** require
((C_N)_{PB_3}=N), and it does **not** require the joint deletion map to be
onto.  What fails below is the separate canonical-roof identification.

## 4. The exact (2.4) subgroup and the three PB2 tests

Let \(\delta_j:PB_3\to PB_2\) delete the j-th strand of a three-strand
braid.  In the \(\phi_{123}\) coface, the fourth deletion is the identity,
while the other three compositions are, with the same ordered relabelling,

\[
\begin{array}{c|c}
\text{composition}&\text{map }PB_3\to PB_3\\ \hline
d_1\phi_{123}&\phi_{12}\delta_1\\
d_2\phi_{123}&\phi_{12}\delta_2\\
d_3\phi_{123}&\phi_{12}\delta_3\\
d_4\phi_{123}&\mathrm{id}_{PB_3}.
\end{array}                                                     \tag{10}
\]

Here \(\phi_{12}:PB_2\to PB_3\) is the A.17 insertion with
\(\phi_{12}(t)=x_{12}\).  Consequently, every (n\in N^{[4]}) must satisfy

\[
n\in N,qquad
\phi_{12}\delta_1(n)\in N,qquad
\phi_{12}\delta_2(n)\in N,qquad
\phi_{12}\delta_3(n)\in N.                              \tag{11}
\]

These are the three nontrivial deletion-to-PB2 conditions that cannot be
discarded.  The remaining sixteen conditions in (1) are also part of the
exact subgroup; (11) is a necessary slice of (1), not a replacement for the
twenty-map definition.

To evaluate (11), use the primary PB3 decomposition

\[
PB_3=F_2\times\langle c\rangle,
\quad F_2=\langle x_{12},x_{23}\rangle,
\quad c=x_{23}x_{12}x_{13},
\]

and write (n=f c^k), (f\in F_2).  Put
\(a_x=\operatorname{exp}_{x_{12}}(f)) and
\(a_y=\operatorname{exp}_{x_{23}}(f)).  Direct deletion of the pure
generators gives

\[
\delta_1(n)=t^{a_y+k},qquad
\delta_2(n)=t^k,qquad
\delta_3(n)=t^{a_x+k},                         \tag{12}
\]

where (PB_2=\langle t\rangle\).  The three exponents in (12) are the
three linking numbers of the surviving pair; in particular
\(\delta_j(c)=t) for every j.

For the three marked quotients the exact data are:

\[
\begin{array}{c|c|c|c}
N& q_N(c)&\operatorname{ord}(q_N(x_{12}))&N^{\rm ord}\\ \hline
N_E&1&9&9\\
N_P&1&9&9\\
M=K^{(9)}\cap N_P&1&18&18.
\end{array}                                                     \tag{13}
\]

For (N_E), the marked E arrays give (q_E(x_{12})) and
(q_E(x_{23})) of order 9 and kill c.  For (N_P), the pinned PSL(2,8)
quotient has the same marked order 9 and the independent H1 certificate
records (c\in N_P), (N_P^{\rm ord}=9).  For (M), the K^(9) factor has
marked x,y of order 18, the P factor has order 9, and the diagonal product
therefore has x,y of order lcm(18,9)=18; the phase-0 record gives
\(M^{\rm ord}=18).  In all three cases the x12 order equals the displayed
ordinary index, so (11) becomes exactly

\[
\begin{array}{rcl}
\phi_{12}\delta_1(n)\in N&\Longleftrightarrow&a_y+k\equiv0\pmod{N^{\rm ord}},\\
\phi_{12}\delta_2(n)\in N&\Longleftrightarrow&k\equiv0pmod{N^{\rm ord}},\\
\phi_{12}\delta_3(n)\in N&\Longleftrightarrow&a_x+k\equiv0pmod{N^{\rm ord}}.
\end{array}                                                     \tag{14}
\]

Now take the arbitrary-element test at the specific marked element
\(n=c\).  Since (q_N(c)=1), (c\in N), and in (12) it has
\(a_x=a_y=0,k=1).  Each of the three conditions in (14) then asks that
1 be divisible by 9 (for E and P) or by 18 (for M), which is false.  More
explicitly,

\[
d_1\phi_{123}(c)=d_2\phi_{123}(c)=d_3\phi_{123}(c)=x_{12}\notin N,
\qquad d_4\phi_{123}(c)=c\in N.                         \tag{15}
\]

This proves, without an order guess,

\[
(C_{N_E})_{PB_3}=N_E^{[4]}<N_E,qquad
(C_{N_P})_{PB_3}=N_P^{[4]}<N_P,qquad
(C_M)_{PB_3}=M^{[4]}<M.                                  \tag{16}
\]

For an additional check on the full twenty-map formula, composing all five
A.16 cofaces with all four deletion maps on c gives the following target
PB3 words (the columns are cofaces and the rows are deleted strands):

\[
\begin{array}{c|ccccc}
 &123&234&12,3,4&1,23,4&1,2,34\\ \hline
d_1&x_{12}&c&c&x_{12}^{-1}&x_{23}^{-1}\\
d_2&x_{12}&x_{23}&c&c&x_{23}^{-1}\\
d_3&x_{12}&x_{23}&x_{12}^{-1}&c&c\\
d_4&c&x_{23}&x_{12}^{-1}&x_{23}^{-1}&c
\end{array}                                                     \tag{17}
\]

The twelve non-c entries are nonidentity in each of the three marked
quotients.  Table (17) is not needed beyond the witness (15), but it shows
that the failure is a genuine twenty-map failure, not an artifact of one
chosen PB2 coordinate.

## 5. Consequence for the canonical 972 roof and possible repair

For (M), the exact target used by the 2008 B4 construction is

\[
M^{[4]}=(C_M)_{PB_3},
\]

not (M).  Since (M^{[4]}<M), its PB3 quotient is a finer quotient than
(PB_3/M), and its own PB2 subgroup and ordinary index are also the ones
computed from (M^{[4]}) by (2.5).  The map to (PB_3/M) is a legitimate
coarser coordinate map in the isolation argument, but it is not an equality
of targets.  Therefore an isolated B4 object (C_M), even if the B3
isolatedness hypothesis for (M) were supplied, would reduce to the
canonical (M)-quotient only as a **coarse** shadow map.  It does not identify
the induced roof with (GT^\heart(M)), and it does not preserve the exact
972 ((m,f)) keys as the B4 object's own 2008 keys.

The tempting repair “adjoin the required PB2 kernels” is insufficient.  The
ordinary PB2 kernel is \(\langle t^{N^{\rm ord}}\rangle\), so its A.17 image
only adjoins \(x_{12}^{N^{\rm ord}}\), not (x_{12}).  But (15) requires the
full (x_{12}) to be adjoined in order to keep c.  A B3-normal enlargement
containing (x_{12}) contains the braid-conjugate pair generators and hence
the whole (PB_3); it collapses the E/P/M quotient and destroys the
nontrivial (V^4\cong(C_2)^{24}) section.

The other possible repair is to shrink (N) to the fixed-point/intersection
obtained by iterating the twenty-map operator in (1).  That removes c, but
no current certificate gives its exact quotient, ordinary index, isolation,
or compatibility with the E-to-P kernel.  In particular, preservation of
the previously certified

\[
C_P/C_E\cong V^4\cong(C_2)^{24}                         \tag{18}
\]

cannot be asserted for the repaired targets without a new finite kernel
certificate.  Thus there is no presently justified repair that both restores
the equality in (16) and preserves (18).

## 6. Isolation prerequisites and grades

The exact status of the four B3 inputs is:

| input | current evidence | correct grade | consequence |
|---|---|---|---|
| (N_E) | 432/432 source rows settled; strong E presentation and independent finite checker; marked B3 normality replay | cross-checked machine candidate, not Lean verified | (9) gives (C_E) isolated conditional on accepting this B3 gate |
| (N_P=N_{S_4}) | marked PSL(2,8) identity with (N^{\rm ord}=9); 54/54 kernel-trivial rows in H1 re-execution | GAP re-execution candidate; not an independent lossless/Lean certificate | (9) gives (C_P) isolated only conditionally |
| (K^{(9)}) | Theorem 4.3 of 2405.11725 (PDF p. 18) explicitly says every (K^{(n)}) is isolated; (K^{(9)}=K^{(18)}) by the paper's odd-index relation | paper-proof, not Lean verified | usable as the theorem-side isolated input |
| (M=K^{(9)}\cap N_P) | phase-0 order (1,469,664), (M^{\rm ord}=18); isolation left UNKNOWN and normally obtained only from the intersection proposition after a typed (N_P) gate | conditional / UNKNOWN, not isolated | no unconditional isolation claim for (C_M) |

Normality of (N_E,N_P) from the marked \(\theta,\tau\) quotient action is a
useful finite candidate certificate, but it is not by itself an isolation
certificate.  Similarly, the 972 count is a finite candidate measurement with
the recorded UNKNOWN boundary, not a proof that the B4 induced target is M.

## 7. The nested chain and the B4-B boundary

The valid inclusion chain is still

\[
K_0:=C_E\cap C_M\ \leq\ C_M\ \leq\ C_P,                 \tag{19}
\]

because (C_M\leq C_P) follows from (M\leq N_P).  At the exact 2008
PB3 level it induces only

\[
(K_0)_{PB_3}=N_E^{[4]}\cap M^{[4]}
\ \leq\ M^{[4]}\ <\ M,
\]

with the first equality understood from the preimage formula (1).  The
known E/P section (18) remains a finite four-coordinate module statement;
it is not a chief-cell statement for the 2008 Main Line because the PB3
roofs are the strict induced subgroups (N_E^{[4]},N_P^{[4]},M^{[4]}), not
the original marked quotients.

If the B3 isolation gates are upgraded, (9) gives isolated (C_E) and
(C_P), and if the separate M isolation theorem is closed it gives isolated
(C_M).  None of these statements supplies a 325-lift count, a cofinal
B4 chain, or B4-B.  In particular, the exact typing obstruction (16) must
be repaired and re-certified before this cell can be used as a typed first
chief-cell input.

DELETE_CORE_ROOF_TYPING_REFUTED_NPB3_STRICT
