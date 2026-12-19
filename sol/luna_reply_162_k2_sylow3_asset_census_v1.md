# Luna 162 — K2 Sylow-3 asset census v1

Date: 2026-08-25  
Role: independent mechanical asset census only  
Execution: repository text/JSON inspection and SHA-256 only; no new group
enumeration, GAP run, git, or GHA

## 1. Terminal verdict

```text
COMPLETE_ML_K2_ROSTER_SERIALIZED = NO
K2_CANONICAL_GT_PRODUCT_FORMULA_PRESENT = YES_PAPER_FORMULA_ONLY
K2_TOTAL_PRODUCT_TABLE_PRESENT = NO
K2_TOTAL_REDUCTION_TRANSITION_PRESENT = NO
K2_SYLOW3_GENERATOR_CERTIFICATE_PRESENT = NO
R07_LOCAL_COORDINATE_AND_FIXED_ROW36_FIBRE_PRESENT = YES_CROSS_CHECKED
```

The repository does **not** presently serialize the complete finite group
`ML(K2)=GT(K2)`.  What is serialized for K2 is the complete **48-point raw
candidate fibre above the single zero-based roof row 36**, with exactly two
valid points, R07 and R40.  This is not a 1,944-element K2 roster and is not a
Cayley table.

The canonical GT composition and reduction formulas are present in the paper
notes.  They have not been materialized as a total K2 pair-to-ID product lookup
or a total K2-to-roof transition table.  The marked quotient

```text
Q = G36 x PSL(2,8) x C3,  |Q| = 35,271,936
```

is the quotient in which the `f` coordinate is evaluated; it is **not** the
finite shadow group `ML(K2)`.  A Sylow-3 subgroup of Q therefore cannot be
substituted for a Sylow-3 subgroup of `ML(K2)`.

## 2. The actual K2 asset: one local fibre

### 2.1 Producer receipt

| path | bytes | SHA-256 |
|---|---:|---|
| `ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json` | 62,680 | `48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9` |

The load-bearing keys are:

- `registered_contract_snapshot.joint_marked_quotient`:
  `candidate_definition = "H=K1 cap L3=K1 cap N3"`,
  `PB3_marked_quotient = "G36 x PSL(2,8) x C3"`, and
  `orders.PB3_joint = 35271936`;
- `registered_contract_snapshot.row36_raw_fibre.raw_roster`: 48 rows;
- `predicate_trace`: 48 rows;
- `CLAIM-COVER-RUNG-1`: `registered_raw_count=48`,
  `evaluated_count=48`, `positive_count=2`, `rejected_count=46`,
  `complete=true`;
- local raw-roster digest:
  `e78d8ad66801a988d9c1ea2498c333626188c738f683da29c91ea96d4ffb3f11`.

Each local row has keys
`f,m_mod_36,raw_id,reduction,row_sha256,source_word_sha256,source_word_signed_xy`.
There is no key containing all K2 elements, a total composition table, a total
inverse map, a Sylow subgroup, or Sylow generators.

### 2.2 Independent checker assets

| path | bytes | SHA-256 | decisive keys/scope |
|---|---:|---|---|
| `crosscheck/verdicts/d972_rung_ordinary_idx3_checker_baseline_v1_20260824.json` | 48,647 | `1be0454ab32d6f24b639000f1be3a01c17e16eea997c673ac0a1ace2d2bfcafb` | `row36_raw_universe.coordinate_rows[48]`, digest `9703901586b1b7ffb1fc5c07e527b5bf4259a619a775200aa313e4eb00bf7d00`, and `complete_predicate_replay_checker_only` |
| `crosscheck/verdicts/d972_rung_ordinary_idx3_crosscheck_v1_20260824.json` | 9,423 | `b95e3f6a8a3a40149b7c4299412078f374cbeb653074e5314b83f6606e7fd0cf` | `semantic_replay.raw_fibre_and_signed_words`, `semantic_replay.claim_cover_and_predicates`; `cross_checked=true` only for the fixed-row result |
| `search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json` | 46,928 | `1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656` | `joint_marked_quotient`, `row36_raw_fibre`, and a one-seed predicate contract; it is preregistration, not a full-group outcome |

The cross-checked points are the local rows R07 and R40.  In particular, R07
has `m_mod_36=0`, G36 coordinate
`[[4,0],[32,0],[0,0]]`, C3 coordinate zero, and signed-word SHA-256
`6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00`.

### 2.3 Later exact-Q data remain quotient data

| path | bytes | SHA-256 |
|---|---:|---|
| `search/certs/d972_r07_normalizer_lift_v1_20260825.json` | 727,381 | `5fc9dcd3291668890dfafe0e7a739b69bca7088556ccbf80948e506e2401b8e8` |

Its `finite_3adic_premise` records the marked quotient Q, its lower-central
orders, `g07_order=9`, and the R07 marked coordinate.  It has no K2 element
roster, GT composition table, transition table, or Sylow-generator record.

## 3. Complete rosters which must not be relabelled K2

### 3.1 The 1,944-row roster is K1, not K2

| path | bytes | SHA-256 |
|---|---:|---|
| `search/certs/b3_gentle_source_census_preflight_v1_20260823.json` | 887,124 | `c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2` |
| `crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json` | 4,931 | `e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e` |

The first file explicitly says

```text
SOURCE_OBJECT = K=K^(36) intersection N_S4
TARGET_OBJECT = M=K^(9) intersection N_S4
```

and contains:

- `source_roster[1944]`, with row keys
  `k36_row_index,k36_row_sha256,m_mod_36,m_mod_9,ns4_row_index,ns4_row_sha256,reduction_target_id,source_id`;
- `target_roster[972]`;
- `target_fibres[972]`, every fibre having size two;
- source-roster digest
  `7b3cf3432c95e93580ef0096d734b00d1554800b1850b047096b5c60afaaa9f5`;
- target-roster digest
  `6dfac1f00a9d82150d018bf273f6dad47700b283ef0d51dbce2b6de9213d0962`.

The independent verdict replays `source_rows=1944`, `target_rows=972`, and the
2-by-972 fibre histogram with `replay.cross_checked=true`.  This is a complete
K1-to-M census.  Its cardinality happens to equal the paper-candidate value
`|GT(K2)|=1944` in v60, but the object labels and quotient coordinates differ;
cardinality equality is not an identification or a K2 serialization.

### 3.2 Roof words and component Cayley tables are also not K2

| path | bytes | SHA-256 | contents |
|---|---:|---|---|
| `search/certs/d972_b4_word_key_artifact_v1_20260816.json` | 176,474 | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` | keys `schema,count,source_target_key_digest,frozen_tuple_sha256,canonical_bytes_sha256,rows`; `rows[972]` are roof words/keys, not K2 rows |
| `certificates/K36.v1.json` | 727,834 | `feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719` | dihedral component `shadows[216]`, flat `composition_table[46656]`, `inverse_map[216]`, `reduction` |
| `certificates/K9.v1.json` | 173,224 | `ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e` | dihedral component `shadows[108]`, flat `composition_table[11664]`, `inverse_map[108]`, `reduction` |

These are useful construction ingredients, but neither component table is the
joint K2 shadow group table.

The arithmetic receipt is likewise not a substitute:

| path | bytes | SHA-256 |
|---|---:|---|
| `search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json` | 10,559 | `94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d` |

It authenticates `canonical_universe.count=972` only.  In particular,
`arithmetic_bridge.source_quotient.elements=[]`,
`multiplication_table=[]`, `generators=[]`, and
`finite_subgroup.generators=[]`, with status
`MISSING_FROM_FROZEN_CORPUS` / `NOT_EMITTED_BLOCKED_UNKNOWN`.

## 4. Product and transition census

The canonical formulas are present in:

| path | bytes | SHA-256 | location |
|---|---:|---|---|
| `docs/week1-定義ノート.md` | 26,498 | `24db1372fd191659f1f0149cb669870dff470db1f779d3e5f83dba4171501c6c` | composition (3.53) and reduction (3.60) |
| `sol/proof_r07_pointed_sylow3_cofinal_lift_v60.md` | 12,188 | `0d53099c135f51ec03fbf7937e5cec1c259c54e16051d740ab3cb0af17aea862` | equations (1.1)--(1.2); status is explicitly paper-proof candidate, `cross_checked=false` for the new replay/criterion |

The formulas are

```text
(m1,f1)(m2,f2) = (2*m1*m2+m1+m2, f1*E_(m1,f1)(f2))
R_(N,H)[m,f]   = [m mod H_ord, f mod H_F2].
```

What is absent is the K2-specific canonicalization step taking the computed
pair back to a stable K2 element ID.  The only serialized K2 reductions are
the 48 local `raw_roster[*].reduction` records, all over row 36.

A repository JSON key census found only two files containing a literal
`multiplication_table` key.  The arithmetic receipt above has an empty table;
`search/certs/gtpi_closure_20260801.json` (6,768 bytes, SHA-256
`761785795c1346b06b575caa27f0a82dd96c2ed97efcea874d3d3cc2bf683f35`)
has a 20-row table for the unrelated `K_pi` model, not for K2 (and its own
level caveat restricts that implementation to PB3).  Dihedral certificates
use `composition_table`, but none is a K2 joint certificate.

There is prepared roof power-spectrum code, but no completed receipt in the
repository:

| path | bytes | SHA-256 | status |
|---|---:|---|---|
| `search/d972_power_spectrum_v3.g` | 14,033 | `e9a11a427ce133f4f561528f8c78dd25e668cb24f53cff30a756fc546e362d87` | producer source only |
| `search/check_d972_power_spectrum_v3.py` | 29,200 | `adc92aef61da3f96a593c7acfc6f3b7ab95a93d57ae5d4e3dbcd848381f3097f` | checker source only |
| `sol/luna_reply_157bf_power_square_subgroup_v3.md` | 5,189 | `7a91458cd8ce5775b60af8f49132283cb8ff2a43890dbc8c9e5c11f115915f60` | terminal `POWER_SPECTRUM_V3_READY_FOR_GHA`; no run/receipt |

Consequently even the lossless 243-member roof square subgroup roster proposed
there is not presently a serialized outcome.

## 5. Sylow-3 materialization status

The present assets support the following limited statements mechanically:

- R07 is an explicit K2 point above roof row 36;
- its local quotient coordinate and signed word are pinned;
- v60 gives a paper-candidate derivation that R07 has GT order nine and that
  the desired Sylow subgroup would have order 243 and map isomorphically to
  the roof square subgroup.

They do **not** supply any of the following as a replayable finite-group
certificate: a member list for that K2 Sylow subgroup, a generating set, roof
Sylow membership words, explicit K2 lifts of roof Sylow generators, or an R07
membership word in the generated subgroup.  Therefore the abstract existence
argument in v60 is not yet an explicit generator materialization.

## 6. One first missing datum

```text
FIRST_MISSING_DATUM = K2_TOTAL_FIBRE_ROSTER_OVER_X_V1
```

This should be one canonical record indexed by all 972 frozen roof target IDs,
containing the two settled K2 lifts above each target: 1,944 unique stable K2
IDs in total, with `[m,f in Q]` (or a lossless signed-word representative),
row digests, and the total roof target ID.  The record must include a canonical
`[m,f] -> K2_ID` lookup.

That single datum closes the current first gap: formula (3.53) can then be
replayed and its output looked up to materialize the K2 product, while (3.60)
is already recorded rowwise.  For the pointed v60 route one can restrict the
same roster to a fixed generating set of the roof Sylow subgroup and select
the unique 3-element lift of each generator, producing the required K2 Sylow
generators containing R07.  Until this datum (or a smaller independently
certified generator-lift section serving exactly that role) exists, the status
must remain `ASSET_ABSENT`, not `ML(K2)_MATERIALIZED`.

```text
K2_SYLOW3_ASSET_CENSUS_COMPLETE__FULL_GROUP_AND_GENERATORS_ABSENT
```
