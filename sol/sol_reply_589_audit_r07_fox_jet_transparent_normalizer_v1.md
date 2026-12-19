# Task 589 - independent audit of v461 Fox-jet transparency

## Verdict

**PASS_AFTER_REPAIR**

The fixed-quotient Fox-jet argument and the constructive equality
\(S_Q=K_Q\) are sound. In particular, zero in
\(H_1(R_Q;\mathbf F_3)\) really is the zero Cayley-graph Fox cycle, and no
v394-style common actor is needed. Two local but load-bearing repairs are
required before v461 may be accepted:

1. Section 4 must state and prove the occurrence-wise naturality/factorization
   hypothesis. Equality for one \(\operatorname{jet}_Q\) is a congruence for
   ordinary group contexts, but it does not by itself pass through an
   arbitrary typed occurrence substitution \(\rho_{Q,o}\).
2. Equation (5.1) is not a well-typed identity on the unaugmented stage spaces
   \(D_Q\). The normalizer depends on literal-word \(\nu\)-ancestry, which is
   deliberately invisible to quotient/Fox-jet data. Compatibility is true
   for evaluations of one common normalized literal instruction, and should
   be stated in that form.

These repairs do not change the five-row conclusion at order 54,432, do not
change a physical image or the v220 numerator, and do not require a new
normalizer word.

## Frozen receipt

| object read in full | bytes | lines | SHA-256 |
|---|---:|---:|---|
| sol/sol_task_589_audit_r07_fox_jet_transparent_normalizer_v1.md | 1,714 | 35 | d8c4106e2a31adca8818d57a3ffbb59b453f2300afe0dbf62389a56463a966e9 |
| sol/proof_r07_fox_jet_transparent_normalizer_v461.md | 6,918 | 194 | cbf24a9feb2233a2708858d7cca8f74c2d5c21231ac341b3caf910b892483e62 |
| sol/proof_r07_explicit_normalizer_words_v459.md | 5,334 | 181 | 9550faa47544952d12eac89fe61ccc46ccb155f105043b86724443abb9fa95e7 |
| sol/proof_r07_uniform_coarse_tower_normalizer_v460.md | 4,011 | 137 | 4ab676e82c4993e3ae05c69f51dca1e8affb9cfcaa96cc37f06195a1065cf9b5 |
| sol/proof_r07_first_rung_seven_functional_legality_v457.md | 8,860 | 292 | d4e56372a5bf1972b8b698ad6d1c4a56db837334ee07ec90f8c600660cf5d9e4 |
| sol/proof_r07_instruction_tree_relative_layer_lift_v395.md | 9,347 | 273 | 92ac7e6d4810b81b5e63364febc4e359bc08837a9353d90a232c6dc6b7b15c37 |
| sol/sol_reply_585_audit_r07_explicit_normalizer_words_v1.md | 4,033 | 88 | 3aba6f43d9c85fd5efe6854f9270376f3a2da513abc1b8161604b5194b843c1e |
| sol/sol_reply_586_audit_r07_uniform_coarse_tower_normalizer_v1.md | 3,198 | 82 | ff0fc203df498ada33c6903a138a8f20e00b0d220d1300bc5635bf827638b954 |

The one-byte v461 typesetting repair at line 91 is included in the receipt
above. No proof, code, workflow, GHA run, or Task565 object was changed or
launched.

## 1. Section 1: zero homology class is a literal zero Fox row - sound

Let \(X_Q\) be the two-generator Cayley covering graph of the rose associated
to \(R_Q=\ker(F\to Q)\). Over \(k=\mathbf F_3\),

\[
 C_1(X_Q;k)=k[Q]e_x\oplus k[Q]e_y,
 \qquad C_2(X_Q;k)=0.
\]

For \(w\in R_Q\), the Fox fundamental formula makes its evaluated right Fox
row \(\partial_Qw\) a 1-cycle. The lifted-loop/Hurewicz identification sends
the class of \(w\) in \(H_1(R_Q;k)\) to exactly that cycle in
\(H_1(X_Q;k)\). Since \(C_2=0\),

\[
 H_1(X_Q;k)=\ker(d_1),\qquad \operatorname{im}(d_2)=0.
\]

Consequently \([w]=0\) if and only if the complete Fox 1-chain itself is
zero. There is no hidden two-boundary quotient. Thus the v459-v460 equality
\([r_i^9]=9[r_i]=0\) legitimately yields
\(\partial_Qc_i=0\), not merely a homologous replacement. This conclusion
applies to each registered occurrence quotient once its own word map is
shown to factor through \(Q_0\); that missing typing step belongs in Section
4, not in the Cayley-graph argument itself.

## 2. Sections 2 and 3: invisible words and fixed group contexts - sound

The audited v459 data supply literal \(c_x,c_y\in\Omega\) with
\(\nu(c_x)=e_x\) and \(\nu(c_y)=e_y\). V460 supplies
\(J_Q(c_x)=J_Q(c_y)=0\) for every quotient \(Q_0\twoheadrightarrow Q\).
Their quotient values are also one, hence both first jets are the identity.

For a fixed quotient map, the Fox product law gives a homomorphism

\[
 \operatorname{jet}_Q:F\longrightarrow Q\ltimes k[Q]^2
\]

(with the equivalent right-semilinear convention if right rows are used).
Equality in its target is therefore a group congruence. Multiplication,
inverse, conjugation, commutator formation, constants, repeated holes, and
any ordinary fixed group-word context preserve it. This proves (3.2) and
(3.3) for a same-sorted fixed context, with no averaging and no equation
between distinct occurrence actions. In particular it never exchanges
\((p-1)\delta(a)\) with \((a-1)\delta(p)\).

The limitation is important: applying a separate occurrence homomorphism
\(\rho_{Q,o}\) is not merely another multiplication/inversion node. In
abstract terms it preserves jet equality only after showing that it sends
\(\ker(\operatorname{jet})\) into the appropriate occurrence-jet kernel.
Section 3 is correct, but it cannot silently supply that premise for Section
4.

The normalization calculation itself is exact:

\[
 \nu(c c_x^{-a}c_y^{-b})=(a,b)-ae_x-be_y=0,
 \qquad
 \operatorname{jet}_Q(c c_x^{-a}c_y^{-b})
 =\operatorname{jet}_Q(c).
\]

It uses only \(c,c_x,c_y\in\Omega\) and does not claim that
\(\mathcal N\) is a nonabelian homomorphism.

## 3. Section 4: occurrence factorization needs an explicit typed lemma

V395 deliberately retains eleven different maps, prefixes, inverse
conventions, signs, and actor actions. A single unindexed equation (3.3)
does not formally imply that all eleven occurrence rows agree. The intended
argument is available and remains occurrence-wise: v459's pinned relators
vanish under the five registered substitutions, so each of the repeated
eleven occurrence maps factors through \(Q_0\). For each occurrence \(o\),
the pre-normalizers \(r_x,r_y\in\Omega_0\) therefore have occurrence quotient
value one. Directly in characteristic three,

\[
 \partial_{Q,o}(r_i^9)
   =\sum_{j=0}^{8}\overline{r_i}^{\,j}\partial_{Q,o}(r_i)
   =9\partial_{Q,o}(r_i)=0.
\]

This proves invisibility separately in every occurrence and is stronger than
an unsupported common-action identification.

Replace v461 lines 113-129 by the following language (notation may be adapted,
but all hypotheses must remain explicit):

> For each registered occurrence \(o\), let
> \(\sigma_{Q,o}:F\to P_{Q,o}\) be its actual word homomorphism, including its
> registered substitution, and let \(j_{Q,o}\) be the resulting quotient-value
> plus Fox-row jet before prefix/sign/inverse processing. Each
> \(\sigma_{Q,o}\) factors through \(Q_0\): its underlying substitution is one
> of the five maps on which the complete \(q_1,\ldots,q_{19}\) roster vanishes.
> Hence \(r_x,r_y\in\ker\sigma_{Q,o}\), and the ninth-power Fox formula gives
> \(j_{Q,o}(c_x)=j_{Q,o}(c_y)=j_{Q,o}(1)\) over \(\mathbf F_3\).
> Let \(E_Q=(j_{Q,o})_{o=1}^{11}\). For the registered word-level
> linearized operator, the same-owner ABI means precisely that there is a
> fixed typed aggregation/localization map \(A_Q\), retaining every prefix,
> actor, inverse convention, sign, and H1/H2/pentagon tag separately, with
> \(B_Q^{\rm raw}=A_Q\circ E_Q\). Componentwise jet congruence now gives
> \(E_Q(\mathcal N(c))=E_Q(c)\), and therefore
> \(B_Q^{\rm raw}(\mathcal N(c))=B_Q^{\rm raw}(c)\).

If the claimed eleven maps have not in fact been authenticated as the five
\(Q_0\)-factoring substitutions, the last paragraph must instead be stated
conditionally on that finite ABI gate. V461 is a paper identity for an
operator with this registered factorization; it is not evidence that an
implementation or the still-open v392 same-owner gate realizes it.

### Constructive \(S_Q=K_Q\) and the five rows

This part survives independently of the physical factorization. Given a
word-bearing \(c\in\Omega\), \(\mathcal N(c)\in\ker\nu\) and
\(J_Q(\mathcal N(c))=J_Q(c)\). Thus every element of
\(K_Q=J_Q(\Omega)\) has a word-bearing preimage in \(\ker\nu\), while the
reverse inclusion is immediate:

\[
 S_Q=J_Q(\ker\nu)=J_Q(\Omega)=K_Q.
\]

The construction is literal once a raw word ancestry \(c\) is retained; it
is not a canonical section from an ancestry-free row of \(K_Q\). At
\(Q_2\), v457 gives \(K_2=\ker\tau_2\) of codimension five, so exactly the
five \(\tau_2\) rows cut out the zero-normalized raw Fox source. Replace
lines 139-144's phrase “the A0 physical membership test needs ... only” by:

> Within the raw source-legality component at order 54,432,
> \(S_2=K_2=\ker\tau_2\); hence normalized exponent adds no source-legality
> row beyond the five \(\tau_2\) coordinates. The physical H1/H2/pentagon
> map, typed boundary image, and positive literal ancestry remain separate
> gates. On a word-bearing positive raw ancestry, (3.1) gives the explicit
> zero-\(\nu\) ancestry with the same physical residual under the preceding
> occurrence-factorization hypothesis.

This is the precise constructive meaning of “only five legality rows.”

## 4. Section 5: (5.1) must be moved to the word-bearing source

The preamble to (5.1) points in the right direction, but the displayed
formula is not defined on the v395 spaces as written. There
\(r_Q^D:D_{Q'}\to D_Q\) is a reduction of finite legal correction data,
whereas \(\mathcal N\) is defined from the ordinary exponent of a literal word
in \(\Omega\). The latter does not descend to quotient/Fox data. Indeed,
\(c\) and \(c c_x\) have the same quotient value and every coarse Fox jet, but

\[
 \nu(c c_x)=\nu(c)+e_x.
\]

Thus no operation \(\mathcal N:D_Q\to D_Q\) can be inferred from an
unaugmented \(D_Q\) element. This is exactly why literal ancestry, or an
explicit \(\nu\) coordinate, is indispensable.

Replace lines 148-155 by:

> Let \(T\) be one word-bearing source instruction with literal realization
> \(w(T)\in\Omega\), and put \(a,b=\nu(w(T))\). Define the normalized source
> instruction \(\mathcal N^{\rm lit}(T)\) by appending the fixed literal
> suffix \(c_x^{-a}c_y^{-b}\) before any floor is evaluated. Let
> \({\rm ev}_{Q'}\) and \({\rm ev}_Q\) be the two registered occurrence-wise
> evaluations and assume the v395 naturality condition
> \(r_Q^D{\rm ev}_{Q'}(U)={\rm ev}_Q(U)\) for every word-bearing instruction
> \(U\), including the two fixed suffix words. Then
> \[
> r_Q^D{\rm ev}_{Q'}(\mathcal N^{\rm lit}(T))
>   ={\rm ev}_Q(\mathcal N^{\rm lit}(T)).
> \]
> Hence one and the same normalized literal instruction is compatible with
> both coarse floors. It is permissible to rewrite the right side as
> \(\mathcal N_Q(r_Q^D{\rm ev}_{Q'}(T))\) only if the stage object has been
> augmented by authenticated literal/\(\nu\) ancestry and
> \(\mathcal N_Q\) has been defined on that augmented type.

Line 160 also says incorrectly that \(\nu\) “vanishes on conjugates.” The
correct identities, with domains stated, are

\[
 \nu(cd)=\nu(c)+\nu(d),\quad
 \nu(c^{-1})=-\nu(c),\quad
 \nu(scs^{-1})=\nu(c),\quad
 \nu([s,c])=0
\]

for \(c,d\in\Omega\) and \(s\in F\); normality puts the conjugate and
\([s,c]\) in \(\Omega\). Therefore products and inverses of zero-\(\nu\)
correction leaves stay zero, arbitrary actors may conjugate them without
changing \(\nu\), and commutators have zero exponent. One must not evaluate
\(\nu\) on an actor leaf outside \(\Omega\), nor claim that an arbitrary
multiplication-typed tree remains a correction word.

With this replacement, normalized-exponent bookkeeping is eliminated only
for common-source, word-bearing instructions on the finite coarse tower.
Nothing about the relative image has been proved.

## 5. Section 6 and claim boundary - sound after the two repairs

V461 correctly stops at \(\Omega_0\). Below it, \(r_x,r_y\) need not lie in
the finer relation kernel; then the ninth-power derivative is a geometric
sum with nontrivial quotient value and need not vanish. The coarse argument
cannot be recycled there.

The note also expressly leaves

\[
 B_{n+1}(\ker r_n^D)=\ker r_n^L
\]

and the class-specific v395 defect membership open. Fox-jet transparency
does not supply a raw physical solution, does not alter H1/H2/pentagon or
boundary images, and does not add an element to the v220 A0 numerator. It
only says that a word-bearing raw solution, if independently found, may be
replaced by a zero-\(\nu\) word with the same registered coarse occurrence
jets. No statement about a cofinal lift, COMMON, fake, or Ihara follows.

Accordingly the final ledger should qualify “all occurrences preserved” by
the explicit occurrence-factorization ABI and should read “five raw
source-legality rows,” not five equations for the entire physical membership
problem. Subject to those exact local replacements, the mathematical
corollary is sound. verified=false.

---

## Repair Re-audit - current repaired v461

### Final verdict

**PASS**

I reread the complete current v461 and checked it against every exact repair
requirement above. Both load-bearing defects are discharged; no further
mathematical repair is required.

### R1. Occurrence-wise Fox-jet bridge - discharged

Current Section 4 now:

- defines all eleven maps \(\sigma_{Q,o}\) separately, before prefix, sign,
  inverse, actor, and block aggregation;
- states that each underlying occurrence substitution is one of the five
  pinned maps through which \(Q_0\) factors;
- uses \(r_x,r_y\in\ker\sigma_{Q,o}\) to prove directly, for each occurrence,
  \[
    \partial_{Q,o}(r_i^9)
      =\sum_{j=0}^{8}\bar r_i^{\,j}\partial_{Q,o}(r_i)
      =9\partial_{Q,o}(r_i)=0;
  \]
- defines the tuple \(E_Q=(j_{Q,o})_{o=1}^{11}\); and
- states \(B_Q^{\rm raw}=A_Q\circ E_Q\) as an explicit same-owner ABI premise,
  while expressly denying that this proves an unaudited implementation
  realizes the ABI.

Therefore \(E_Q(\mathcal N(c))=E_Q(c)\) is componentwise, and applying the
single fixed typed \(A_Q\) proves the repaired (4.3). No occurrence action is
identified with another, and no \((p-1)\delta(a)\) /
\((a-1)\delta(p)\) exchange has reappeared.

The same section also makes the five-row statement type-exact:
\(S_2=K_2=\ker\tau_2\) concerns the raw source-legality component only.
H1/H2/pentagon aggregation, typed boundaries, and positive literal ancestry
remain separate. The construction of \(S_Q=K_Q\) is still explicit on a
word-bearing preimage via \(\mathcal N(c)\).

### R2. Reduction compatibility and \(\nu\)-typing - discharged

Current Section 5 no longer applies \(\mathcal N\) to an ancestry-free
element of \(D_Q\). It defines one common literal instruction \(T\), forms
\(\mathcal N^{\rm lit}(T)\) before stage evaluation, assumes precisely v395's
word-bearing naturality (including the two suffix words), and concludes only

\[
 r_Q^D{\rm ev}_{Q'}(\mathcal N^{\rm lit}(T))
   ={\rm ev}_Q(\mathcal N^{\rm lit}(T)).
\]

It explicitly forbids rewriting this as stage-level normalization unless the
stage type carries authenticated literal or \(\nu\)-ancestry. This resolves
the counterexample \(c\) versus \(c c_x\), which have identical coarse jets
but different \(\nu\).

The conjugation sentence is also corrected:
\(\nu(scs^{-1})=\nu(c)\), not zero in general. Domains are stated, arbitrary
actor leaves are not assigned \(\nu\), and arbitrary multiplication trees
are not declared correction words.

### R3. Boundary and claim firewall - unchanged and sound

The repaired proof remains restricted to quotients of \(Q_0\). It explicitly
keeps the v395 relative-kernel equality and class-specific next-defect
membership open, and it does not manufacture an A0 member or change the v220
numerator. Nothing reaches below \(\Omega_0\), or establishes a cofinal lift,
COMMON, fake, or Ihara claim.

### Superseding receipt

The v461 row in the initial receipt records the pre-repair object and is
historical. The final verdict above audits this current object:

| current re-audit target | bytes | lines | full SHA-256 |
|---|---:|---:|---|
| sol/proof_r07_fox_jet_transparent_normalizer_v461.md | 8,611 | 236 | 1c1d6bafd8bca00fb18fd87b8c14a309740fee3f5c257441c931bdc21d8eff68 |

The designated reply immediately before this appended re-audit was 12,656
bytes, 265 lines, SHA-256
12fc4dc2ad6cb5cbf595fbe8ed63f803fafd2706d6dd7f189b05e6a5faf1ab73.
The final physical receipt of this self-containing reply cannot be embedded
without changing its own hash; it is measured after close and reported in
the parent handoff. No proof, code, workflow, GHA, or Task565 object was
modified in this re-audit. verified=false.
