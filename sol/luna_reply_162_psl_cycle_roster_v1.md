# Luna 162: actual PSL-cycle roster audit v1

Date: 2026-08-25
Role: Luna / read-only serialized-asset audit
Evidence grade: candidate census; no new finite-group computation
Terminal: `PSL_CYCLE_ROSTER_INPUT_ABSENT`

## 1. Verdict

The repository does not contain the three records needed to feed the v77
Sections 4--5 fixed-point solver for an **actual isolated B4
PSL(2,8)-strip**:

1. an occurrence-incidence roster with inner/field labels and printed order;
2. the labelled obstruction-core topology after canonical v52 peeling; and
3. for a split edge, a generating detector roster and its `Delta_j` values on
   the finite relation-root set.

The actual topology ledger is therefore:

| v52 core class | actual serialized count |
|---|---|
| empty | `UNKNOWN` |
| nonempty forest | `UNKNOWN` |
| simple cycle | `UNKNOWN` |
| higher core | `UNKNOWN` |

These are not zero counts. The actual edge roster on which the four-way
classification would be run has not been serialized. The actual split versus
nonsplit label is also absent, so v27 cannot yet be invoked to mark the onto
gate automatic.

## 2. Non-duplicating audit boundary

I did not rerun the census recorded in
`sol/luna_reply_162_psl_strip_roster_census_v1.md`, whose terminal is
`CENSUS_NO_SERIALIZED_ACTUAL_ISOLATED_B4_PSL_STRIP_ROSTER`. I audited only the
assets added after that report. Those machine assets are K2 assets; no new
PSL-strip occurrence/core/detector JSON was added.

The later v77 note itself says near its beginning that the actual labelled
core roster is not serialized. Its final ledger retains both

```text
ACTUAL_ALL_EDGE_CORE_TOPOLOGY_AND_LABELS
ACTUAL_ALL_EDGE_ONTO_DETECTOR_RESULTS
```

as `OPEN`.

An exact-key delta search found no actual B4 PSL-strip record joining any of
`peeled_core`, `obstruction_core`, `core_topology`, `cycle_holonomy`,
`accepted_roots`, `onto_detector`, `detector_roster`, `field_exponent`,
`inner_conjugator`, `fixed_defect`, `parallel_occurrence`, and `peel_order`.

## 3. Closest assets and why none is the required record

| asset | schema / status | usable content | exclusion from v77 input |
|---|---|---|---|
| `sol/proof_r07_psl_strip_normal_form_v48.md` | paper theorem | Conditional `V=S^u`, `N=S^t` ordered-occurrence normal form | No actual edge, factor coordinates, or occurrence values |
| `sol/proof_r07_psl_strip_leaf_elimination_v52.md` | paper theorem | Labelled bipartite multigraph and canonical leaf peeling | No actual graph or peel receipt |
| `search/certs/pgl28_independent_window_receipt_v1_20260823.json` | `pgl28-independent-window-producer-receipt/v1`, `PASS_PRODUCER_ONLY` | GF(8), Frobenius, and a 504-element derived/PGL model | Scope explicitly excludes B4; no actual edge/coface incidence |
| `crosscheck/verdicts/pgl28_independent_window_v1_20260823.json` | `pgl28-independent-window-independent-crosscheck/v1`, `PASS`, `cross_checked=true` | Independent replay of that finite-field/group model | B4 scope remains absent; reusable only as a group-operation model |
| `crosscheck/d972_row36_bridge_baseline_v1_20260824.json` | `d972-row36-pent-bridge-independent-contract/v1` | Printed theta/tau/A.18 same-word contract | No actual PSL factor maps, occurrence labels, or defects |
| `ci/b345_157dp_artifacts_32171982444/d972_b4_fc8_a5four_v1.json` | `d972-b4-fc8-a5four/v1`, `FC8_A5_FOUR_CHIEF_CROSSCHECKED` | Concrete B4 nonabelian chief `A5^4` | Simple type is A5, not PSL(2,8); registered isolatedness is not used as a premise |
| `ci/b345_157dp_artifacts_32171982444/d972_b34_a5_selected_lift_v1.json` | `d972-b34-a5-selected-lift/v1` | Concrete selected `A5^4` lift | `L_isolated_assumed=false`; no PSL occurrence graph |
| `search/certs/split_affine_1661_receipt_v2_20260823.json` | `split-affine-1661-producer-receipt/v2`, `STOPPED_AT_MARKED_GENERATION_GATE` | Split `2^6 semidirect PSL(2,8)` family | Chief kernel is `C2^6`, scope excludes B4, and `component_census.evaluated=0` |
| `crosscheck/verdicts/split_affine_1661_crosscheck_v1_20260823.json` | `split-affine-1661-independent-check/v1`, `PASS` | Independent replay of the preceding split family | It is not a v27 detector-on-cycle record |
| `search/certs/d972_phase2b_nonsplit_v1_20260813.json` | `d972_phase2b_nonsplit/v1` | `L2(8) N 2^6` and isolatedness bits | Normal kernel has order 64, `model_boundary.status=UNKNOWN`, and no `PSL^u -> PSL^t` incidence |
| `ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json.row18_core.json` | `d972-d972core-c2six-intersection/v2`, `CORE_INTERSECTION_V2_COMPUTED` | B4 group-core intersection | The filename's `core` is not the v52 incidence 2-core; there are no topology/peel/cycle fields |
| `search/certs/fc23_25_involution_split_label_v1_20260819.json` | `fc23_25/v1` | Roof-row involution/split labels | Its `split` is unrelated to the v27 split-chief onto gate |

Relevant immutable pins are:

```text
pgl28 producer receipt:
  bytes=64765
  sha256=04c1232ebc89bb027fa72c0bc1db036e6c13dfbd6712fa761c9520a7849ccdb4
pgl28 independent verdict:
  bytes=4822
  sha256=401bdbc7a7b34c49e7217e997e72af4ec7dd6db3eccb09bd1ad8f265bc61e91a
row36 printed-relation baseline:
  bytes=14624
  sha256=5ba6067d3ea9899c582dc1842636599505fa4aadee966d4d9c4e7b13e21785a1
fixed PSL generating-pair certificate:
  path=certificates/S4.v2.json
  bytes=287984
  sha256=c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d
  generation_checks.gen_ambient=504
fixed PSL independent verdict:
  path=crosscheck/verdicts/S4.psl.verdict.json
  bytes=470
  sha256=8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28
A5-four actual B4 chief receipt:
  bytes=15406
  sha256=558faee7864ab1162aaa40a9d2e2ad7bd1926987561cde9e3d3a9ee69690c584
split-affine receipt:
  bytes=12566
  sha256=eb8c4c9dd839a1a96643360228626345c7fa91c998f87f1714bad2c00d2a6ab3
```

## 4. First missing datum

```text
FIRST_MISSING_DATUM =
  ACTUAL_ISOLATED_B4_PSL_STRIP_OCCURRENCE_ROSTER_V1
```

The peeled topology is a deterministic derivative of the occurrence
multigraph. A cycle holonomy is a deterministic derivative of a peeled
simple-cycle component. Detector values are derivatives of complete relation
assignments. Consequently the work must start from one actual occurrence
roster, not from three separate topology/holonomy/detector searches.

## 5. Minimal non-duplicating producer specification

The first universe should contain only **one preregistered actual isolated B4
chief edge above R07**. The proposed output schema is

```text
d972-r07-isolated-b4-psl-strip-cycle-roster/v1
```

and has the following minimum sections.

### 5.1 Immutable edge and factor binding

```json
{
  "edge": {
    "edge_id": "...",
    "coarse_window_pin": {"path": "...", "bytes": null, "sha256": "..."},
    "fine_window_pin": {"path": "...", "bytes": null, "sha256": "..."},
    "quotient_map_pin": {"path": "...", "bytes": null, "sha256": "..."},
    "isolated_B4_certificate_pin": {"path": "...", "bytes": null, "sha256": "..."},
    "coarse_point": "R07",
    "split": true,
    "split_or_nonsplit_certificate_pin": {"path": "...", "bytes": null, "sha256": "..."}
  },
  "factor_coordinates": {
    "simple_type": "PSL(2,8)",
    "simple_order": 504,
    "V_power": null,
    "N_power": null,
    "V_factor_embeddings_and_projections": [],
    "N_factor_embeddings_and_projections": []
  }
}
```

The `null` values are schema placeholders only; an accepted artifact requires
exact positive byte counts and positive factor powers. `split` must never
receive an uncertified default. If the edge binding is
absent, the producer must fail closed rather than emit an `empty` core.

### 5.2 Ordered joint occurrence roster

Each theta/tau/A.18 target-simple-factor constraint is emitted as a canonical
ordered word which includes the fixed coefficients.

```json
{
  "constraint_id": "A18:a=...",
  "relation": "H310|H311|A18",
  "target_index": 0,
  "fixed_defect_perm9": [0,1,2,3,4,5,6,7,8],
  "ordered_word": [
    {"kind": "fixed", "value_perm9": [0,1,2,3,4,5,6,7,8]},
    {
      "kind": "occurrence",
      "occurrence_id": "...",
      "printed_position": 0,
      "source_index": 0,
      "sign": 1,
      "automorphism": {
        "inner_conjugator_perm9": [0,1,2,3,4,5,6,7,8],
        "field_exponent_mod3": 0
      }
    }
  ]
}
```

Repeated or parallel occurrences retain distinct `occurrence_id` values. PSL
elements use the canonical 9-point permutation encoding reconstructed by the
cross-checked PGL28 model. Only that group model is reused; its
independent-window outcome is not reinterpreted as B4 incidence. The row36
baseline supplies the printed relation convention, while the producer must
extract the actual factor maps from the named edge.

### 5.3 Canonical peel and topology compiler

The v52 least-variable leaf rule is replayed from the preceding roster and
emits:

```json
{
  "peeling": {
    "steps": [
      {
        "ordinal": 0,
        "pivot_variable": 0,
        "constraint_id": "...",
        "pivot_occurrence_id": "...",
        "deleted_occurrence_ids": []
      }
    ],
    "free_unpivoted_variables": [],
    "zero_degree_constraints": [],
    "edge_roster_reconstruction_sha256": "...",
    "core_components": [
      {
        "component_id": "C1",
        "variables": [],
        "constraints": [],
        "occurrence_ids": [],
        "variable_degrees": [],
        "constraint_degrees": [],
        "parallel_occurrence_count": 0,
        "cycle_rank": 0,
        "topology": "empty|forest|simple_cycle|higher_core"
      }
    ]
  }
}
```

Classification is componentwise and frozen as follows.

- `empty`: no retained constraint vertex.
- `forest`: nonempty and multigraph cycle rank zero.
- `simple_cycle`: connected, every retained variable and constraint has
  degree two, and there is no repeated/parallel occurrence.
- `higher_core`: every other case, including a parallel two-edge cycle,
  branching, and multiple independent cycles.

A disconnected edge retains its component roster and class histogram; it is
not collapsed to one class.

### 5.4 Direct v77 Section 4 input

For each `simple_cycle`, choose the least variable as root, freeze an
orientation and constraint order, and emit every transition and the composed
holonomy:

```json
{
  "component_id": "C1",
  "root_variable": 0,
  "oriented_constraints": [],
  "transitions": [
    {
      "A_perm9": [0,1,2,3,4,5,6,7,8],
      "alpha": {
        "inner_conjugator_perm9": [0,1,2,3,4,5,6,7,8],
        "field_exponent_mod3": 0
      },
      "epsilon": 1,
      "B_perm9": [0,1,2,3,4,5,6,7,8]
    }
  ],
  "holonomy": {"A_perm9": [], "alpha": {}, "epsilon": 1, "B_perm9": []},
  "fixed_roots_perm9": [],
  "all_504_roots_replayed": true
}
```

This is the direct input for v77 (4.2)--(4.4). A `forest` or `higher_core`
must not be passed to the cycle solver; its separate lane remains `UNSOLVED`.

### 5.5 Direct v77 Section 5 split-onto record

At a split edge, embed the PSL generating pair `S,T` pinned by
`certificates/S4.v2.json` (`generation_checks.gen_ambient=504`) into each
factor of `V=S^u`. These `2u` elements are the detector roster, and the
producer must replay that they generate V. This is not the lexicographic
`S,T` pair in the PGammaL independent-window receipt, which generates the
1512-element semilinear group. Every detector is evaluated with the same
lifted word map after v52 reverse peeling has reconstructed the complete
relation assignment.

```json
{
  "split_onto": {
    "mode": "nonsplit_automatic|split_componentwise|split_global",
    "detector_roster": [],
    "detector_roster_generates_V": true,
    "componentwise_dependency_certificate": null,
    "root_tuple_evaluations": [
      {
        "roots": {"C1": "..."},
        "full_assignment_sha256": "...",
        "delta_values": [],
        "onto": true
      }
    ],
    "accepted_root_tuples": []
  }
}
```

Componentwise detector independence must not be assumed. Without a proof of
that independence, the producer evaluates the detector on the full root tuple
as in v77 (5.4). Only a pinned nonsplit certificate permits
`nonsplit_automatic` and omission of the detector table.

## 6. Fail-closed acceptance gates

The minimal producer/checker must reject at least:

1. missing or drifting edge/window/isolation/split pins;
2. failure of the `V ~= S^u`, `N ~= S^t` factor-map round trips;
3. noninjectivity or source-factor omission in the actual joint common-word
   map;
4. an omitted/duplicated occurrence, collapsed parallel row, or mutated
   printed order/sign;
5. a one-entry inner conjugator, field exponent, or fixed coefficient mutant;
6. a peel log that does not reconstruct the original occurrence multigraph;
7. a `simple_cycle` claim that fails degree-two/no-parallel conditions;
8. disagreement between transition/holonomy data and the original ordered
   constraints in the complete 504-root replay;
9. a split detector roster that does not generate V; and
10. an unjustified replacement of a global detector by componentwise tests.

The producer and independent checker must not share group helpers. The
producer may pin/reuse the existing PGL28 group operations; the checker should
reconstruct PSL independently and replay occurrence, peel, holonomy, and
detector records.

## 7. Work boundary

This audit used only existing-file reads and schema/key inspection. It ran no
GAP, heavy Python enumeration, GHA, Git, or Lean. It did not implement the
proposed producer. With no actual roster, manufacturing topology or detector
values and labelling them `empty` or `PASS` would be unsound.

`PSL_CYCLE_ROSTER_V1_FIRST_MISSING_AND_MINIMAL_SCHEMA_RECORDED`
