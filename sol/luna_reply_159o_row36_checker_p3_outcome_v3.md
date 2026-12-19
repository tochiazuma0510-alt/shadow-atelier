# Luna independent p=3 fixed-row36 outcome replay (v3)

Date: 2026-08-24  
Role: author-separated Luna checker  
Outcome: **PASS, scoped to the p=3 fixed-row36 universe**  
First mismatch: **none**

Terminal token:

`PENT159O_ROW36_P3_CROSSCHECK_PASS__CLAIM_COVER_CLOSED__SCOPED`

This closes the independent `CLAIM-COVER-PENT-CANARY-2` replay for the complete p=3 fixed-row36 universe. It does **not** name K2, emit a mode token, promote across primes, or constitute Lean verification.

## 1. Immutable handoff and firewall

The checker bound both files by byte count and SHA-256 before JSON parsing:

- receipt: `ci/row36_p3_outcome_artifacts_32675485659/d972_row36_pent_bridge_p3_receipt_v11_20260824.json`
  - 101,121,155 bytes
  - `138f6cc8915fd82acb9348b0149133f676ebd403c446f3387ec3de4f9fb52310`
- manifest: `ci/row36_p3_outcome_artifacts_32675485659/d972_row36_pent_bridge_p3_manifest_v11_20260824.json`
  - 7,783 bytes
  - `a66062c5e96fdcc6f0853cc4b21f355a125defabb3b8b94d57960ab776332820`
- producer run: `32675485659`

No producer source, helper, report, log, Q3/Q4 worker output, transition table, preregistration file, or cross-lane checker artifact was opened or imported. The receipt and manifest were the only producer-stage inputs. I used only my previously frozen independent row36/Jennings contract machinery:

- `crosscheck/check_d972_row36_bridge_contract_v1.py`: 30,290 bytes, `ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b`
- `crosscheck/check_d972_row36_bridge_contract_v2.py`: 14,787 bytes, `e23d78a6d359b6608bcaff563408164976d3f8b45296378e17415c049c0be196`
- `crosscheck/d972_row36_bridge_baseline_v2_20260824.json`: 17,339 bytes, `9d0ad21560b046fd5cd1c9687c8db0904b87683f066c0c15e19ec24d0bfb4051` (self digest `3c941bd7c7e13114cb95320bc3f6e54b7045f36adbfbd45b35c105b9124d95ba`)
- `crosscheck/check_d972_pent_interleave_canary_v1.py`: 50,135 bytes, `1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8`

## 2. Independent reconstruction and full row replay

The independent reconstruction obtained:

- `|G36| = 23,328`, `|PSL(2,8)| = 504`, `|Q3| = 2,187`;
- `|G36 x PSL(2,8) x Q3| = 25,713,241,344`;
- maximal common marked quotient of K1 and Q3: trivial;
- complete joint kernel: 17,496 elements;
- two central lifts `m=0,18`, hence exactly `2 * 17,496 = 34,992` ordered rows.

The globally bound receipt realizes an explicit finite section: 17,496 deterministic, freely reduced signed words, one for every joint-kernel coordinate. The checker evaluated every word independently in all three marked factors. The two lifts gave 34,992 distinct ordered joint coordinates. No archived-word equality or identity-base-lift assumption was imposed.

Full predicate replay matched all 34,992 receipt rows exactly:

| Stage | Count passing |
|---|---:|
| raw | 34,992 |
| unit | 34,992 |
| charming | 108 |
| literal hexagon (3.10) | 36 |
| literal hexagon (3.11) | 6 |
| onto | 6 |

Exact terminal reason counts were:

- `charming_fail`: 34,884
- `hexagon_310_fail`: 72
- `hexagon_311_fail`: 30
- `pass`: 6

The onto calculation was performed for every materialized row. The independently collapsed distinct marked generator-pair counts were `G36=1`, `PSL(2,8)=1`, and `Q3=9`, exactly matching the receipt accounting.

The six survivors, using zero-based full-row indices, are:

`[18, 22, 26, 32823, 32827, 32831]`

All six have literal Dpap identity. The complete row ledger digest is `f6fe5dad4cb40ae8c46ac8709a3413d3c7ec33fd28ab0b34eeb673b618b0dca4`; the survivor-roster digest is `f49c511bbeb33c079809fa87a0d2643b4b9073f7b39e89bad52db0a7e2019c0b`.

## 3. Typed convention, A.18, and Dpap

The replay used one consistent paper/native convention:

- printed paper Dpap factors: `phi12_3_4^-1, phi1_2_34^-1, phi234, phi1_23_4, phi123`;
- native multiplication order: `phi123 * phi1_23_4 * phi234 * phi1_2_34^-1 * phi12_3_4^-1`;
- (3.10): `theta(f) * f`, with `theta(x)=y`, `theta(y)=x`;
- (3.11): `g * tau(g) * tau^2(g)`, with `g=f*y^m`, `tau(x)=y`, `tau(y)=x^-1*y^-1`.

All ten literal printed A.18 relator/coface rows were identities. The old reversed-word mutant was rejected with the exact truth pattern

`[true, true, false, true, true, false, false, false, true, true]`.

For Q3, the checker replayed all 2,187 states, positive/inverse transitions, paper-left/native-right bridge, inverses, and the non-palindromic orientation canary; there were no transition or bridge mismatches.

For Q4, the independent Jennings algebra had filtered dimensions `[1,6,25,90]`. The checker evaluated all 17,496 unique section words in a shared trie and mapped all five coface factors, the literal Dpap product, and the wrong-order mutant into independent equality partitions. Every receipt partition was bijective with the independent partition. Results:

- literal Dpap equality classes: 567;
- multiplicity histogram on the 17,496-word section: 486 classes of size 24 and 81 classes of size 72;
- literal identity words: 72, hence 144 full rows after the two lifts;
- literal identity survivors: all 6;
- literal versus wrong-order mutant differed on 12,960 unique words, hence 25,920 full rows.

This is a same-word, noncommuting wrong-order discriminator; it is not an external fallback mutant.

## 4. Row contract, isolation, and CLAIM-COVER

Every row reduced to the exact frozen row36 key. The frozen isolation/diamond proof inputs were checked for their required declarations:

- `D4_3(PB3)` fully invariant;
- K1 isolated;
- `H3 = K1 intersection D4_3(PB3)`;
- `H3^diamond = H3`, giving the singleton diamond route.

These are paper-proof inputs, not Lean verification.

`CLAIM-COVER-PENT-CANARY-2` passed fail-closed:

- raw = evaluated = expected = 34,992;
- enumeration order was exactly `m=0,18`, then flattened-L lexicographic order, then Hall `(a,b,e,d,h)` lexicographic order;
- no omission and no duplicate;
- all 34,992 rows reduced to the frozen row36 key;
- the claim ledger digest equalled the independently replayed complete-row digest.

All 11 declared destructive controls were rejected. Independent controls also covered omission, duplication, Hall mutation, wrong p=2 common-quotient substitution, row/key shifts, single-representative collapse, missing onto, missing either hexagon, changed signed-word order, changed Dpap order, changed aggregate, early-stop negatives, and forbidden mode/K2/all-prime promotion.

## 5. Determinism and final artifacts

Final checker:

- `crosscheck/check_d972_row36_bridge_p3_outcome_v1.py`
- 61,436 bytes
- SHA-256 `df3d4e1ea003c5912e09cf2c5860de836c4c9d41d2ac9fe49ac7662e239dd680`

Final verdict:

- `crosscheck/verdicts/d972_row36_bridge_crosscheck_p3_outcome_v3_20260824.json`
- 18,684 bytes
- SHA-256 `1edd6e6c35dc75d390ec8b9395efe837c07cf80c2aecfc98ab460da881e35797`
- self digest `c7b7ea0110eb17e7918b3ba450903348e9272e5bb47711e02335d29f12415b01`
- all 22 checks PASS; `first_mismatch = null`.

Two complete runs produced byte-identical verdicts despite different wall-clock durations; runtime is deliberately excluded from the verdict. A bad-bind test substituted the 7,783-byte manifest for the expected 101,121,155-byte receipt: the checker stopped at `BIND_BYTES_MISMATCH` before parsing, returned exit code 1, and emitted no verdict.

Earlier v1/v2 development verdicts are superseded and carry no routing authority. Only the deterministic v3 verdict above is the sealed result.

No Git, GHA dispatch, GAP invocation, or es7ops operation was performed by this checker turn.
