# Sol(max) Task785 reply: exact-origin to legal-literal compiler

## Verdict

`RAW_ORDERED_SOURCE_SLP_ALREADY_PRESENT; LEGAL_OWNER_FACTORIZATION_IS_THE_FIRST_MISSING_GATE`.

Equation (3.3) of v507 must be split into two maps:

\[
 \text{authenticated Task601 ancestry}
   \xrightarrow{\operatorname{Comp}_F}
 \text{one ordered SLP in }F(x,y),                       \tag{A}
\]

and

\[
 \text{that reached SLP}
   \xrightarrow{m_n}
 D_n^{\mathrm{legal}},                                  \tag{B}
\]

where the second map carries the side, boundary, exponent/formation,
localization and relative-reduction data of the actual R07 owner.  Map (A)
is not open: it is Theorem 4.1 of
`sol/proof_r07_canonical_selected_dependency_slp_v468.md`, and its actual
Task595 payload was accepted in
`sol/sol_reply_639_audit_r07_task625_success_artifact.md`.  Map (B) is not in
the accepted payload.  Calling both maps together an open ``origin-to-literal
compiler'' obscures the exact frontier.

The new `sol/proof_r07_targeted_grade2_literal_compiler_v508.md` is a useful
construction of (A) for the future grade-two ancestry, but it currently has
one reversed actor convention and identifies an ambient normal closure with
a legal owner.  It therefore does **not** yet close v507 (3.3), even
conditionally, without the repairs in Section 5 below.

No implementation or large computation was performed.  `verified=false`.

## 1. Exact type of the accepted Task601 registry

The accepted parent is Task625 run `33734643746/1`, artifact `9885925239`,
audited as `PASS_SELECTED_SLP_PARENT` by Task639.  In particular,
`source-ancestry.json` has SHA-256
`315f9d9be5c7301b7b54ca5f545a17ca1d491f2d1d24e40f426ce831388f2908`
and `source-refs.json` has SHA-256
`18767d10ab9e697c5f9cb54fbdcabfbc1824c0f4e0afde15e0e550e4a3b781ea`.
Their mathematical types are different from the derived leaf vector.

| authenticated object | fields/schema | mathematical type |
|---|---|---|
| `source-refs.json` | For an old row: `logical`, `kind="old"`, `character`, `pivot`, `old_dag_node`, `defect_origin_range`, `seed_index`, `seed_reduction`, `ancestry_key="old:a:p"`.  For a new row: `logical`, `kind="block"`, `block`, `pivot`, `block_dag_node`, `ancestry_key="block:a:p"`. | A typed pointer from one selected logical offer to an accepted Task554 echelon node.  It is neither a coefficient vector nor, by itself, a word. |
| `source-ancestry.json` | schema `d972.r07.a0.selected-ancestry.v3`; fields `selected_refs`, `roots`, `structure`, `derived`. | The complete reached, typed dependency object for the selected Task595 roots. |
| `structure` | schema `d972.r07.a0.selected-slp-structure.v2`; `syntax_contract=["origin","ordered_signed_reductions","scale_power"]`; fields `member_roots`, `grade_selected`, `lower_selected`, `source_nodes`, `defect_nodes`, `expressions`, `literal_dictionary`. | A finite noncommutative DAG.  A `source_nodes` entry contains its exact `origin`, ordered `reductions`, `scale`, ordered `children`, and key.  A `defect_nodes` entry contains the exact seed/transition `origin`, `expression_key`, and children.  An `expressions` entry is an ordered `seed_reduction` or `actor_transition_expression`. |
| `literal_dictionary` | schema `d972.r07.a0.literal-dictionary.v1`; `relators`, `pure_q1_words`, and `literal_actor_words` (`x`, `x_inverse`, `y`, `y_inverse`). | Exact free-group leaf and actor words.  Together with the preceding DAG this supplies literal syntax, rather than only evaluated columns. |
| `grade-nodes.bin`, `grade-edges.bin`, `lower-nodes.bin`, `lower-edges.bin` and origin/companion blobs | A node records a logical origin, scale and ordered edge intervals; an edge records an earlier pivot and a nonzero coefficient in \(\mathbf F_3\). | The physical lower-first/grade echelon transcript whose selected closure is attached to the source graph.  These rows authenticate the MEMBER recurrence but are not themselves source words. |
| `roots.json` | `C_T={type:"OrderedProduct", children:[3317 GradeNodeRef records]}`, `C_<1={type:"RegisteredPriorProduct", terms:[2622 terms]}`, `C_1={type:"Compose",left:"C_<1",right:"C_T"}`. | The exact ordered top syntax; prior is followed by the selected update. |
| `literal-leaves.bin` | schema `d972.r07.a0.literal-leaves.v1`; header flags `(quotient_specific_evaluation,common_source_witness,states_exported)=(1,0,0)`; sorted records `(seed,path,coefficient)` with coefficient in `{1,2}` and an exact freely reduced actor path. | A derived finite vector \(\mu=\sum_{s,P}\mu_{s,P}[s,P]\) in a quotient-specific linear evaluation space.  It has forgotten noncommutative factor order and is explicitly **not** a common-source witness. |
| Task554/Task595/Task625 manifests and hashes | `prepare_sha256`, four `block_sha256`, `decision_sha256`, basis and zero-remainder receipts, file sizes and hashes. | Authentication/provenance for the preceding objects; hashes do not change their mathematical type. |

Thus the answer is not "only a linear origin."  The authenticated
`source-ancestry.json` plus `roots.json` and `literal_dictionary` determine
one ordered signed R07 free-source SLP.  The derived `literal-leaves.bin`, or
any signature-bucket image of it, determines only a linear current-quotient
evaluation and cannot replace that SLP.

Concretely, v468's recursive interpretation uses

\[
 \operatorname{Pow}(T,0)=1,\qquad
 \operatorname{Pow}(T,1)=T,\qquad
 \operatorname{Pow}(T,2)=T^{-1},                       \tag{1.1}
\]

and, for a recorded accepted node,

\[
 W_j=\operatorname{Pow}\!\left(
       \operatorname{Prod}\!\left(
          Z_{o(j)},
          (\operatorname{Pow}(W_p,-q))_{(p,q)\in E_j}^{\longrightarrow}
       \right),\sigma_j\right).                        \tag{1.2}
\]

The origin is first, all reductions retain their recorded order, and the
normalizing scale is last.  No collection or cancellation of two SLP edges
is licensed by cancellation of their current grade coefficients.

## 2. Smallest correct compiler theorem

Let `Syn(A)` be the finite typed syntax generated by the reached accepted
Task601 payload, with constructors `Rel`, `Act`, `Prod`, `Pow` and `Compose`.
Let \(D_n^{\mathrm{legal}}\) be the actual registered R07 source owner at one
finite level, including all predicates imposed before the pentagon solve,
and let

\[
 r_n^D:D_{n+1}^{\mathrm{legal}}\to D_n^{\mathrm{legal}}
\]

be its source reduction.  Retain the eleven occurrences as eleven different
typed maps

\[
 B_{n,o}:D_n^{\mathrm{legal}}\longrightarrow L_{n,o},
 \qquad o\in\mathcal O_3\sqcup\mathcal O_4,
 \qquad |\mathcal O_3|=6,\quad |\mathcal O_4|=5.       \tag{2.1}
\]

Repeated substitutions remain different slots.  Each \(B_{n,o}\) includes
that slot's substitution, actor path, fixed prefix, inverse convention and
sign before the printed physical aggregation.

### Reached-DAG legal materialization theorem

Suppose the following finite data pass an independent replay.

1. The exact Task595 decision, Task554 parents, Task601 selected closure,
   literal dictionary and three roots are authenticated byte-for-byte.
2. Every reached literal leaf has an admitted record in the **same named
   owner** \(D_n^{\mathrm{legal}}\), and the registered typed versions of
   `Act`, ordered `Prod`, `Pow` and `Compose` map the indicated legal sorts to
   legal sorts.  Admission checks, rather than assumes, the endpoint/marking,
   side, PB3/PB4 boundary, normalized-exponent/formation, hexagon and
   localization predicates applicable to that sort.
3. These leaf admissions and constructors commute with source reduction.
   In particular the update root has a materialization
   \(m_n(C_T)\in\ker r_{n-1}^D\), while
   \(m_n(C_1)=\operatorname{Compose}(m_n(C_{<1}),m_n(C_T))\) reduces to the
   registered prior root.
4. For every reached constructor and every one of the eleven typed slots,
   direct literal evaluation agrees with the corresponding authenticated
   origin/edge row.  The same syntax is specialized eleven times; there is
   no action on an already aggregated physical row.
5. The root replay gives the complete lower/auxiliary gate vector and the
   complete target vector, not merely a digest or selected coordinates.

Then structural recursion defines a single map on the reached graph

\[
 m_n:\operatorname{Syn}(A)\longrightarrow D_n^{\mathrm{legal}}             \tag{2.2}
\]

whose forgotten word is exactly v468's ordered free word.  It preserves a
coefficient `2` as literal inverse, satisfies

\[
 r_{n-1}^D m_n(T)=m_{n-1}(r^{\mathrm{Syn}}_{n-1}T),qquad
 B_{n,o}m_n(T)=\operatorname{Ev}_{n,o}(\operatorname{Comp}_F T)             \tag{2.3}
\]

for all eleven slots, and sends the actual root to one legal common-owner
instruction having exactly the Task595 physical value.  This is the
smallest theorem that closes v507 (3.3): it is restricted to the finite
reached graph and asserts neither saturation of every possible instruction
nor a cofinal right inverse.

An independently replayable receipt for (2.2) must contain, for each reached
node, its source key, node type, parent IDs and parent digests, child order,
origin, signed coefficients, outer scale, compiled-word/DAG digest, common
`owner_id`, complete legal-gate vector, source-reduction image/key, and all
eleven typed evaluation traces.  At the roots it must bind the exact
`C_<1`, `C_T`, `C_1` order and compare the complete lower/auxiliary and target
coordinates.  A consumer must rebuild those values from the pinned raw
parents without importing the producer's compiler helper.

### What is formal and what is new

The following already follows formally from authenticated Task601 ancestry
and v465/v468:

- finite acyclicity and one free-group SLP;
- exact order, signs, actor nesting and coefficient-two-as-inverse;
- the current associated-grade MEMBER equality, under the accepted physical
  replay; and
- natural evaluation of that same syntax under quotient homomorphisms.

The following does **not** follow from ancestry or from a zero physical lower
row and is the new constructor/materializer statement:

- factorization through \(D_n^{\mathrm{legal}}\), rather than merely through
  \(F(x,y)\) or the normal closure of the 44 relators;
- all side/boundary/localization admissions in one owner;
- direct source-relative reduction, especially
  \(r_Dm_n(C_T)=1\); and
- the eleven-slot, same-word receipt in that legal owner.

## 3. Constructive attempt for the actual \(\chi_{07}\)/Task595 class

For the current accepted class, the free-source construction succeeds all
the way to the root.  Recursively use (1.2), with the following actual
origins from the Task601 schema:

\[
\begin{aligned}
 Z_{\mathrm{old,seed}}&=\operatorname{Proj}_a(r_s),\\
 Z_{\mathrm{old,actor}}&=\operatorname{Act}_t(W_p),\\
 D_{\mathrm{seed}}&=\operatorname{Proj}_{a_0}(r_s)
       \prod^{\longrightarrow}W_p^{[-q]},\\
 D_{\mathrm{transition}}&=\operatorname{Act}_t(W_i)
       \prod^{\longrightarrow}W_p^{[-q]},\\
 Z_{\mathrm{block,defect}}&=\operatorname{Proj}_a(D_o),\\
 Z_{\mathrm{block,actor}}&=\operatorname{Act}_t(W_p).
                                                               \tag{3.1}
\end{aligned}
\]

The physical-lower and physical-grade nodes then append their separately
recorded lower and grade reductions in v468's order.  Finally the 3,317
Task595 coefficients form \(C_T\), and the accepted 2,622-term prior root
forms

\[
 C_1=\operatorname{Compose}(C_{<1},C_T).               \tag{3.2}
\]

This is an explicit construction, not an existence argument.  In particular
the actual selected \(\chi_{07}\) branch already has a uniquely specified
ambient literal SLP.

The proof stops at the first absent typed map

\[
 \boxed{m_n:\operatorname{Syn}(A_{601}^{\mathrm{reached}})
                  \longrightarrow D_n^{\mathrm{legal}}}         \tag{3.3}
\]

with, at the update root,

\[
 r_Dm_n(C_T)=1,qquad
 B_{n,o}m_n(C_T)=\text{the registered slot-}o\text{ update}
 \quad(o=1,\ldots,11),                                  \tag{3.4}
\]

and all gate values zero.  No accepted Task601 field is an `owner_id`, a
source-reduction image, or a complete legal-gate vector.  Its physical
lower-zero replay cannot be substituted for the first equality in (3.4), as
v465 Proposition 2.2 already warns.  The header
`common_source_witness=0` on `literal-leaves.bin` is consistent with this
boundary.

This missing item is **finite local algebra plus finite certificate replay on
the reached graph**.  It is not a new cofinal argument and does not require a
broad enumeration of an arbitrary A4 universe.  Finite quotient evaluation
may be used inside the replay, but its universe is exactly the authenticated
reached DAG.

V398 can shorten a later connection check but does not remove (3.3).  For an
actual legal commutator instruction \(c(x)\) in the same owner, v398 gives

\[
 Bc(x)=V(x)+K(x),\qquad d_K(x)=c(x)-d_V(x),             \tag{3.5}
\]

only after one has produced

\[
 d_V(x)\in D_n^{\mathrm{rel}},\qquad Bd_V(x)=V(x)       \tag{3.6}
\]

through that same occurrence operator.  Neither Task601's linear leaf map
nor v508's ambient normal-closure statement supplies (3.6).  Thus the exact
remaining v398 datum is the same-owner value preimage \(d_V(x)\), not a
nameless "A4 issue."

## 4. Canonical P1 join, without buckets

A successful canonical P1 prior-only receipt can feed the literal compiler
without a signature-bucket representative.  On the overlap with Task601 the
join is derivable exactly from the shared Task554 generation and the global
offer ID:

\[
 J=(\texttt{prepare\_sha256},
     \texttt{block\_sha256}[0..3],g),                  \tag{4.1}
\]

where the P1 `instructions.jsonl` record with `node=g` equals Task601
`source_refs[*].logical=g`.  With

\[
 O=(0,505,1008,1511),\qquad N=(2014,3523,5035,6547),   \tag{4.2}
\]

the corresponding Task601 key is

\[
 \begin{cases}
  \texttt{old:a:(g-O[a])},&O[a]\le g<O[a]+r_a^{\rm old},\\
  \texttt{block:a:(g-N[a])},&N[a]\le g<N[a]+r_a^{\rm new}.
 \end{cases}                                           \tag{4.3}
\]

The checker must also compare `origin`, the ordered `reductions`, `scale`,
and the appropriate parent row/body digests; equality of the integer alone
is not enough.  The shared parents, also pinned by the P1 v7 producer, are

```text
prepare  1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865
block 0  9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74
block 1  d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6
block 2  a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac
block 3  642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01
```

There is no explicit `source_key` or Task601 ancestry SHA field in the
current P1 instruction schema, and Task601 exports only the closure reached
by its selected roots, not all 8,059 P1 rows.  Consequently (4.1)--(4.3) are
an exact **derived partial join**, conditional on acceptance of P1 and a
cross-parent replay; they are not yet an authenticated total join receipt.
P1 nodes outside the Task601 closure must be reconstructed directly from the
same Task554 prepare/block parents.  No bucket table is involved in either
route.

## 5. Hostile audit of v508

V508 contains the right basic constructors, but four repairs are load-bearing.

1. **Actor order is reversed as printed.**  V474 fixes

   \[
    T[a,w]=T[a,t_1]\cdots T[a,t_m],\qquad
    q[a,w+t]=T[a,t]^\vee q[a,w].                       \tag{5.1}
   \]

   If `Act_t` realizes \(T[a,t]\), the primal literal must therefore be

   \[
    G_{a,o,w}=\operatorname{Act}_{t_1}\bigl(
       \operatorname{Act}_{t_2}(\cdots
       \operatorname{Act}_{t_m}(\operatorname{Proj}_a(D_o))\cdots)
       \bigr).                                         \tag{5.2}
   \]

   Right extension appends the new `Act_t` at the **innermost** end of
   (5.2).  V508 (3.4), `Act_{t_m}...Act_{t_1}`, gives the reverse product
   under the standard operator convention.  This must be fixed and tested
   with a noncommuting two-letter path; the sentence "must be checked" is
   not a hypothesis that repairs the formula.
2. **Projector order must be named exactly.**  Replace "`PURE_Q1_WORDS`
   order" by

   ```text
   CHARACTER_LABELS = ((0,0),(0,1),(1,0),(1,1))
   ```

   and set \(P_e=\texttt{PURE_Q1_WORDS}[e]\) and
   \(c_a(e)=\texttt{source_character_sign}(a,e)\).  The v7/P2 code iterates
   `CHARACTER_LABELS`; dictionary iteration is not the mathematical ABI.
   With this repair, v508's projected-seed and defect words are correct:
   the inner projector uses the defect's `lower_character`, and a block
   defect applies the block character projector once more.  Seed and
   transition reduction expressions must retain their own recorded order.
3. **Six source tags are not eleven occurrence receipts.**  P1 v7's
   36,288-coordinate character slice contains six occurrence tags.  The
   other five typed pentagon slots are Task640 witness-side evidence, as
   Task647 explicitly records.  Proposition 2.1 may claim the six-source-row
   replay; a separate eleven-slot evaluation of the compiled word must be a
   compiler-receipt obligation.  It cannot be attributed to the P1 producer.
4. **The normal closure is ambient, not legal.**  The group
   \(\mathcal N=\langle\!\langle r_1,\ldots,r_{44}\rangle\!\rangle_F\)
   proves that all constructed words share one ambient normal closure and
   are endpoint-one after the relevant endpoint gates.  It does not prove
   membership in \(D_n^{\mathrm{legal}}\), source-relative reduction, side,
   boundary or localization.  Thus "finite common literal owner" in v508
   (1.5) must be weakened to "common ambient literal source."  The legal
   conclusion requires the map (3.3) and receipt of Section 2.

There is a fifth receipt-level warning: P1's `literal_input_sha256` hashes a
canonical metadata object used to reconstruct an input; it is not a digest
of an emitted literal word and is not a Task601 join key.  A legal compiler
receipt must bind the raw parent, the canonical source key, the constructed
SLP node and its owner/gate/reduction data.

After corrections (5.2), the exact projector order, and the added legal
materialization hypotheses, v508 gives a valid finite conditional theorem
for a future targeted \(\Delta C_2\).  In its current form it proves only the
weaker ambient-SLP implication.  Its future P1, fresh-\(\rho_2\), and targeted
MEMBER parents are also not yet accepted, so it produces no current grade-two
witness.

## 6. Constructive frontier and downstream effect

The finite frontier is now exact:

```text
accepted Task595 MEMBER coefficients
 + accepted Task601 ordered source DAG
 -> actual chi_07 ambient literal C_1                         DONE
 -> m_n(C_T) in ker(r_D) with all legal gates and 11 replays  FIRST MISSING GATE
 -> fresh rho_2 and targeted grade-two MEMBER ancestry        PENDING PARENTS/DECISION
 -> v504 PHYSICAL-JET-SATURATION, including d_V preimages      SEPARATE LATER GATE
 -> one-success-to-all-levels Newton conclusion                CONDITIONAL ON ALL ABOVE
```

The first missing gate is finite.  The infinite/cofinal step need not be
reproved here: v504 Theorem 6.1 already supplies it *if* the initial
path-bearing member, physical-jet saturation, one path owner and its other
hypotheses are actually discharged.  The compiler closes only the initial
literal/materialization antecedent; it does not prove physical-jet
saturation.  Hence it is useful for the fake/Ihara route but is not itself a
fake or Ihara certificate.

## 7. Required verdict table

| item | verdict | exact meaning |
|---|---|---|
| `EXISTING_PARENT_ALREADY_LITERAL` | **CONDITIONAL** | **YES** as one ordered free-source SLP (`source-ancestry.json` + roots + dictionary); **NO** as an already certified element of \(D_n^{\mathrm{legal}}\). |
| `COMPILER_THEOREM_PAPER_PROVABLE` | **YES** | Structural induction proves the reached-DAG theorem once legal leaf/constructor/reduction interfaces are stated; v508 needs the repairs in Section 5. |
| `ACTUAL_CHI07_COMPILABLE_NOW` | **CONDITIONAL** | The actual Task595 class compiles now to ambient \(C_1\); its legal-owner materialization (3.3)--(3.4) is absent. |
| `P1_JOIN_KEY_PRESENT` | **CONDITIONAL** | The composite shared-parent/global-ID key (4.1)--(4.3) is derivable for the Task601 overlap, but no accepted explicit total join receipt/source-key field exists yet. |
| `NEW_A4_ENUMERATION_NEEDED` | **NO** | Not for v507 (3.3): a reached-DAG legal replay suffices.  Full physical-jet saturation remains a separate later finite generator/preimage gate. |
| `SAME_OWNER_PREIMAGE_REMAINING` | **YES** | At minimum the v398 value preimage \(d_V(x)\) in (3.6), in addition to legal materialization of the current update. |
| `ONE_SUCCESS_TO_ALL_LEVELS_IMPACT` | **CONDITIONAL** | It activates v504 only after physical-jet saturation and all other Theorem 6.1 premises pass. |
| `FAKE_IHARA_IMPACT` | **CONDITIONAL** | It removes one finite source-witness antecedent but supplies no current fake/Ihara terminal. |
| `verified` | **NO** | No Lean certificate exists. |

## 8. Exactly one next action

Produce one versioned **Task601 reached-DAG legal-owner replay** consuming the
accepted Task639 bytes and their raw Task554 parents.  Its sole terminal
should materialize `C_T` in one named \(D_n^{\mathrm{legal}}\), prove
`r_D(C_T)=1`, replay the complete legal-gate vector and all eleven typed
occurrences, and bind the resulting `C_1` to the accepted Task595 target.  It
must not enumerate a new broad A4 roster, use bucket representatives, or
promote an ambient normal-closure word.  This single receipt decides the
first missing gate (3.3); only after it passes should the later v398/value-
preimage or physical-jet saturation gate be charged.

`R07_TASK785_EXACT_CONSTRUCTIVE_FRONTIER_LEGAL_OWNER_MATERIALIZER_FIRST`
