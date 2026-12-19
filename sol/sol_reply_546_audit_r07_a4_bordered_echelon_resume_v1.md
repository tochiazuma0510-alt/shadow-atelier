# Sol reply 546 — independent bounded audit of the A4 bordered-echelon resume

Verdict: `A4_BORDERED_RESUME_STOP`.

The bordered linear algebra in v434 is sound, including the coefficient
signs, deterministic K-border rebase, and dual pullback.  The exact Task533
production route is not continuation-ready: it has deterministic checkpoint
filename failures before useful continuation, does not transfer the
authenticated base terminal state into the live oracle, rejects legal scale
patterns, retains four full sparse-row dictionaries per migrated B event, and
cannot satisfy its positive producer/checker contract.  The exact v48 driver
is therefore not safe to commit as an adopted production driver, push for
production use, or dispatch.

## 1. Frozen scope and identities

I read every numbered section of Task546 and all of each required input.  The
commission's optional path
`sol/proof_r07_a4_bordered_echelon_resume_v434.md` is absent.  Task533 instead
directly pins, and I read, the existing
`sol/proof_r07_boundary_quotient_bordered_echelon_v434.md`.

The exact local byte/SHA-256 scan is:

| object | bytes | SHA-256 |
|---|---:|---|
| Task533 producer v26 | 83978 | `63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3` |
| Task533 checker v36 | 39762 | `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb` |
| Task533 driver v48 | 17776 | `48d4c8e8da9bf1c15075325d4cae44f82d95064cc1429f5c7a5ef2c4ea49a6f4` |
| Task533 reply (fourth deliverable) | 5117 | `0fda3c5af84486cb26912b048d9152687c64f80aedb691e1a81b843acb8ce037` |
| Task533 commission | 9967 | `822531c62fe5ab9d4e506f4f71047645dd005e07862a50681c138cfa90e07f4f` |
| Task532 audit | 7593 | `82458179e76c9ecf85c9901fb7c5a1ce1abd12fe97aca904ac2f8fbbd400cb04` |
| bordered theorem v434 | 10042 | `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d` |
| frozen producer v25 | 27075 | `8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f` |
| frozen checker v35 | 10246 | `c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7` |
| parent driver v47 | 12536 | `ba74cd1bb09bb87b50c582330bf54f943a5c4c1c77522a518460acf76a5748aa` |
| proof v272 | 11518 | `2db9e14600eb33948f45b176a40c8fbdadf99655f5637552e2c9e273338fe551` |
| proof v273 | 10760 | `9ee9975f5c6303572dbf1b51a90c096d279e6230728b20c854d1b1b1c3d13367` |
| proof v274 | 7295 | `f5fb31d1169e854c07ded5afb8fc0eed1ed662bd5e3531fcae1b1444e5d40222` |
| proof v285 | 11105 | `15af0d6bf1f283fb40950d375bb15a2517019ee3f0202df860d1bf218b52223b` |
| proof v425 | 6538 | `96ebedf23592249a994631fd58c4b62979cfb51e1d1e204a743c43dbb44496ec` |
| proof v430 | 7137 | `acea72aea1a8f62a3de1c84a7bf4cab95fc4da85162bbe226b1a5f158755a904` |

The wrappers reproducibly report these in-memory generated-source identities:

| generated body | bytes | SHA-256 |
|---|---:|---|
| v26 | 365327 | `eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14` |
| v25 | 286439 | `e4fb7ead7e1dcfc5806574481f1e83e008991e516de20e2eb3a67753fec03098` |
| v36 | 348399 | `3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff` |
| v35 | 312553 | `2ffcdede9a20acdd99bab3c4847db4c4a4f013e33fc151ac01b77f088d21df75` |

The five local authority inputs also match v48 exactly:

| authority input | bytes | SHA-256 |
|---|---:|---|
| main receipt | 31017244 | `82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5` |
| acceptance | 2722 | `cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4` |
| producer attestation | 81 | `b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090` |
| checker attestation | 95 | `260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e` |
| checker verdict | 150 | `ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de` |

The frozen, deliberately unopened production archive remains
`artifact_9831693721_gap-run-out.a4-row27-open-query.zip`, 841367330 bytes,
SHA-256
`2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7`,
at the exact release URL pinned by v48.  Its frozen provenance is run
`33579631937`, job `100090966487`, head
`efaa6234d5ea12c9f81dcb1f33f0609387964475`.  The run/job/head provenance is
bound transitively by the exact Task532 reply pin; v48 does not make a live
GitHub API claim.  The executable content gate is the release URL plus exact
archive byte count and SHA-256, checked before either Python process and again
by each process that opens the archive.

I preserve Task532 without qualification: sequence 1877, open query `R:27`,
accepted/examined 112355/112376 and B/K ranks 112355/0 describe only an
index-consistent physical resume candidate.  Run 33579631937 has **zero
durable row-27 progress**.  Nothing in this audit authenticates the unopened
archive or turns an open-query B rise into a completed row or A4 numerator.

## 2. Bounded checks

No production artifact was downloaded, opened, or expanded.  No 6441-row
run, GHA, git operation, or implementation edit was performed.  Temporary
inspection scripts and fixtures were outside the repository.

The following supplied checks exited 0:

| check | result |
|---|---|
| v26 `--source-patch-info` | all owner/generated/base pins above reproduced |
| v36 `--source-patch-info` | all owner/generated/base pins above reproduced |
| v26 `--fixture` | reported bordered membership, ledger replay, K-rank preservation, scale-2 delta, and 32-row live-owner checks true |
| v36 `--self-test` | reported independent-pivot, ledger, dual, scale-2, and one-live-ZIP-member checks true |
| generated v26/v36 load plus Python AST/static call-graph inspection | parsed; reached functions inspected rather than helper names counted |
| GAP `ReadAsFunction` of v48 only | exit 0 and `TASK546_GAP_PARSE_OK` (ordinary unbound-global parse warnings only) |

An independent tiny negative control, using one- and two-row objects, found:

```text
renamed resume derives: task533_row27_ordinary.base.checkpoint.json
archived HEAD names base: d972_r07_word_independent_successor_kernel_v40.producer.base.checkpoint.json
names equal: false
full equal sparse rows retained in one migrated insertion event: 4
distinct Python row-dict identities among those four: 4
post-base scale-2 entry accepted by bordered gate: true
same entry rejected by strict migration gate: true
producer pure-roster field set equals checker-required set: false
missing producer field: column
```

These controls expose reached contract properties.  By contrast, several
green booleans in the supplied fixtures are assertions about hand-built
objects and do not exercise the relevant production acceptance route.

## 3. Mathematical ruling

### Bordered membership and immutable K roster — pass

Let the chronological normalized B rows define the reduction projection
`N_B`.  Chronological pivots need not be lexicographically sorted: each new
row is zero at all earlier pivots, so one forward pass clears every pivot and
`ker(N_B)=B`, `N_B^2=N_B`.  For immutable accepted raw K rows `k_i`, put
`z_i=N_B(k_i)=k_i-Psi(Q_i)`.  Independence of the K classes modulo full D,
together with `B <= D`, implies independence of the `z_i` modulo B.  Hence
the rebuilt Z echelon has rank exactly the K-roster length and

```text
v in B + <k_i>  iff  N_B(v) in <z_i>  iff  N_Z N_B(v)=0.
```

V26 keeps K in insertion order and rebuilds Z from that immutable order after
every B growth; its `len(Z pivots)==len(K order)` assertion is the correct
loss/duplication guard.  A later B row lies in D, so it cannot invalidate an
already accepted K class modulo D.  Thus the proposed mathematical owner
model loses or duplicates no K row.

### Coefficient ledger — pass

Suppose boundary reduction gives `z_i=k_i-Psi(Q_i)`.  If Z insertion stores

```text
p = s (z_i - sum_mu mu * p_mu),
```

and an old Z pivot has external formal
`p_mu=Psi(q_mu)+sum_j c_mu,j k_j`, then the required new formal is

```text
q = -s Q_i - s sum_mu mu q_mu,
c =  s e_i - s sum_mu mu c_mu.
```

That is exactly the sign convention in `_V26ZOwner.rebuild`: replay gives
`Psi(q)+sum_j c_j k_j=p`.  Adding those Z formals to the boundary correction
therefore gives the final identity

```text
r = v - Psi(Q) - sum_i c_i k_i.
```

The MEMBER, discrepancy, word, and action coefficients are consequently
unchanged at paper level.

### Scale distinction — theorem passes, implementation fails

There are two different scales.  In a frozen K=0 legacy entry, boundary
insertion may normalize the raw boundary remainder by either 1 or 2.  The old
combined echelon is then fed that already-normalized B row, so **combined
scale is exactly 1**, its reduction is empty, and its relation is
`{label:1}`.  The boundary scale need not equal the combined scale.  In a new
post-base bordered entry there is no second numerical insertion; the virtual
combined view may legitimately carry the B normalization scale 1 or 2.

This is the v434 distinction.  It refutes v26 lines 568–575 and v36 lines
227–241, which require boundary scale = combined scale and, in strict mode,
scale 1.  It also refutes applying that strict gate to a restored post-base
delta.

### Dual pullback and six-occurrence correlation — pass

Starting with a coordinate functional nonzero on the final remainder, reverse
back-substitution through Z and then through B is the transpose pullback of
the forward map `N_Z N_B`.  V26 performs precisely that order and explicitly
tests annihilation on B, Z, and every raw K row, plus nonzero target pairing.
The full-D support-inversion correlation of v272/v274 remains outside the
bordered representation and still scans the same authenticated translated
seeds and all six occurrences.  The transport changes neither that universe
nor candidate ordering.  This paper conclusion is conditional on an exact
state handoff; the implementation defects below prevent certifying the
production continuation.

## 4. Reached production findings

### F1 — deterministic ordinary-checkpoint failure

V48 extracts the archived ordinary HEAD to
`task533_row27_ordinary.head.checkpoint.json`, retains the archived base under
its original v40 name, and renames the deltas to the new HEAD prefix (v48
lines 59–95).  The reached `restore_delta_chain` does not follow the base
path stored in HEAD.  It derives the base filename from the supplied HEAD
name, so it asks for
`task533_row27_ordinary.base.checkpoint.json`; that file is never emitted.
The producer therefore reaches `delta:base_missing` before useful work.

There is a second independent filename failure.  V48 passes a different
`task533_v26.producer.head.checkpoint.json` as `--checkpoint`.  The ordinary
writer derives another nonexistent base from that name and requires it before
writing a delta.  If row 27 completes it stops at
`delta:immutable_base_missing`.  If the producer reaches RESOURCE while row
27 remains open, no ordinary checkpoint write occurs at all, yet v48 requires
that distinct checkpoint to be nonempty.  Its physical reference then has
`ordinary=null`, and the RESOURCE branch fails `test -s` before its marker.

### F2 — base authentication is not a live-state handoff

`_v26_base_archive` does useful streamed checks: exact ZIP identity, unique
member roster, every shard seal/link, query equality, reconstructed raw
candidate columns, masks/entries, ranks, event counts, dual counts,
semantic-before/after, epoch, and terminal HEAD binding.  It streams one
member body at a time and does not call `extractall`.

However, its final authenticated `query_template`, `current_epoch`, and
`expected_semantic` are left as locals.  Lines 706–715 set only physical-store
metadata.  They do not install or compare the authenticated open query in the
live store, do not set `oracle.epoch=current_epoch`, and do not install the
authenticated semantic counters into the live meter.  With no new delta,
the later direct-restore loop cannot repair this.  Continuation therefore
starts from the ordinary row-26 epoch/counters and recomputes an unbound open
query, rather than continuing the authenticated base terminal state.  A new
shard's epoch and semantic-before values cannot form the claimed base-plus-
delta continuation.

The local-delta loader is also too weak before trusting restored data.
`_v26_validate_delta_body` checks envelope seals, links, mask lengths, and an
entry gate, but not query continuity, raw candidate reconstruction,
membership-mask replay, before/after ranks and record counts, dual/correlation
replay, semantic continuity, epoch continuity, or terminal HEAD equality.
The producer then appends those records/events to live state.  The stronger
v36 replay cannot retroactively authorize data already trusted by producer.

### F3 — legal scales are rejected on both base and delta routes

For base migration, both producer and checker conflate boundary normalization
with the legacy combined insertion scale.  A legitimate boundary-scale-2 /
combined-scale-1 frozen entry is rejected, contrary to v434 section 7.

For post-base deltas, `_v26_validate_delta_body` first accepts the bordered
scale-2 form, but `_v26_store_direct_restore` lines 898–904 calls the strict
`_v26_migration_gate` again while applying the same entry.  Thus a sealed
legal scale-2 delta is accepted structurally and then rejected during live
installation.  The supplied fixture never calls this direct-restore route.

### F4 — the claimed single large owner and 8-GB closure are false

The live bordered basis has no second `combined` Echelon, which is the right
structural change.  Base migration nevertheless calls
`_direct_boundary_entry`, which shallow-copies the legacy insertion event into
`basis.insertion_events`.  Each serialized insertion carries distinct full
sparse dictionaries at `column`, `boundary_row`, `combined_row`, and
`combined_detail.row`.  The tiny negative control confirmed that all four
equal full rows remain live as four distinct objects after the source entry
is discarded, in addition to the packed boundary owner.  Repeating this for
112355 B entries preserves rather than removes the relevant large-copy
failure mechanism.

The positive terminal adds another full-copy phase.  `pure_B_roster` carries
both boundary and combined rows, `mixed_basis` exposes every B row again, and
`_v26_canonicalize_compact` materializes complete Python dictionaries before
JSON emission.  The old checker then loads and canonicalizes comparable full
maps.  This is an avoidable terminal-size/peak-RSS path.  No production RSS
measurement exists, and the static ownership facts are already sufficient to
refuse the claim that the former 8-GB mechanism has been removed.

### F5 — the positive producer/checker contract cannot pass

V26's reached `pure_boundary_roster` emits nine fields and omits `column`.
The generated v36 `compare_kernel.roster_rows` requires exactly ten fields,
including `column`.  It therefore rejects every positive producer receipt
before comparing spans.  V26 also hard-codes `boundary_scale=1` and an empty
boundary reduction for all rows, so merely adding the missing field would
not make the payload truthful.

The `mixed_basis` comparison is also the obsolete two-echelon contract.  The
producer exposes pure B rows; an old checker B-labelled combined row after K
interleaving can differ by K components.  Comparing the span of only those
B-labelled combined rows is not the bordered `B+K` membership invariant.

Finally, physical checker replay is defined but not reached by v48.  On
producer RESOURCE v48 deliberately runs no checker.  On producer positive,
v36 calls `positive_result` from scratch and then `compare_kernel`; it does
not call `_v36_validate_physical` or `_v36_base_archive`, and `--base-zip` is
unused on that branch.  The from-scratch checker retains the old large
two-echelon computation, so it also reintroduces the resource mechanism the
producer change was meant to avoid.

### F6 — crash and terminal ordering are locally fail-closed, but not usable

Inside the reached writers, a physical shard is atomically written before
its HEAD, and an ordinary delta segment is atomically written before its
ordinary HEAD.  A crash between those writes leaves an orphan and causes a
later restore to reject rather than claim false progress.  Row-terminal
commit is in memory; the completed ordinary row delta is written before the
physical open-query HEAD is marked obsolete.  Thus the local order does not
durably advance row 27 early.

V48's RESOURCE and positive shell branches are exclusive, and its production
commands contain neither `--fixture` nor `--self-test`; fixture output cannot
forge its marker.  It checks source/proof/authority identities before Python,
uses no full archive extraction, and invokes one producer followed by at most
one checker.  These are genuine passes, but F1–F5 prevent either branch from
constituting a usable authenticated continuation.

### F7 — supplied fixtures do not close the reached gaps

The v26 delta-resume fixture authenticates no base ZIP and manually assigns
base flags before appending a third tiny shard; it checks only sequence/count,
not restored state equality or live epoch/counter/query continuity.  Its
memory fixture exercises fresh compact `add_boundary`, not migrated
`_direct_boundary_entry`, so it misses the four retained rows.  V36 reports
`base_delta_resume=true` without invoking `_v36_validate_physical`; its
“interleaved B after K” case compares ordinary small echelons rather than a
bordered K/B rebase.  Terminal exclusivity is a hand-built pair of dicts.
These booleans neither fabricate a production marker nor discharge the
acceptance gates.

## 5. Mandatory repairs and next action

The concrete mandatory repairs are:

1. Preserve the archived ordinary base/HEAD/delta filenames and pass the same
   HEAD path as both `--resume` and `--checkpoint`; alternatively perform a
   complete resealed chain fork with matching derived base identity.  Do not
   use the current partial rename.  Make RESOURCE reference that actual
   durable ordinary chain.
2. After full base replay, install and exactly compare the authenticated open
   query, oracle epoch, semantic counters, and completed-counter state before
   any new candidate work.  Extend producer delta restore to independently
   replay query/candidate/mask/rank/event/dual/epoch/semantic/HEAD continuity
   before installing any restored entry.
3. Implement the two scale contracts separately: frozen migration permits
   boundary scale 1 or 2 but requires combined scale 1; new bordered deltas
   permit their normalized scale 1 or 2.  Apply the bordered gate, not the
   frozen migration gate, when restoring post-base deltas.  Mirror these
   rules in the independent checker.
4. Replace migrated insertion events with compact semantic references that
   retain no `column`/boundary/combined row bodies.  Replace positive terminal
   rosters/mixed maps with a bounded streamed or identity/digest contract so
   canonicalization and checker input do not rematerialize multiple complete
   B stores.
5. Define one truthful bordered producer/checker schema: retain/reconstruct
   the raw B grammar and immutable K roster, compare the full bordered
   `B+K` invariant, and remove hard-coded scale/reduction fields.  Wire the
   independent physical base-plus-delta replay into every exact driver branch
   that accepts or carries physical state; do not launch the old duplicate
   from-scratch checker as the positive path.
6. Exercise the actual repaired entry points on a tiny archive with the real
   archived filename pattern: ordinary resume/write, authenticated base state
   equality, a boundary-2/combined-1 frozen entry, a post-base scale-2 delta
   through direct restore, compact migrated ownership, RESOURCE reference,
   physical checker acceptance, and one-field resealed rejection controls.

Safety for the exact v48 driver is `commit/adopt = NO`, `push for production =
NO`, `dispatch = NO`.  Committing this audit record is separate and safe; it
does not authorize v48.

There is no safe production action now.  The smallest next action is a
versioned v27/v37/v49 repair limited to the six items above, followed by the
bounded reached-route fixture and another independent audit.  Only after that
audit should the parent make one authorized production dispatch.  A4 remains
`1/3` through row 26; no A4, lift, fake, Ihara, MEMBER, or NONMEMBER claim is
promoted.

`A4_BORDERED_RESUME_STOP`

verified=false
