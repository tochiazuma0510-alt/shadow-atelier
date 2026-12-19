# Luna 162 — PSL strip roster census v1

Date: 2026-08-25  
Role: Luna / read-only mechanical asset census  
Evidence grade: **candidate census** (no new group computation; no mathematical promotion)  
Terminal: `CENSUS_NO_SERIALIZED_ACTUAL_ISOLATED_B4_PSL_STRIP_ROSTER`

## 1. 結論

現 worktree 内には、次の四条件を一つの versioned artifact/script で同時に満たすものは見つからなかった。

1. actual **isolated B4** edge/window が exact ID と pin 付きで固定されている。
2. relative correction kernel が `V = PSL(2,8)^u`、relation residual が `N = PSL(2,8)^t` と factor coordinates まで固定されている。
3. theta/tau/A.18 の同一 source word に由来する全 occurrence が、少なくとも `constraint_index`, `printed_position`, `sign`, `source_index`, `target_index`, `inner`, `field_exponent` 付きで列挙されている（parallel occurrences を保持）。
4. 各 constraint の fixed defect が同じ `N = PSL(2,8)^t` coordinates で格納されている。

従って、**v59 holonomy input への直接変換は不可**である。これは非存在の数学主張ではなく、現 repo の serialized asset census の結果だけである。

## 2. 正本側に既に記帳された欠品

| path | current SHA-256 | census 上の記述 |
|---|---|---|
| `sol/proof_r07_psl_strip_normal_form_v48.md` | `237b4a7b7bea53bde21a65bbfdf5d3944391d5dbe7e979e7eb91c88b2136df0f` | `V=S^u`, `N=S^t` の条件付き normal form。必要 row は source index、field twist、inner conjugation、sign/position、fixed defect（§3、特に lines 259, 271–277）。actual instance は供給しない。 |
| `sol/proof_r07_psl_strip_leaf_elimination_v52.md` | `d5116b83dab00e9b8c7ab44a36f7a9c06b2422b06fd51fa4ae305420cd327783` | labelled bipartite **multigraph** と parallel occurrence 保持の paper reduction。actual roster は供給しない。 |
| `sol/proof_r07_sylow3_torus_linearization_v57.md` | `8c69518ba9aa51e7d08f88aac79debd0a3d652315c5a2401de0fcc25bd463014` | lines 182–184 が最初の finite datum を source/target Sylow、occurrence images、unit labels、defect membership と明記。line 189 は actual cofinal roster 未通過と明記。 |
| `sol/proof_r07_sylow3_torus_holonomy_v59.md` | `29218b814550fc1344dd4162b7ff9bddaa5ddffb99ebdb094acc23fbf4633cec` | v59 input は variable/constraint bipartite multigraph、各 edge の exact `lambda_e in Aut(S)`、parallel edges、各 `d_a`。lines 144–153 は actual strip の serialize を次計算とし、この note 自身は actual instance を評価しない。 |

## 3. 最深の concrete 実例と、条件から外れる箇所

### 3.1 concrete B4 nonabelian chief の最深実例（simple type が違い、isolated ではない）

- `ci/b345_157dp_artifacts_32171982444/d972_b4_fc8_a5four_v1.json`
  - SHA-256 `558faee7864ab1162aaa40a9d2e2ad7bd1926987561cde9e3d3a9ee69690c584`
  - bytes `15406`
  - terminal/status `FC8_A5_FOUR_CHIEF_CROSSCHECKED`
  - relevant keys:
    - `chief_factor.B4_chief = true`
    - `chief_factor.S = "A5"`
    - `chief_factor.t = 4`
    - `chief_factor.registered_factor_isolatedness_used_as_premise = false`
    - `chief_factor.isolated_audit_window_source = "Corollary 3.5 (FV-5); not computed here"`
- `ci/b345_157dp_artifacts_32171982444/d972_b34_a5_selected_lift_v1.json`
  - SHA-256 `d3cb729d972a1b460cd8f0a76b49cd6abf4eafd7fe0c112ad0ad742de5200157`
  - bytes `152572`
  - terminal/status `B34_A5_LAYER_FIXED_OUTSIDE_ROOF_LIFT_CROSSCHECKED`
  - useful serialized keys: `d1_preflight.a18_names`, `d1_preflight.a18_maps`, `d1_preflight.twenty_composites`, `fine_layer_binding.H_over_L = "A5^4"`.
  - exclusion key: `fine_layer_binding.L_isolated_assumed = false`.

これは現 repo で見つかった最深の concrete B4 chief/coface 実例であるが、`A5^4` であり `PSL(2,8)^u -> PSL(2,8)^t` strip ではない。また inner/field-labelled theta/tau/A.18 common-word occurrence multigraph を持たないので v59 input へ変換できない。

### 3.2 PSL-marked 6/158 と A.18 blocks を同じ script に置く最接近資産（未 materialize、非 isolated）

- `search/d972_b4_typed_bundle_v2.g`
  - SHA-256 `ce94ada303086d365c42474a9f3fbe7dc7d9c75545ec24e8be1f9a4d08fc3d74`
  - bytes `26814`
  - pins:
    - `search/certs/d972_b4_p2_magnus_input_v2_20260816.json`, SHA-256 `c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9`
    - `search/certs/d972_b4_word_key_artifact_v1_20260816.json`, SHA-256 `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9`
  - code-level output keys: `cofaces.{blocks,block_order,a18_maps,a18_to_block_certificate}`, `m_binding.components[*].source_definition`, `b4_s4_core`, `blockers`.
  - PSL hook: `m_binding.components[name="N_S4"].source_definition = "PSL(2,8) plus BuildQTGeneral"`.
  - fail-closed boundary: generated receipt is designed as `UNKNOWN_TYPED_BUNDLE`; `b4_s4_core.status = "MISSING"` and named intersection/isolation data are not supplied.
  - the advertised materialized outputs `ci/out/d972_b4_typed_bundle_v2.json` and `ci/out/d972_b4_typed_bundle_v2_certificate.json` are **absent** from the current worktree.

この script は literal A.18 rows を持つが、`V=S^u`, `N=S^t` factor decomposition、actual isolated edge、per-occurrence source/inner/field labelsを持たない。

### 3.3 isolatedness と PSL-head の最接近資産（typed PB4 object ではない）

- `search/certs/d972_phase2b_nonsplit_v1_20260813.json`
  - SHA-256 `648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9`
  - keys: `candidate.library_id = "PerfectGroup(32256,2)"`, `candidate.library_label = "L2(8) N 2^6"`, `candidate.V_order = 64`, `isolatedness.N_E_isolated = true`, `isolatedness.K9_intersection_N_E_isolated = true`.
  - `model_boundary.status = "UNKNOWN"`; normal kernel is order 64, not `PSL(2,8)^u`; no typed PB4 coface occurrence roster exists in this file.

従ってこの isolation bit を v59 の isolated B4 strip pin と読み替えることはできない。

## 4. 再利用可能だが分離された部品

| component | exact asset / SHA-256 | present keys | missing for v59 |
|---|---|---|---|
| PSL/Frobenius model | `search/certs/pgl28_independent_window_receipt_v1_20260823.json` / `04c1232ebc89bb027fa72c0bc1db036e6c13dfbd6712fa761c9520a7849ccdb4` | `field_and_group.field`, `.frobenius.images`, `.frobenius.order=3`, `.derived_order=504`, 28-object independent-window data | `scope` explicitly excludes B4; no actual strip, coface occurrence, inner/source-index label, or defect. Status is `PASS_PRODUCER_ONLY`. |
| theta/tau/A.18 common-word contract | `crosscheck/d972_row36_bridge_baseline_v1_20260824.json` / `5ba6067d3ea9899c582dc1842636599505fa4aadee966d4d9c4e7b13e21785a1` | `predicate_contract.theta`, `.tau`, `.tau2`, `.A18_identity_serialized_cofaces`, `.Dpap_native_written_evaluation`, `.same_word_rule` | contract/baseline only; `quotient_contract` and `target_contract` are null; no PSL strip factor coordinates or inner/field-labelled occurrences. |

これらは将来の serializer の部品にはできるが、別 artifact 間に factor-coordinate identification がないため、機械的 join は不可である。

## 5. datum availability matrix

| required datum | current repo |
|---|---|
| actual isolated B4 edge/window IDs and immutable pins | **absent for a PSL strip** |
| `u,t` and explicit isomorphisms `V ~= PSL(2,8)^u`, `N ~= PSL(2,8)^t` | **absent** |
| one row per theta/tau/A.18 occurrence | generic/common-word rows exist in other quotients; **absent for an actual PSL strip** |
| `source_index` / `target_index` | **absent for an actual PSL strip** |
| inner conjugator in fixed PSL coordinates | **absent** |
| field exponent in `Z/3` | abstract/model Frobenius exists; **absent per actual occurrence** |
| exact absorbed `lambda_e in Aut(PSL(2,8))` | **absent** |
| parallel occurrence identity and printed order/sign | generic A.18 order exists; **absent as a PSL-strip multigraph** |
| fixed defect `d_a` in the same `PSL(2,8)^t` coordinates | **absent** |

## 6. first missing datum（一件に限定）

`FIRST_MISSING_DATUM = ACTUAL_ISOLATED_B4_PSL_STRIP_OCCURRENCE_ROSTER_V1`

すなわち、**一つの actual isolated B4 chief edge**について、edge/window pins、`u,t` と両側 factor-coordinate identifications、全 theta/tau/A.18 occurrence rows

```text
{relation, constraint_index, printed_position, sign,
 source_index, target_index, inner_element, field_exponent}
```

（parallel row を消さない）および同じ target coordinates の `fixed_defects` を一つの versioned machine-readable object に束縛した roster である。

この一件が出れば、各 row から absorbed `lambda_e` を作って v59 の labelled bipartite multigraphへ直変換できる。現状はこの roster 自体が無いため、28-torus holonomy input の生成開始点がない。

## 7. 作業境界

- 新しい群計算、GAP/Python producer run、数学的存在判定は行っていない。
- git/GHA 操作なし。
- v1/v2 frozen artifacts を含め、指定返信以外のファイル変更なし。

