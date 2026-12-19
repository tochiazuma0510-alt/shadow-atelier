# Sol Task762 — hostile mathematical audit of v501

## Ruling

The closed-actual-image idea is sound, and Theorems 2.1 and 3.1 give a useful
way to avoid both an ambient all-generator solve and a fresh membership solve
at every depth.  They become rigorous after a short topology paragraph is
added.

The headline implication in Theorem 4.1 is not yet proved, however.  V388
proves one relative-ideal factor, and v266 proves an ambient Zassenhaus-depth
estimate.  Neither proves that every exact nonlinear source divisor belongs
to \(J^{d+1}P\).  Clause 3 assumes precisely that termwise source membership
for every stage of the recursion.  After clause 2 identifies its evaluator
with \(B\), this is the desired conclusion (3.3), term by term.  Moreover, on
its literal wording clause 3 covers moving-prefix and ordered cross divisors
but does not separately cover the single-factor nonlinear pieces represented
by the \(\tau_i\) terms in v266 (2.2).  Thus Theorem 4.1 is either tautological
under a generous reading of clause 3 or incomplete under its literal reading;
it is not the advertised noncircular derivation from v266/v356/v357/v388.

The later v502 proposal correctly retains the old \(J^d\)-factor in the
v388 prefix/cross terms, but it still omits the per-factor term
\(\delta(c_j)-m_j\), leaves occurrence semilinearity untyped, and passes
through v369's additive inverse-limit fibre without preserving one Fox
ancestry.  Hence v502 Theorem 3.2 does not yet close this gap.

This is a finite mathematical blocker, not a structural failure.  The
smallest repair is the filtered source-Fox congruence stated in section 6
below.  It is an inductive crossed-Fox identity on v369's normalized
monomials, not a new computation, all-generator target solve, or continuous
\(\Lambda\)-linear section.

## 1. Source boundary

I read the primary source, all nine mandatory dependencies, and the later
v502 repair proposal completely.  All have zero CR bytes and a final LF.

| source | bytes | LF | SHA256 |
|---|---:|---:|---|
| `proof_r07_one_member_actual_image_newton_lift_v501.md` | 13,922 | 386 | `f91db1c044ce09f66c3bb5726efcbf875fee32afba40bc6e4e95bde799acd33e` |
| `proof_r07_occurrencewise_transported_jacobian_v357.md` | 11,253 | 340 | `d9da4b848bacc9a07e67cb3b6ec3f229074bc39a81426ef9a9b0d1fc13fbfe26` |
| `proof_r07_free_seed_filtered_commutator_materialization_v369.md` | 13,680 | 401 | `ebd815b45b07c9503b43b0f1e61a6268c7d6d4a1c0f1a1566ef8129d0a3c1fb4` |
| `proof_r07_compact_separated_leading_onto_lift_v377.md` | 12,924 | 451 | `28cea0a0bff23bc84469e151f54946565d7236ecadb374555232abaa18894785` |
| `proof_r07_primitive_relative_ideal_absorbs_ordered_fox_divisors_v388.md` | 11,579 | 364 | `5bb063654346bafbf5404bcaa8910ea40df66d33c48edaf7c248545f57d7d005` |
| `proof_r07_actual_image_square_captures_all_fox_divisors_v389.md` | 9,157 | 301 | `c3a633f968e0d781e3141ad49a16492f3ab42f97c353137436e1543c2093da75` |
| `proof_r07_full_actor_tagged_derivative_and_actual_square_v392.md` | 10,450 | 357 | `af2d3d6eda2cf267a6b80d3e48dcd6d2c3e694db54f2dff40206462f72d0efcb` |
| `proof_r07_reachable_class_one_defect_with_saturation_v382.md` | 14,049 | 570 | `f4ab1232f399653a404c9e19d64c358d3f43d5c219e1c402bdcd7daabbe83b31` |
| `proof_r07_class_two_nonlinear_remainder_vanishes_v356.md` | 6,960 | 250 | `6d2b608fb330f1094551383aa83ae2a32b4d7e9fe45e9b645a4fcae17b9fc58b` |
| `proof_r07_class_two_quadratic_remainder_compiler_v266.md` | 9,543 | 278 | `83637ea8ebd639499269753a31aed9b1f546915d16b63a3da04cbc6f09088bd2` |
| `proof_r07_filtered_same_owner_fox_closure_v502.md` | 10,878 | 291 | `02bef2fe1d252afd8c9b74b2bd0f8bf76eeda48def49709c9e226ea4ff8a25c7` |

No implementation, parent replay, GHA, git operation, or literature search
was used.

## 2. Lemma 1.1: closed powers, equality, and topology

The equality is correct provided every power is explicitly the closed power

\[
 J^dM=\overline{\operatorname{span}_k
 \{j_1\cdots j_dm:j_i\in J,\ m\in M\}}.                 \tag{A.1}
\]

The proof uses the following hypotheses, and no stronger ones:

1. \(k=\mathbf F_3\) is finite and the filtered spaces are Hausdorff and
   linearly compact; equivalently here, completeness with finite-dimensional
   finite quotients makes \(P\) compact;
2. \(J^dP\) is closed, hence compact, for every \(d\);
3. \(L_{\rm amb}\) is Hausdorff, so a compact image is closed;
4. the \(\Lambda\)-action and \(B\) are continuous, allowing a closed-span
   limit to pass through \(B\); and
5. \(B\) is \(\Lambda\)-linear and \(J\) is two-sided.

Continuity and linearity first give

\[
 B(J^dP)\subseteq J^dB(P).
\]

Every algebraic generator on the right is
\(j_1\cdots j_dB(p)=B(j_1\cdots j_dp)\), and \(B(J^dP)\) is compact and
closed, so it contains the closed span.  Hence

\[
 B(J^dP)=J^dB(P).
\]

The same compact-image argument proves that \(N=B(P)\) and each
\(N_d=B(J^dP)\) are closed.  No completeness or separation of the ambient
space is needed for these statements beyond Hausdorffness.

The separatedness conclusion uses the additional, specific hypothesis

\[
 \bigcap_{d\ge0}J^dL_{\rm amb}=0.                       \tag{A.2}
\]

Separation for some unrelated filtration on \(L_{\rm amb}\) is not enough.
Under (A.2), \(N_d\subseteq J^dL_{\rm amb}\) gives
\(\bigcap_dN_d=0\), as claimed.

## 3. Lemma 1.2: v357 applies, but one paragraph is missing

V501 has not explicitly proved the two remaining hypotheses needed to apply
v357 Lemma 2.1 to the **intrinsic** filtration \(N_d\): completeness of \(N\)
for that filtration and finite-dimensional graded pieces.  Both follow from
the stated compact hypotheses, so this is a finite text gap rather than a
new assumption.

The exact missing argument is:

\[
 J^dP/J^{d+1}P\twoheadrightarrow N_d/N_{d+1},           \tag{A.3}
\]

so every graded piece of \(N\) is finite-dimensional.  A compatible system
of cosets in \(N/N_d\) gives nested nonempty closed cosets in compact \(N\);
their intersection is nonempty, and (A.2) makes it a singleton.  Therefore

\[
 N\mathrel{\mathop{\longrightarrow}^{\sim}}
 \varprojlim_d N/N_d.                                   \tag{A.4}
\]

The map in (A.4) is a homeomorphism (compact source, Hausdorff inverse
limit).  Thus \(N\), equipped with \(N_d\), is complete, separated and
linearly compact with finite-dimensional grades.  Since
\(B(J^dP)=N_d\) by definition, \(B:P\twoheadrightarrow N\) is strict and
v357 Lemma 2.1 supplies the continuous filtered \(k\)-linear section.
There is no circular use of leading onto and no \(\Lambda\)-linear section is
needed.

V501 should insert (A.1)--(A.4), and should explicitly carry (A.2) as a
hypothesis of Lemma 1.2 and Theorems 2.1--3.1.  It should also say at the
start of sections 3--4 that the abstract source \(P\) is specialized to
v369's free source \(P_C\); v369 does not materialize elements of an
arbitrary filtered module also denoted \(P\).

## 4. Theorem 2.1: types and strictness are correct

Condition (2.1) at \(d=0\) gives \(T_u(P)\subseteq N_1\subseteq N\), so the
composition

\[
 P\mathrel{\mathop{\longrightarrow}^{T_u}}N
 \mathrel{\mathop{\longrightarrow}^{s}}P
\]

is correctly typed.  Moreover

\[
 K_u(J^dP)\subseteq J^{d+1}P.
\]

Completeness and separation for the closed \(J\)-adic filtration make the
Neumann series converge.  Both \(1+K_u\) and its inverse send \(J^dP\) into
itself; because they are mutual inverses, each restricts to an automorphism
of \(J^dP\), not merely an endomorphism.  No \(\Lambda\)-linearity of \(K_u\)
is used.

The identities are then literal:

\[
 BK_u=BsT_u=T_u,\qquad B_u=B(1+K_u),
\]

and hence

\[
 B_u(J^dP)=B(J^dP)=N_d.
\]

The right inverse has the correct order \(s_u=V_us\): \(V_u\) acts on \(P\)
and \(s\) maps \(N\) to \(P\).  Therefore \(B_us_u=1_N\).  This part is a
valid filtered \(k\)-linear argument.

## 5. Theorem 3.1: the conditional Newton induction is sound

The indexing starts correctly at depth zero.  From
\(z_0=\Phi(w_0)\in N_0=N\), the transported section gives
\(t_0\in J^0P\); its v369 materialization is the one depth-zero lane
correction.  For general \(d\), (2.4) and filteredness give

\[
 t_d=-s_{w_d}(z_d)\in J^dP,
 \qquad B_{w_d}(t_d)=-z_d,
\]

and the expressly assumed (3.3) gives \(z_{d+1}\in N_{d+1}\).  Thus no
new membership choice is used in the induction once (3.3) is available.

V369 supplies an existential materialization for each requested value; a
global nonabelian section is unnecessary.  Item 4 supplies the relative and
commutator typing and Cauchy product.  For each fixed \(e\), all
\(z_d\) with \(d\ge e\) lie in the closed set \(N_e\); continuity therefore
puts the limit in every \(N_e\), and (A.2) makes it zero.  This fills the
minor limit sentence omitted in v501.

Accordingly Theorem 3.1 is a valid conditional theorem:

\[
 \text{one full member}+(2.1)+(3.3)+\text{materialization/continuity}
 \Longrightarrow \Phi(w_\infty)=0.                     \tag{A.5}
\]

It does not smuggle in repeated **linear** membership.  But if (3.3) is
merely renamed as clause 3 at every requested pair, the promised structural
closure has not been proved; that is the issue in Theorem 4.1.

## 6. Theorem 4.1: exact nonlinear inventory and missing \(J\)-depth

The cited results provide the following, no more:

| exact term | cited conclusion | missing conclusion |
|---|---|---|
| transported moving-prefix term | v357 gives \((k_o(u)-1)\rho_{o,*}(t)\), with one relative coefficient | that \(\rho_{o,*}(J^dP)\subseteq J^dP_o\) in the same source owner, hence source depth \(d+1\) |
| difference between one v369 monomial word and its additive source value | v369 identifies its values in the cumulative elementary-abelian images | an exact path-bearing Fox congruence modulo \(J^{d+1}\) |
| cross term between ordered materialization factors | v388 (3.2) gives \((p_{r-1}-1)\delta(d_r)\) and only proves membership in \(IP\) in general | that the particular \(\delta(d_r)\) is already in \(J^dP\) |
| cross term between literal H1/H2/A.18 factors | v388 gives primitive generation by one relative ideal | retention of all \(d\) source factors, compatible at the inverse limit |
| first self-quadratic term | v356 kills the exact aggregated class-two term under its zero-exponent and complete-path hypotheses | no gap if clause 4 really authenticates those hypotheses |
| later terms with at least two new occurrences | v266 gives ambient Zassenhaus depth at least \(2r\) | membership in the intrinsic actual image \(B(J^{d+1}P)\); ambient depth alone does not imply it |

V389 explicitly leaves the ambient filtered Fox estimate open, and v392
proves the full **linear** actual square conditional on the physical ABI.
Neither silently upgrades the last column of this table.  V382 makes the
same ambient/intrinsic distinction through its positive-depth saturation
classes.  Choosing \(N=B(P)\) removes a saturation quotient only after a
source element in the correct \(J\)-power has actually been exhibited.

There is also an indexing error in the last paragraph of the proof.  At
Newton stage \(d\), v369 places the correction in
\(\mathscr D_C^d\subseteq P_{d+1}\).  V266 Lemma 5.1 must therefore be
applied with

\[
 r=d+1\quad(d\ge1),\qquad 2r=2d+2\ge d+3=r+2,           \tag{A.6}
\]

not with the unexplained estimate \(2d\ge d+1\).  Even (A.6) is only an
ambient group-filtration estimate; it is not the missing source-\(J\) result.

Finally, v388/v389 define \(\Sigma\) on \(IP\), not on all of \(P\).
Equation (4.1) should read

\[
 \Sigma|_{J^aP}=B|_{J^aP}\qquad(a\ge1),                \tag{A.7}
\]

unless a separate extension of \(\Sigma\) to \(P\) is defined.  Only
\(a=d+1\ge1\) is needed in the proof.

### Assessment of the proposed free tagged-syntax repair

The proposed repair is the right finite repair, but only with a precise
scope.  Work before quotienting in a free, occurrence-tagged instruction
algebra which contains the **entire** materialization grammar as well as the
outer H1/H2/A.18 product grammar.  Mark the correction leaves whose retained
sources lie in \(J^dP\), and define the linear extraction recursively.  The
structural invariant to prove is

\[
 \text{exact tagged evaluation}
 -\text{constant evaluation}
 -\text{one-leaf linear extraction}
 \in J^{d+1}P_{\rm tag}.                                 \tag{S.1}
\]

The one-leaf terms with no additional relative
**difference-from-one** must aggregate to \(B_w(t)\).  Every other term must
contain, in addition to a depth-\(d\) leaf, at least one of

\[
 k_o(u)-1,\qquad x_1\cdots x_{r-1}-1,\qquad p-1
 \quad(p\text{ relative}).                              \tag{S.2}
\]

The induction has finitely many constructor cases: multiplication, inverse,
conjugation by a fixed tagged actor, fixed-to-moving prefix replacement, the
normalized nested-commutator materializer, and the frozen finite
eleven-occurrence aggregation.  A fixed actor is a filtered **unit**, not an
extra \(J\)-factor; the proof must expose an actual difference-from-one as
in (S.2).  This rules out the otherwise invalid argument that merely counts
all prefixes.

Three conditions are indispensable:

1. every occurrence substitution is semilinear over a registered ring map
   \(\alpha_o\) with \(\alpha_o(J)\subseteq J_o\), and every fixed action
   preserves all \(J_o\)-powers; its underlying group map must send the
   relative lower-\(3\)-central series into the corresponding occurrence
   series;
2. the full-action/same-owner quotient is a filtered source map
   \(q:P_{\rm tag}\to P\), with its exact evaluator factoring as
   \(\Sigma=Bq\) on positive powers; and
3. the constructors above exhaust the **literal** residual, including
   inverse slots and the single-factor nonlinear terms denoted
   \(\tau_i\) in v266, rather than only its associated-graded or
   ordered-cross part.

The depth-zero exceptional self term may be a declared rewrite to zero only
after the exact v356 hypotheses have been authenticated.  At positive
depth, the nested-commutator constructor itself must supply the extra
relative difference; v266's ambient \(2r\)-depth estimate cannot replace
this source statement.

Under these conditions, structural induction proves (S.1), and filtered
descent gives, without circularity,

\[
 \epsilon_d(w,t)=B(r_d),\qquad
 r_d=q(r_{d,\rm tag})\in J^{d+1}P.                       \tag{S.3}
\]

Thus the proposal can turn clause 3 from an assumption into a finite
syntax/ABI lemma.  It does not do so merely by naming a “residual syntax”:
one must prove the constructor invariant and the exact factorization through
the filtered source quotient.

The necessity of the last two requirements is real.  For example, take
\(P=k[[x]]\), \(J=(x)\), let
\(B(p)=(p,0)\) in
\(L_{\rm amb}=k[[x]]\oplus k[[x]]e\), and append the unlisted
single-factor term \(x^{d+1}e\) to the exact residual.  It has the expected
ambient depth and does not change the linear square, but it is not in
\(B(J^{d+1}P)\).  Likewise, an unfiltered same-owner quotient may send a
tagged \(J^{d+1}\)-expression to a shallower source class.  These are
countermodels to the abbreviated argument using only v266 plus v392, not to
the completed tagged-syntax lemma above.

### Audit of the v502 repair proposal

V502 makes one genuine advance.  Its Lemma 1.1 is correct, and for a
**fixed exact source ancestry** its filtered v388 calculation is exactly the
right one:

\[
 m_j\in J^dP,\quad p_{j-1}-1\in J
 \quad\Longrightarrow\quad
 \sum_j(p_{j-1}-1)m_j\in J^{d+1}P.                       \tag{V.1}
\]

If the physical ordered-cross term is in fact
\(\Sigma_w\) of the source in (V.1), then
\(\Sigma_w=B_w|_{JP}\) puts its aggregate in
\(B_w(J^{d+1}P)\).  The same argument proves the transport inclusion for a
moving-prefix difference.  Thus v502 Lemma 1.1 and this **conditional**
cross-divisor consequence may be connected to v501.

V502 Theorem 3.2 is not yet connectable.  The omitted exact identity is

\[
\begin{aligned}
 \delta_o(c_1\cdots c_s)-\sum_j\bar m_{o,j}
  ={}&
 \sum_j\bigl(\delta_o(c_j)-\bar m_{o,j}\bigr)\\
 &+\sum_j(c_1\cdots c_{j-1}-1)\delta_o(c_j),
\end{aligned}                                           \tag{V.2}
\]

where \(\bar m_{o,j}\) is the occurrencewise image of the retained source
piece.  V502 (1.4)--(1.5) controls only the second line after one already
knows that \(\delta_o(c_j)\) retains depth \(d\).  It does not control the
first line, which is exactly the single-factor nonlinear ancestry omitted
from the linear value \(B_w(t)\).  The required statement is

\[
 \delta_o(c_j)-\bar m_{o,j}\in J_o^{d+1}P_o.             \tag{V.3}
\]

Neither v369's equality in cumulative elementary-abelian values nor v266's
ambient Zassenhaus estimate proves (V.3).  V356 kills the authenticated
aggregate class-two value at the exceptional first step, but it does not
prove the all-degree source congruence.  Accordingly, v502 Theorem 3.2
item 3 merely says that “retaining” ancestry expresses the term by a source
divisor of the desired depth.  Read narrowly, that assertion is unsupported;
read broadly enough to include (V.3), it assumes the missing conclusion.

The first nested commutator is already an exact witness to the omitted
summand.  With \(\delta(p)=0\), \(\delta(a)=e\),
\(m=(p-1)e\), and \(c=\partial_p(a)=[p,a]\), the crossed rule gives

\[
 \delta(c)=(p-c)e,\qquad \delta(c)-m=(1-c)e.              \tag{V.3a}
\]

Thus the materialized word does not have Fox source literally equal to
\(m\).  The desired conclusion follows only after proving
\(c-1\in J^2\), and its higher-depth analogues, by the
augmentation/lower-\(3\)-central induction.  This is precisely the missing
finite source-Fox lemma, not a consequence of the additive materialization
value.

Inverse factors make the same gap visible rather than repairing it.  If
\(c\) has linear source \(m\), the exact comparison is

\[
 \delta_o(c^{-1})-(-m)
 =-c^{-1}\bigl(\delta_o(c)-m\bigr)+(1-c^{-1})m.           \tag{V.4}
\]

The second term gains one relative factor, while the first has the required
depth only after (V.3).  Thus v502's citation of the inverse Fox identity is
not by itself a proof.

The occurrencewise hypothesis also needs a typed formulation.  For every
slot \(o\), specify a continuous actor-ring map
\(\alpha_o:\Lambda\to\Lambda_o\), a relative ideal \(J_o\), and a
semilinear source map satisfying

\[
 \rho_{o,*}(\lambda m)=\alpha_o(\lambda)\rho_{o,*}(m),
 \qquad \alpha_o(J)\subseteq J_o.                        \tag{V.5}
\]

Then \(\rho_{o,*}(J^dP)\subseteq J_o^dP_o\).  The full-action aggregation
must in addition be a filtered quotient from the tagged direct source to the
single owner \(P\), and the actor maps and quotients must commute with every
reduction.  The underlying group substitution must also carry the relative
lower-\(3\)-central series to the occurrencewise series (functoriality then
supplies this once the group map is actually typed).  V502 Definition 2.1
says only that semilinearity is “included”;
it does not state (V.5) or the filtered quotient diagram.  No common action
on the eleven target components is required.

There is a separate completion issue.  V369's compact fibre \(X_n\) fixes
only the cumulative additive value of a materialized word.  Two points in
that fibre can have different Fox ancestry; v266 explicitly warns that the
ordered word representative matters.  Therefore finite decompositions
\(t=\sum_jm_j\) chosen independently at successive quotients do not define
one compatible source remainder.  Either construct a canonical continuous
tagged compiler, or replace \(X_n\) by nested closed **joint** fibres of
pairs

\[
 (c,r)\quad\text{with}\quad
 [c]_{\le n}=\tau(t)_{\le n},\quad
 r\in J^{d+1}P,\quad
 [\delta(c)-\rho(t)-r]_{\le n}=0,                        \tag{V.6}
\]

including all owner tags and the exact physical evaluator.  The finite
normal-form induction proves nonemptiness; compactness of the product and
closedness of \(J^{d+1}P\) then give one common pair in the inverse limit.
Plain closedness after choosing an arbitrary point of each v369 fibre, as
in v502 line 215, is insufficient.

Finally, the indices must not be mixed.  At Newton index \(d\),
\(c_d(t)\in\mathscr D_C^d\subseteq P_{d+1}\).  For the later terms one may
apply v266 with

\[
 r=d+1\ge2\quad(d\ge1),\qquad
 2r=2d+2\ge r+2=d+3.                                    \tag{V.7}
\]

This is an ambient skip-layer statement only.  The source conclusion needed
by v501 remains (V.3) with \(J^{d+1}\).  V502 has no explicit wrong
numerical inequality, but Theorem 3.2 item 3 conflates these two depths.

Consequently, v502 can replace v501 clause 3 only after (V.2)--(V.6), or the
equivalent tagged-syntax invariant (S.1), is inserted and proved.  That is a
finite algebra/ABI repair.  It does not require an all-generator solve or a
new per-depth computation.

### Smallest noncircular replacement for clause 3

Replace clause 3 by a **filtered generator Fox ABI**, and prove the following
source lemma before Theorem 4.1.

For each occurrence \(o\), let \(P_o\) be its retained free source module,
\(J_o\) its relative ideal, \(\rho_{o,*}\) its source substitution, and
\(\delta_o\) its exact crossed Fox chain.  Require the same-owner ABI only on
these named maps and require

\[
 \rho_{o,*}(J^aP_C)\subseteq J_o^aP_o,
 \qquad k_o(u)-1\in J_o,                                \tag{A.8}
\]

with fixed prefixes acting by filtered units.  For a normalized v369
monomial

\[
 v=(p_d-1)\cdots(p_1-1)g e_i\in J^dP_C
\]

and its actual nested-commutator materialization

\[
 m(v)=\partial_{p_d}\cdots\partial_{p_1}({}^g\bar a_i),
\]

prove from the crossed Fox rule, inductively in \(d\), the leading
congruence

\[
 \boxed{
 \delta_o(m(v))-\rho_{o,*}(v)\in J_o^{d+1}P_o.}         \tag{A.9}
\]

Equivalently, put

\[
 y=\partial_{\rho_o(p)}(\rho_o(x)).
\]

The crossed Fox rule (with the context letter having zero seed derivative)
gives the literal identity

\[
 \delta_o(\partial_p x)
 -(\rho_o(p)-1)\delta_o(x)
 =(1-y)\delta_o(x).                                    \tag{A.10}
\]

If \(x\in P_{a+1}\), then \(y\in P_{a+2}\).  The standard augmentation
inclusion \(P_{a+2}-1\subseteq J_o^{a+2}\) follows inductively from
\([P_n,P]\subseteq P_{n+1}\) and
\(P_n^3\subseteq P_{n+1}\), using the commutator product identity and
\(z^3-1=(z-1)^3\) in characteristic three.  Hence, when also
\(\delta_o(x)\in J_o^aP_o\), the right side of (A.10) lies in
\(J_o^{a+2}P_o\).  This proves (A.9) inductively, with inverse slots kept in
the exact printed order.  The finite physical gate is equality of the base
seed/action maps and the full actor owner; the induction then supplies every
depth.  It is not a separate membership test at every depth.

For an ordered finite materialization \(c=\prod_rx_r\), the exact product
rule then gives

\[
 \delta_o(c)-\sum_r\delta_o(x_r)
 =\sum_r(x_1\cdots x_{r-1}-1)\delta_o(x_r).             \tag{A.11}
\]

Each \(x_r\) is relative, so its preceding-prefix difference lies in
\(J_o\); (A.9) makes \(\delta_o(x_r)\in J_o^dP_o\).  Hence every term in
(A.11) lies in \(J_o^{d+1}P_o\).  Likewise (A.8) gives the moving-base term

\[
 (k_o(u)-1)\rho_{o,*}(t)\in J_o^{d+1}P_o.              \tag{A.12}
\]

The proof must state that the literal residual ratio has no terms outside
the exact crossed-Fox expansion (A.9)--(A.12), except the first aggregated
term killed by v356.  For \(d\ge1\), all new-new terms must be identified
inside (A.11); citing only v266's depth bound is insufficient.  Finite sums
do not automatically cover an arbitrary element selected from v369's
existential fibre.  For completed \(t\), take the inverse limit of the
**joint** closed fibres of pairs consisting of (i) a finite normal-form
materialization and (ii) its source remainder in \(J^{d+1}P\).  The finite
monomial construction makes these fibres nonempty; compatibility makes them
nested; compactness supplies one materialization and one compatible source
remainder simultaneously.  This uses no continuous global selector, but it
must be said explicitly.  Merely choosing an arbitrary point of v369's
larger additive-value fibre does not preserve the Fox remainder certificate.

The compatible same-owner aggregation and (A.7) then send the selected
source remainder to

\[
 B(J^{d+1}P_C)=N_{d+1}.
\]

This replacement is genuinely stronger than the available prose but much
smaller than an all-depth computation.  It exposes exactly what must be
proved algebraically and exactly what remains a finite physical ABI
authentication.  Until (A.9)--(A.12) and the exhaustive term identity are
inserted, clause 3 is the desired image-closure law in source-language form.

## 7. Formal theorem versus actual R07 gates

After the topology paragraph, Lemmas 1.1--1.2 and Theorems 2.1--3.1 are
paper-valid.  Theorem 4.1 is not presently paper-closed for the reason above.
After the finite source-Fox lemma is supplied, it will still be conditional
on the already identified physical facts: one compatible full-actor owner,
the same-owner aggregation/materialization and divisor restriction, complete
boundaries/localization, and the zero-exponent first correction.  None is
proved merely by endpoint equality.

V501 correctly refuses to identify the endpoint A0 candidate with the full
path-bearing member (3.4).  It also correctly leaves the P1 path replay,
physical square, compatible relative pro-\(3\) lift, mixed-prime and
perfect-core gates, settlement, fake, and Ihara status open.

The precise route consequence safe as a standalone conditional lemma now is
(A.5): one full path-bearing member plus the separately assumed internal
transport and intrinsic image-closure laws yields one coherent zero-residual
value on the registered relative pro-\(3\) lane.  V502 Lemma 1.1 and (V.1)
may also be recorded as filtered ideal algebra, with its ordered-cross
consequence explicitly conditional on exact same-owner source ancestry.  It
is **not** yet safe to record the stronger v501 (5.1) consequence, nor v502
Theorem 3.2, as establishing those two laws.

The finite blocker list is exact:

1. add (A.1)--(A.4) and explicitly propagate ambient \(J\)-separation and
   the specialization \(P=P_C\);
2. replace circular clause 3, equivalently v502 Theorem 3.2 item 3, by the
   source-Fox congruence and exhaustive identity (V.2)--(V.4)/(A.8)--(A.12);
   type occurrence semilinearity and filtered descent as in (V.5), preserve
   one owner in the completed joint fibre (V.6), use the index (A.6)/(V.7),
   and restrict \(\Sigma\)'s domain as in (A.7).

No additional computation or implementation requirement follows from this
audit.

SAFE_TO_RECORD_IN_V220=no

VERDICT=FAIL_WITH_FINITE_BLOCKERS
