# Luna Reply1054 — 新lambda1578・一batch128・独立C v4実装案

## F1. 完成範囲と凍結

Task1054（3705 B / `5bb43b2414d81aa8797a25951f72fe99e2e78adb127c42ad78d2162693d072e9`）・Task1053（6239 B / `c14dc62f22b7fabca5c0edf7ea8330d4b4962ca74af02a4863865eb68ed4b625`）、1051 F1–F9、1052最終票、返書163 F8.121–122、2189 ackを全文読了した。指定TEMPに完全sourceを保存した。repositoryのsource/WF/旧票/親artifactには書き込んでいない。
以下は静的実装票である。Python/import/AST/compile/数学/source実行・GHA・network・Git・credential操作・新agent起動は0。Pの新算術本文・私的作者票は読んでいない。

| 凍結物 | bytes | SHA256 |
| --- | ---: | --- |
| `%TEMP%/shadow-atelier-audit163/task1054/search/check_d972_r07_fixed_lambda_cycle_batch_v4.py` | 261170 | `a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633` |
| 元公開C3 `search/check_d972_r07_fixed_lambda_cycle_batch_v3.py` | 178914 | `1aebf6e47807466ec56426a55e34d0c7f622a5896c40184540e4d153060946d7` |
| 1051 fixture込み基点 `%TEMP%/shadow-atelier-audit163/task1051-C-50bd49942a12-root-snapshot.py` | 189505 | `50bd49942a12ddb050a4d59c922fb22f725cbf16a84a4f97468e108654ea23b9` |
| 同task1054 `static-preservation-v1.json` | 9664 | `020a3a00842618fa28cdfa987d9d1c0859db65aefc4bf69243af8f8368956dba` |
| 同task1054 `source-v4-versus1051.diff.txt` | 389271 | `90ced6e8ec5dd76b1e36fd5784caa570794a919e61748dbb81fed6039c66e159` |

新sourceはLF3724/CR0/BOMなし/ASCII/末尾LF/行末空白0。最後の変更は冒頭docstring三行の8 B増だけで、選定lambdaを受理batch最終separatorと正しく記した。

## F2. 公開ABIと実受理親

公開metadataだけの `%TEMP%/shadow-atelier-audit163/task1053/interface-v1.md`（13530 / `10061db5daa3dc5d8f6026e66036fdf1661f49803d484ab5969ed6d5358f08af`）、v2（4617 / `b93f1a61d93059e413ce722a9d5e87179da4a7901c8ee5bba0bef5f6062f0656`）、v3（2122 / `5ea88cff048cd813836c9acc40ba1284521dfc25232c4f71b7945f1ae8a77ca1`）を全文読了し、root採用の型へ接続した。
新wireは `d972.r07.fixed-lambda-cycle-batch.v4`。元15role順＋末尾batch-parent、exact7キーacceptance、旧64/rank1450/gen8155のanchorを残しbatch_anchorを別記する。親内v3 schemaと現v4を識別する。batch128/max_batches1/refill=false、P5400/C10800秒・7168 MiBを保持する。
実親はrun `34023589045/1`、head `794c5e9f883cb5ff21b2ee087c1d4baa84ac6760`、workflow `.github/workflows/d972-r07-fixed-lambda-cycle-batch-v3.yml`、artifact `9987222571` / `d972-r07-fixed-lambda-cycle-batch-v3-candidate-34023589045-1`。ZIP369233546 B / `781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e`、repository_id1312092366、conclusion successを固定する。
親whole inventoryは11437 files/1267599138 B/3475 dirs。全file descriptor配列canonical SHA `115c912a735b18f483bf85cdfe5fce5cb591b87816f12529e25be18117ba4598`、全directory配列SHA `b34abb0e22435e2328b6f9b892f8a652aab6f50d640644e1ed09c0f1852072f2`。登録empty dirを復元した実rootへ、通常PinnedTreeの全name/全bytes/hash/EOFと厳密int型を結ぶ。新wrapperでの復元と実走はroot担当。
受理値は128採用/0従属/1578行/gen8283/225祖先、state `e793896e585bd0e540e25770359e8d36d1a84d69c012d88615e5ecffc02dfba9`。実旧oracleは36274/70/125。これらは新lambdaの結果予測ではない。次表は実親から独立metadata照合した全35固定entryで、全inventory認証に加えて各entryの内容へ到達させる。

| 親root相対file | bytes | SHA256 |
| --- | ---: | --- |
| `acceptance.json` | 1494872 | `7e8e7dd10f5909708588ad1d45d6538adeebe2c43e430b54de62daf60b38d241` |
| `arithmetic-selftest-inheritance.json` | 37593 | `30646de054521f9f3bea571e1d9f331facfb97418d545089153cac65174164f5` |
| `audit-materials-after.json` | 2302 | `e0225549cc8b2def36d33775d93bd3186667616669dce2072d7c44c044c2a97e` |
| `audit-materials-before.json` | 2361 | `7215075359fa2ccba607ef8fb387a2c3697387764920eace434f7b48b617c5f2` |
| `audit-region-registry.json` | 76867 | `9fe3d9cf1449c3535618a8c7618c6ab6e5fa4426f0f902c419fbbf91ad873b38` |
| `checker-exit-code.txt` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `checker-result.json` | 11956 | `5fcb1f9a8a568cf10df660be339763e6e7619bd73bf5932e286796204cf4020b` |
| `checker-stdout.json` | 11956 | `5fcb1f9a8a568cf10df660be339763e6e7619bd73bf5932e286796204cf4020b` |
| `output/final/lambda.bin` | 12096 | `6a0fe9368f2ec7f28c4d8076e7d3184fb57322b9d0905a8e7c3c26b467bcee4e` |
| `output/final/manifest.json` | 1808 | `7cc780041a7cbb605fa6192e9b75f66ae61a30961759006ff8288e808600fbbf` |
| `output/final/separator.json` | 118079 | `751a631bc4e6a87c4f5eb0e2a39b25a017e8d663bcf1f57941af71e453e8c636` |
| `output/final/target-remainder.bin` | 12096 | `7868b7806a0dc41c2bda8a1c4c6a10d1cfa2c2e6968aadf561e93820f12053e1` |
| `output/fixed/manifest.json` | 2903 | `ba4d2d96b562abc1c460a95e562eb88069837cf102874a6cb99bcefe27c42304` |
| `output/HEAD` | 1140 | `bf476e1d9e7db9050cec9623d5b94a36a2361331cc1d96b2756085f1bc516b11` |
| `output/inputs/code-after.json` | 3649 | `b6fa71047a102c20c740299a4ae81b6ba1958374c20ab05578d03fe4f10832bb` |
| `output/inputs/code-before.json` | 3649 | `b6fa71047a102c20c740299a4ae81b6ba1958374c20ab05578d03fe4f10832bb` |
| `output/inputs/parents-after.json` | 1481643 | `1bfe8ca90aa5a66c067c3673039de28f0eae77590313335a113297b019685888` |
| `output/inputs/parents-before.json` | 1481643 | `1bfe8ca90aa5a66c067c3673039de28f0eae77590313335a113297b019685888` |
| `output/owner.json` | 1052 | `5ad7c112b41fa544bd3dad1670f29b896fad96cbe916d420659f055bfe90dde0` |
| `output/parent-layout.json` | 1494007 | `1d3cd09f41dd909558f161deb645e6b02b5c3b139b3972119f632788d4bbf623` |
| `output/progress/HEAD` | 836 | `fe217646cede0ad773a681d4b22e07596a313f0b6387c6edf604e7ea9da975d6` |
| `output/result.json` | 206763 | `5c05826c01d7cbca003a66cafde7430fcc7b997876afe2aaf449235d498dc18f` |
| `output/selection/selection.json` | 30897 | `2edde15e8e3a9d0098dd492e6b20037dd4b2679998444ae0a054c2a1d22aaaad` |
| `output/selection/start.json` | 998 | `c689c03bce75e64cd877b01e72e219231058ec3431770cc40834aa85986fbae4` |
| `output/source.json` | 4131 | `c939be008d2bb3e900e28814a39da6c0a10eb06502576b55e2304e31b8f80943` |
| `output/start.json` | 42195 | `1047b403f5086880927af566b038db3cbee6a87fcc51671527afbf44b36edebd` |
| `preservation-result.json` | 998292 | `125b99c98ff6c2a86b90c0c9da3922dbef70612d4b2897df83f868e1c71feaf6` |
| `producer-exit-code.txt` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `producer-stdout.json` | 206763 | `5c05826c01d7cbca003a66cafde7430fcc7b997876afe2aaf449235d498dc18f` |
| `run-receipt.json` | 39614 | `e8edc336d16cc4a030b4726aea992f3e1e1633af11635911bdb9dc0cbc1839ca` |
| `runtime-observation.json` | 425 | `c9e6c9f27be59d8584f4964bb11ba754b1e51e516843cc694702ae6158462c1f` |
| `shared-tcb.json` | 12201 | `7c304d97f64715a941f9ef142fe5fa23d8839fdd4879c2751fee7caa5ea6983b` |
| `source-after.json` | 3952 | `1084d2bcfdb55a0c99fcb3b8d31339732de5d3ad7f8e72042061858cf67db5f9` |
| `source-before.json` | 7992 | `1a07b5dc164f88a27479b1c6b7c19c5a24e73581cbd0e670c1104f3166255a80` |
| `source-receipt.json` | 8389 | `2ae22308782ec28c9b2791cb0094ad87a22f2a65d9b2fd46034a167c8b7502d3` |

## F3. 独立adapterの呼出鎖と境界

通常 `AcceptedInputs` → 元anchor_metadata → 新authenticate_batch_parent_metadata（L1149）で全16親/35entry/旧15親portable投影/旧P3-C3と現P4-C4/全source24・runtime・owner/source/start・実P-C成功・全保全票を結ぶ。AcceptedInputs内の旧method本文はraw不変。
`check_actual`（L2849）→ 旧restore_physical_anchor → 別promote_batch_parent（L1631）。旧1450行/97祖先を保ち、新authenticate_saved_batch_rows（L1314）が受理済み128行の4file・各candidate・六相・全係数列（零を含む）・順序literal・plain target JSON全SHAとpacked remainder SHA・rolling instruction・225祖先全列を独立に結ぶ。旧raw/E/reduction solveは呼ばない。
新authenticate_saved_batch_progress（L1537）はcheckpoint全sequence0..771と実invocation一本の全file/seal・host再構成・portable受付hash・HEADを照合する。772 checkpointは「初期0＋selection3＋候補768」。phase時計772件の「selection3＋候補768＋final1」と対応が違う。finalをcheckpoint772に数え足さない。
新ThinAnchorの内部currentは保存batch HEADの偽装ではなく、明示投影でcompleted_steps=upstream64とする。別accepted_parent_batch_rows=128、新private processed/accepted/dependentは0。previous_targetは直前batch STARTのtarget `3bba0da3f619eab5f78e715beabd22d9c7975b36f72d28ee8d7528d9d0f4648a`であり、元continuation1386-startとは区別する。
`root_records`（L1768）で保持ThinAnchor.measure_selectionを新lambdaへ実行する設計。全1578 normalized packed行の三角性/直接dot零、previous/current target各1、target全pivot零を測り、保存final separatorの同対象五key直接pairingへ一致させる。これは新lambdaの通常計算であり、旧128候補の再消去ではない。
測定→parent_intake_record（L1650）→owner/start。parent-intakeはowner/startを参照せずseal循環なし。RootRecords/通常root roster/atomic pending登録/全file比較/前後保全へ接続した。新start七字段、selection-start/final/HEAD/resultの親128字段、DERIVEDの225旧項prefix＋新採用行だけを保持する。新row_sourcesの親128行はparent-row/role=batch-parent/offset0/12096 B、現行はbatch-row/local0/global1578から。
その後は保持replay_selectionのfresh section/cochain/全54433 chord＋2aux/四character・8059 P1、候補固有raw/source/primal/P1/四B/physicalを通常実行し全payloadを比較する。旧lambdaのoracle値を流用しない。public physical HEADは完成finalizerだけ、途中progress/HEADと一段先durable tailは別型のまま。

## F4. 保持raw・全差分・TCB

C-only `checker_old_loader_regions` の順を次表で確定。item={name,baseline,current,byte_identical}、range={file,offset,bytes,sha256}。offsetは0-based raw UTF8 byte。runtime baseline.fileはbatch-parent内 `checkout-sources/search/check_d972_r07_fixed_lambda_cycle_batch_v3.py`、current.fileはcheckout内 `search/check_d972_r07_fixed_lambda_cycle_batch_v4.py`。全file pinも別途認証する。

| name | 旧offset → 新offset | 同一bytes | 同一SHA256 |
| --- | ---: | ---: | --- |
| anchor_metadata | 32215 → 37137 | 2463 | `ab20e3cbf8f0b0d72a4ffdff93ea09ca71e9b50eec7b5ce3ac9a7aa22d70656e` |
| base_pivot_metadata | 39843 → 44765 | 2403 | `5be807b3382c0c938dc16ac5af4906b85f507e8f16b6844004aceebccc6ec1d7` |
| ThinAnchor | 42246 → 47168 | 3516 | `f4fe4ef5620b7a4e5256d70e15a1c3b4139827d6b6a717ec3e23a02e6ad6e1a9` |
| restore_physical_anchor | 46344 → 51266 | 14011 | `3178867cb0c359149db73088e11bdee4b19b2e1c0acb9914ee4860044c72a231` |

anchor_metadataは4-space defから次同indent defまで、他三範囲はcolumn-zero def/classから次column-zero def/classまで、間の空行も含めて全raw一致を静的確認した。Pの公開四範囲は通常GHAにおけるraw hash/bytes比較だけでparent-intakeへ記帳し、P算術をimport/共有しない。
1051込み基点の全96 top-level text区間のうち81は全raw不変、新規20区間。変更15区間はcheck_acceptance_header/AcceptedInputs/RootRecords/root_records/compare_root_records/final_rho2/compare_final/compare_producer_result/compare_diagnostic/registered_basenames/checker_receipt_template/check_actual/k128_registration_canary/selftest/main。加えて冒頭説明・v4登録・第16親tuple/35pin定数を変更した。追加範囲・全保持比較はF1の静的記録と全文diffに保存した（Python ASTによる分類ではない）。
計算核select_all_residuals、BatchReductionState（reduce/advance/finish_arithmeticを含む）、replay_selection/replay_candidate、reduction_payloads、complete_reduction_coefficients/literal_signs、候補/row publication、checkpoint/ProgressAudit、1051 DEPENDENT実fixtureは全raw不変。final_rho2/compare_finalの変更は親128のprovenance字段だけ。
直接保持importは continuation checker v2（129557 / `e985b4ca3922fc4f89fe7c313d969bf4dd2b525fb92b4ee3ce3920888e6821e3`）。C.O/E/LEGACY/BASE/REFINEとC.FixedBundle等の既存closure C10、P metadata closure9、raw3、現P/C2本の全24pinをsource定数/受付へ保持する。新adapterの独立実装は、旧envelope/transport/PSL/B等の共有TCBの独立性を新たに証明する意味ではない。普通27/固定tau・全fit、P1のfresh-copy/ordered mod54、四B合算の自系保持経路を使う。

## F5. 観測とtyped非完了

batch_observation（L2562）は独立比較済みfileから期待値を作る。old/currentのartifact/state/lambda/full selection SHAを別々に固定。selectionは実HEAD sequence>=3、第一候補は>=9で初めてOBSERVED。直後durable phaseは含めず、履歴診断は参照checkpointを使う。intake前で親条件nullの診断は、既存HEADがあっても観測だけ完全NOT_OBSERVEDを保ち、元checkpoint/invocation/count認証を弱めない。
候補ゼロはNOT_APPLICABLE。初回処理未到達はNOT_OBSERVED。観測済み初回は親span零/DERIVED1/実raw非零pairing=選定scalarと実outcomeを結び、通常completionは不一致を拒否する。FAIL診断は不一致を正直に記録できる型とし、候補存在・全128独立・失敗集合単調性・次独立率をgate/予測へ加えない。final後のnew_lambda_oracle=nullは、その別のfinal lambdaのoracle未計算を意味する。
C-result追加はanchor_accepted_parent_batch_rows/parent_intake_sha256/batch_observation/checker_old_loader_regionsの四字段。入場未到達はnull。完成済みreadonly再受付では旧producer result/invocation bytesを変更せず、今回Cの保全票を別記する。UNKNOWN_RESOURCE/REJECTEDは非candidate/partial、全比較完了flagを落とす。

## F6. 未実行自己試験と再現入口

新selftestは順にk128-version-registration-and-types[28]、k128-full-roster-cutoff-and-restoration[9]、batch-parent1578-admission-and-projection[6]。旧二群の拒否列・1051の実DEPENDENT陽性（independent→dependent→independent）とresealed outcome陰性を保持する。同fixture設計作者のP/Cという限界、先行五E相がsyntheticである範囲も維持。これをfull1578/全原始算術の自己試験とはしない。
第三群は各通常helperで正対照を一度受理した後、一字段だけ変異させ、次の正確なValueError（prefix `cycle_batch:`）を要求する。全positive/negative JSON・fixture directory・case-ledger・直後不変確認を保存する。別例外では合格件数へ入れない。

| literal rejected case | 意図したlabel |
| --- | --- |
| old-six-key-acceptance | acceptance_exact_seven_plain_keys |
| missing-batch-parent-role | batch_parent_exact_sixteen_role_order |
| float-accepted-parent-row-count | batch_parent_ordinary_count:accepted_new_rows |
| saved-v3-head-renamed-v4 | batch_parent_saved_v3_HEAD_schema |
| upstream-projection-uses-parent-row-count | batch_parent_internal_projection_keeps_upstream64 |
| packed-remainder-as-plain-target-hash | batch_target_plain_JSON_hash |

第三群は保存metadata/header/内部投影/plain-target hashだけのfixture。普通intと等値float、旧v3 HEADと新v4、upstream64と親128、plain JSON SHAとpacked remainder SHAを区別する。新runtime/全三群とも未実行。公開old_success_suites=0とfalse assuranceを維持する。
rootによる昇格後のselftest入口: `python -B search/check_d972_r07_fixed_lambda_cycle_batch_v4.py --selftest --selftest-root <fresh_REPORT/selftest-fixtures/C> --max-seconds 300 --max-memory-mib 7168`。
本番は同Cに元15roleの登録CLI（block-rootは4回）＋`--batch-parent-root <registered_actual_parent>`、`--acceptance <v4_acceptance.json> --candidate-root <new_output> --output <separate_checker-result.json> --max-seconds 10800 --max-memory-mib 7168 --producer-max-seconds 5400 --producer-max-memory-mib 7168`。新input/outputの全before/after/EOFを閉じ、producer treeへ書き込まない。正常比較exit0、資源停止exit3、不正exit1。GHA実行はrootのみ。

## F7. 静的判定

新sourceは完全接続済み、rootの全保存差分読了を受領し、自己の全保持/変更範囲を静的照合した。source/WFの公刊・実自己試験・新lambda1578 oracle・新batch結果・新CV9は未実施である。既知親は2187限定8条/2189受領閉鎖のまま、grade2_member/grade2_nonmemberはNOT_DECIDED、full_A0=false、Lean verified=falseを維持する。新candidate数・新採用数・新rank・新terminalを補完していない。

AUDIT_1054_VERDICT: STATIC_IMPLEMENTATION_READY
