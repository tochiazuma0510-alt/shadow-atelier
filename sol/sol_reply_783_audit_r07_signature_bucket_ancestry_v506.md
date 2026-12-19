# Sol Task783 — hostile audit of signature-bucket ancestry split v506

## Ruling

**PASS the two target factorizations as narrow paper statements, with finite
scope repairs; do not accept v506 as a source materialization or as an actual
terminal.**  For the direct all-seven row, v500 gives exactly the constancy on
the fibres of

\[
 (s,P)\longmapsto (s,\Sigma_{11}(P))
\]

needed for the unique factorization $D=\overline Dq$.  For the
precision-two consumer, the latest v506 correctly cites the separate v471
Theorem 2.1 instead of deriving that statement from v500.  Neither theorem
identifies two source words in the same bucket.

The bucket-specific objection in Task778 is therefore removable by a genuine
two-track interface: retain the authenticated exact vector and its ancestry as
the source track, and use its full-signature quotient only as the computation
track.  The quotient by itself remains lossy.  Moreover, the supplied v8/v6
pair implements only the authenticated-parent-to-bucket/target part of that
interface.  It does not emit or check a source-to-literal legal instruction
compiler, does not establish an actual P1 lift, and does not alter Task778's
same-owner materializability obstruction.

## 1. Factorization, deletion, and representative

Let $\mathcal B=\pi(I)$.  Since $q(e_i)=e_{\pi(i)}$, $q:E\to
k[\mathcal B]$ is surjective.  V500 Theorem 1.1 says that the direct column is
constant on every fibre of $\pi$, with the seed $s$ held fixed and all six
typed E3 plus all five typed E4 occurrences present.  Hence

\[
 \overline D(e_b)=D(e_i)\quad(i\in\pi^{-1}(b))
\]

is well-defined, existence follows on basis vectors, and surjectivity of $q$
gives uniqueness.  This proves only the complete serialized H1/H2/five-factor
pentagon row, including the exponent coordinates, asserted by v500.

The latest v506's precision-two sentence is also properly delimited.  V471
Theorem 2.1 independently regroups the finite Fox sum after every reached-seed
endpoint-one gate.  Thus there are really two factored maps,
$\overline D_{\rm dir}$ and $\overline D_{\leq2}$.  Section 3's singular
notation `Dbar` must be read as shorthand for this pair; it must not suggest
that v500 proves the precision-two statement.  With that reading, v506 makes
no target claim stronger than v500 plus v471.

The code implements the required order of collection:

1. producer `terms` and checker `canonical_terms` freely reduce, collect
   equal exact `(seed,path)` keys modulo three, delete exact-key zeroes, and
   return the remaining keys in sorted `(seed,path)` order;
2. producer `canonical_signature_buckets` and checker
   `signature_bucket_gate` then add coefficients modulo three at key
   `(seed,full_typed_eleven_signature)`;
3. only the final dictionary comprehension deletes a zero bucket; the direct
   callback is therefore never invoked on a zero coefficient;
4. on every visit the stored path is overwritten.  Since the exact rows are
   canonically sorted, the retained representative is exactly the last, hence
   lexicographically greatest, exact path in that bucket.  The v6 checker
   reconstructs the same representative and compares the complete bucket
   receipt byte-for-byte.

There is one finite domain defect in Section 2.  Equation (1.1) defines
$\mathcal B=\pi(I)$, including a fibre whose coefficient in $q\mu$ may
cancel to zero, while line 95 chooses $r(b)$ only for a “nonzero bucket” and
the implementation emits representatives only after zero-bucket deletion.
As written, that does not define $j$ on all of $Q=k[\mathcal B]$, so the
global identity $qj=1_Q$ is not literally supported by the emitted table.
Either choose the last representative for every $b\in\mathcal B$ before
deletion, or define $j_\mu$ only on
$Q_\mu=k[\operatorname{supp}(q\mu)]$ and restrict (2.2) accordingly.  The
identity $D\mu=Dj_\mu q\mu$ needed by the nonzero-bucket consumer survives
unchanged.

## 2. What the quotient forgets

V506 is correct to reject

\[
 M(\mu)=M(jq\mu)
 \quad\hbox{and}\quad
 q_nM(\mu)=q_nM(jq\mu).
\]

Whenever a bucket has more than one exact path, $q$ has source directions in
its kernel.  V500 and v471 identify only the corresponding evaluated target
columns; they say nothing about universal Fox differentials, word order,
global syntax, refinement ancestry, or a common legal owner.  The last-path
representative is consequently a target-computation representative only.

Retaining $\mu$ really does prevent *additional loss caused by bucket
compression*: the pair $(\mu,q\mu)$ still projects back to $\mu$.  This does
not mean that a coefficient/path vector alone reconstructs all pre-collection
graph occurrences or supplies a legal word.  Source-losslessness requires the
authenticated parent graph/ancestry together with the exact vector, as v506
Section 3 states.  The missing nonlinear compilation problem is not solved by
this elementary injectivity observation.

## 3. Actual v8/v6 boundary

The supplied files are producer v8 and checker v6 (used by workflow v14);
v506's phrase “v14 producer” should be changed to “the v14 workflow's v8
producer.”  Static inspection, without promoting any run, gives the following
boundary.

### Already implemented in the code

- Both sides authenticate the exact Task601 manifest and every listed parent
  file by fixed filename, size and SHA-256, including `literal-leaves.bin`,
  `source-ancestry.json`, `source-refs.json`, the graph files and the roots.
  The leaf header is bound to the fixed source-ancestry digest.
- The output parent object is an exact value, not a loose run label: v6 checks
  the Task601 run/attempt/head/job/artifact id, artifact digest, manifest hash,
  pinned producer/checker hashes, replayed-verdict hash, source/candidate run,
  decision hash, basis hash and zero-remainder hash.
- Given that parent, both sides form the same uncompressed exact vector from
  `C_<1` terms plus parsed literal leaves before grouping.  V6 independently
  reconstructs all full typed path signatures, equation (3.1), the last-path
  representatives and the nonzero bucket table.  It compares
  `path-signatures.json` and `signature-buckets.json`, runs the all-seven direct
  gate once per nonzero bucket, and independently recomputes the precision-two
  target, lower zeroes and rho2 bytes.

Thus the implemented part is the conditional chain

\[
 \text{authenticated external Task601 exact vector}
 \longrightarrow (\mu,q\mu,\Sigma_{11})
 \longrightarrow \text{bucket target receipts}.
\]

This is enough to show, for any payload that later passes, that its computation
track was derived from that exact parent rather than from invented
representative source words.

### Not implemented or not supplied

The Task640 receipt set contains only rho2 packed/dense data, lower and target
dense data, path signatures, signature buckets, and copied authenticated
roots.  It does **not** contain the uncompressed exact coefficient/path vector,
the source-ancestry bytes, or a literal instruction/DAG receipt.  The exact
vector is reconstructed transiently from the separately supplied Task601
artifact.  Consequently the Task640 payload is source-lossless only as a
linked certificate whose exact parent bytes remain available and
authenticated; it is not a self-contained source track.  A durable final
certificate must carry that parent/exact-vector content or an equivalently
available content-addressed receipt, not merely rely on a digest naming bytes
that may be absent.

There is also no new semantic ancestry replay in this pair.  Producer
`recompute_leaves` and checker `independent_leaf_replay` are defined but never
called; `source-ancestry.json` is authenticated by hash but is not loaded into
either reconstruction.  The pair therefore inherits the ancestry-to-leaf
claim from the pinned upstream parent.  It independently checks
exact-vector-to-bucket binding, not the upstream ancestry semantics anew.

Most importantly, no receipt maps an exact origin/vector to an ordered legal
R07 correction word (or finite signed legal-word DAG), with coefficient-two,
all eleven occurrence paths, side/boundary/localization gates, common owner,
and reduction compatibility independently checked.  That finite
source-to-literal compiler/receipt is the open right-hand arrow of v506 (3.2).

No successful v14 payload or checker verdict was supplied for this audit.
The source manifest explicitly keeps `grade2_MEMBER`, `A0`, `cross_checked`
and `verified` false, and the v6 verdict itself keeps `cross_checked=false` and
`verified=false`.  “RUNNING” is therefore only future execution status, not a
mathematical or certificate terminal.

## 4. Conditional P1 DAG statement

Strictly decreasing pivot indices make recursive substitution terminate.  If
the normalized pivot basis, every reduction coefficient, every
`origin_reductions` edge, and every terminal actor-origin identity are fixed
and authenticated, that fixed rewrite DAG determines one reproducible linear
map

\[
 a:k[V]\longrightarrow E_{\rm origin}.
\]

That is the full safe content of Section 4.  “Unique” can mean only the output
of this selected authenticated normal-form expansion.  Pivot normalization
does not prove that the registered origins are linearly independent, that the
source map is injective, or that no other original-origin vector represents
the same canonical row.  No accepted canonical-lift/checker receipt was
supplied here, and the v8/v6 pair does not implement this P1 expansion.  Hence
there is no actual P1 lift and no intrinsically unique original vector to
promote.  Binding the selected origins to Section 3 and compiling them to the
literal grammar remain separate gates.

## 5. Task778 and A4

V506 closes the *bucket-information-loss* objection of Task778 at the paper
interface level, conditionally on retaining the authenticated uncompressed
source track and forbidding $j(q\mu)$ from replacing it.  It does not close
the initial full path-bearing MEMBER gate until the linked parent is accepted,
the P1 expansion is accepted where needed, and the origin-to-literal compiler
is attached.

Nothing in $D=\overline Dq$ constructs a same-owner preimage for the formal
remainder constructors rejected in Task778.  The commutator, product, inverse,
fixed-conjugation and moving-prefix materializability obligations are
unchanged.  V506 therefore cannot establish physical-jet saturation and
cannot replace A4.  At most, after an independent literal materialization
theorem, a finite generator audit could replace repeated closure enumeration;
the same-owner word-bearing value gate would still need its actual source
witness.

```text
VERDICT=PASS_CORE_FACTORIZATIONS_WITH_FINITE_SCOPE_REPAIRS_NOT_A_TERMINAL
DIRECT_TARGET_FACTORIZATION=PASS_V500
PRECISION_TWO_TARGET_FACTORIZATION=PASS_SEPARATELY_V471
GLOBAL_SECTION_QJ_ID=REQUIRES_ZERO_BUCKET_DOMAIN_REPAIR
CANONICAL_REPRESENTATIVE=LAST_PATH_IN_CANONICAL_EXACT_KEY_ORDER
LITERAL_SOURCE_WORDS_IDENTIFIED_ACROSS_BUCKET=no
TWO_TRACK_EXACT_VECTOR_TO_BUCKET_BINDING=IMPLEMENTED_CONDITIONALLY_ON_AUTHENTICATED_PARENT
TASK640_SOURCE_TRACK_SELF_CONTAINED=no
ANCESTRY_TO_LEAF_SEMANTIC_REPLAY_IN_V8_V6=no
SOURCE_TO_LITERAL_LEGAL_COMPILER_RECEIPT=OPEN
A0_BUCKET_INFORMATION_LOSS_OBJECTION=CLOSED_CONDITIONALLY_BY_RETAINED_SOURCE_TRACK
BUCKET_COMPRESSION_ERASES_SOURCE_ANCESTRY=conditional
P1_DAG_EXPANSION=CONDITIONAL_SELECTED_NORMAL_FORM_ONLY
ACTUAL_P1_LIFT=NOT_ACCEPTED
INTRINSICALLY_UNIQUE_ORIGINAL_VECTOR=NOT_PROVED
SAME_OWNER_MATERIALIZABILITY_BLOCKER=UNCHANGED_OPEN
FULL_PATH_BEARING_MEMBER=NOT_YET_ACCEPTED
SAFE_TO_REPLACE_A4=no
COMPATIBLE_R07_LIFT=NOT_CLAIMED
FAKE_IHARA=NOT_CLAIMED
verified=false
```
