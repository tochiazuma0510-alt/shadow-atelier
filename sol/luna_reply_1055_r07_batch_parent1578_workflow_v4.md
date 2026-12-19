# Task1055 — batch-parent1578 / WF v4 author proposal

F0. STATIC_WORKFLOW_READY。Task1055/1053/1054、1051/1052最終票、返書163 F8.121–122、2189 ack、公開interface-v1/v2を全文読了した。今回はWF作者であり、自案の独立監査済み・司令塔承認済みとはしない。変更はこの新返信と `%TEMP%/shadow-atelier-audit163/task1055/` の新案だけ。Git/network/GHA/credential、Python/GAP/import/AST/compile/source実行なし。PowerShell/.NETで編集・JSON型・全file hash・raw LF領域の照合だけを行った。公開・実行はroot brokerが担当する。

F1. 作者最終の具体的提案。TEMP task1055を基準とする。WFのrepo側pathにはまだ書いていない。

| file | bytes | SHA256 | LF |
|---|---:|---|---:|
| baseline-workflow-v3.yml | 283886 | 6224c2bad40e7a95291b92aa8cb3d5088bc41969287c2262d0c4249058bcab1f | 3601 |
| baseline-driver-v3.py | 238281 | 9246e5c55a3bf5bc0657442d4f6547616e9437644c6ec7b823175f49631608ec | 3346 |
| driver.py | 529340 | 22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae | 5721 |
| .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml | 599085 | e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4 | 5985 |
| inheritance-registry-v4.json | 235914 | 36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867 | 1659 |
| driver-v3-to-v4-full-diff.txt | 463866 | 5a199d7468c9dddc0611af5aa2ef45651829932e1023ee8a565509723b9a3e63 | 5363 |
| final-envelope-static-metadata.json | 12385 | 3dcc60a1f222383361e467c5b3e02dbe2ed19ad88abdc34ee457b11e216d08f4 | 151 |
| current-transition-summary.json | 7031 | eaf1de016993ca68fba7dcc4b3c3d229e6fe64564271a62aba3f0e0e6c7bf6db | 106 |

F2. WF/driver/registryはASCII・UTF8 LF・CR0/BOMなし・末尾LF・行末空白0。全WFからraw dedentしたdriverは別file全529340 bytesと一致し、新registry235914 bytesはbr literalに全原文一致で入る。旧WF全文の既読を基点に、新block・全差分・全接続・最終tailを作者静読した。最終結合の通常本文をregistry/pin・先頭comment・DRAFT停止行だけ逆置換すると、rootと作者が既読の293429 B / 64431dbc38541432cdd095f24b9e91fc190e8b8584db329a7d5f435adb67f4adへ全raw一致する。差分はfc /N /LB10000で最後まで保存しResync Failedなし。新source未確定literalやDRAFT停止は残さない。

F3. 実source固定はP v4=284974 B / 3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36 / LF4426、C v4=261170 B / a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633 / LF3724。rootが両作者freezeと全差分読了を配達した後、TEMP実fileを再hashして登録した。保持P9/C10 Python＋raw3の22実pinは全一致、P_DEPS/C_DEPS/DATA三表は旧driverからraw不変、旧109環境字段も同値、新親の8字段だけ追加。全実行closureは新2＋保持19＝21 Pythonとraw3で、歴史6sourceは別の非実行資料である。

F4. 登録はv4外側schema/二source basename/WF path、marker `[r07-fixed-lambda-cycle-batch-v4-run]`、branch `refs/heads/sol/r07-explicit-lift-20260825`。旧15 role/orderとartifact tuple、64/1450/8155の旧anchorを保ち、最後にbatch-parentを追加する。通常CLIは `--batch-parent-root` を含む全16root、plain acceptanceはschema/parents/anchor/batch_anchor/code/runtime/registrationの7key。新batch_anchorの128/1578/8283を旧completed_steps64へ置換しない。k128/一batch/refill=false、全54433 chord＋2aux/全8059/四character/source範囲を保持する。

F5. 新親の実登録はrun34023589045/1、head794c5e9f883cb5ff21b2ee087c1d4baa84ac6760、WF351445840/v3 path、artifact9987222571、ZIP369233546 B / 781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e。APIのrun/attempt/head/branch/repository/workflow/conclusion、artifact ID/name/digest/expiryを全ZIP実bytes/SHA・safe extraction・全EOFへ結ぶ。原source receiptのP3=209926/a286dca4…、C3=178914/1aebf6e4…、旧WF283886/6224c2ba…と旧driver238281/9246e5c5…は新v4へ改名しない。

F6. 全16親の相互参照と全inventoryを認証し、新親は元15portable parents/旧anchor、全source24/実runtime、成功全128 C、128候補/128行/768 phase/772 checkpoint/1通常invocationへ結ぶ。checkpoint担当は全実file pin・sequence集合・root identityのjoinであり、詳細prefixの再構成や算術再演をWFへ移していない。原invocationのoutput相対file名、plain target JSON hashとpacked target hash、六phaseのraw/source/primal/p1/B/reduction順（前五つはe配下）を保存実形状へ結ぶ。元全11437 files/1267599138 B・復元後3475dirs、file array SHA115c912a735b18f483bf85cdfe5fce5cb591b87816f12529e25be18117ba4598とdir array SHAb34abb0e22435e2328b6f9b892f8a652aab6f50d640644e1ed09c0f1852072f2をWF実scanで照合する。

F7. 36空directoryの復元は既知の輸送差だけ。固定run receipt39614/e8edc336…と元envelope inventory2091680/588d2ff5…のself-exclusion2fileを閉じ、全11437 fileを作成前に照合する。内側fixture ZIP4278300/3cafe814…の全6881entry（4600files/2281dirs）をstream EOF/CRC/全SHA/型/重複/大小文字衝突まで再読し、元REPORT inventoryへの投影・同一の三枚のfixture inventory・元pre-P controlsへ結ぶ。32件はP registrationのhost0/1 parents＋各15role、残4件はZIP三陰性の空抽出rootとmetadata-fixture/empty。全pathのcontainment/不存在/親順を前検査し、計画をREPORTへ保存後、1件ずつos.mkdirと即時実在を記録する。全3475dir/全fileを再scanし、任意の欠品補完やfile変更は行わない。

F8. 復元途中停止の保存も独立に扱う。batch-parent-transport-beforeは作成前3439dirsの全file inventory、restoration-planと各作成receipt、結果の部分created列を残す。alwaysは全元fileと全ZIPの不変を再照合し、dir追加は登録集合に限る。部分保全の成立を16件のaccepted baseline/全36復元/完成親へ昇格させない。取得直後・P後C前・全終了時の16親/全code/raw/driver/WF/registry/history/受付票、全REPORT、hidden/pending診断、各fixture subtreeと全dir ZIPの保存接続を維持した。

F9. 実行順はsource/raw先保存→source/runtime/AST・LF入場（GHAのみ）→二静的資料票/全歴史source保存→16親live入場/新親復元→旧64＋新128受領→metadata16→新P/C各三群→fresh P一回→P後C前全baseline→形成状態ならC全prefix一回→always fixture全entry ZIP/全保存→final join→候補/always診断upload。P5400/C10800秒、outer6000/11400、7168MiB、selftest300/outer360、job330分を保持する。外側exit/elapsed/RSS/I/O、開始終了と全argv/launch/source bindingは既存の別票へ残す。UNKNOWN_RESOURCEのexit3/診断と未形成/C未開始を保存し、完成candidateには実completed terminal＋本C全PASSを要求する。新実行回数・実時間はまだ未観測である。

F10. 2189の二literal群に、root採用済み第三群batch-parent1578-admission-and-projectionを別登録した。P[30,10,6]/C[28,9,6]、metadata回帰16。第三群の射程は親型/投影/plain-vs-packed target hashであり、旧二群の30/10・28/9を置き換えない。旧数学suiteの追加再走はない。各新selftestの実status/群名/件数/false assurance/外側receipt、全fixture subtree前/P後C前/C後比較と内側ZIP全entry再読を要求する。両完成rootが揃わないpartial archive PASSではcandidateを許さない。F-k64-1は新P/Cの両実selftestをまだ観測していないのでOPEN。

F11. parent-intake.jsonはowner/startより前の独立受領票として公開exact fieldsを照合し、start/Cにその全file hashを結ぶ。全1578 physical rowの零span、previous/current target各pairing1はP/C自系の実測票へ接続する。225-item祖先は旧97＋受理128を全保持し、新accepted rowだけ後ろへ追加する。original rho2直接読取false、DERIVEDの上流64とaccepted-parent128を別字段で保つ。旧ROOT_ORIGINS_ZERO/A0/grade2 MEMBER/NONMEMBER/Lean verifiedは新規に主張しない。

F12. 条件付きfirst-independentは新selectionと実first reductionの非零scalar/raw pairing/親零span/DERIVED1へ結ぶ。候補なしはNOT_APPLICABLE、前停止はNOT_OBSERVED/診断null、完成firstがある場合だけ実outcome一致を要求する。残127候補の独立率やaccepted128を仮定しない。旧36274/70/125と新failed/first/edgeは別state/lambda/selection/親tupleを明示し、failure集合単調性false・反復数/速度予測なし。新selection lambda1578のoracleと新final lambdaの未計算oracle=nullは別であり、final run receiptにも分離を記録する。

F13. 新registryは旧6source/60 raw LF領域（9不変/2literal/9変更）を76867 B / 9fe3d9cf1449c3535618a8c7618c6ab6e5fa4426f0f902c419fbbf91ad873b38の固定原文として保持し、audit-historical-region-registry.jsonへ保存する。その歴史60を新source変更のPASSへ流用しない。現在transitionはP3→P4とC3→C4の四sourceを全EOFまでraw LF分割し、各側のregionを一度だけ分類、全連結が元全raw bytesへ一致する。全新関数/変更本文は次表に含まれ、current_run_call_coverageはNOT_MEASURED。

| transition | baseline/current regions | raw不変 | raw変更 | current追加 | baseline削除 |
|---|---:|---:|---:|---:|---:|
| P3→P4 | 122 / 136 | 104 | 18 | 14 | 0 |
| C3→C4 | 96 / 117 | 79 | 17 | 21 | 0 |

全471 raw region（baseline/current合計）と253比較のsymbol/ordinal/line_first/line_last/bytes/SHA/classificationを明示した。MODULE_PREFIX・全top-level def/class間の空行も同じ全EOF分割に含むため、新globalも漏れない。REGISTERED_CHANGED_RAW_BYTESは作者による観測分類であり、旧60や自分のWFの独立監査済みを意味しない。全P/C算術adapterの別監査はrootが担当する。省スペースの可読JSONへの整形前後は全typed JSONが同じで、データの切捨てはない。

F14. 旧loader P4名/C4名は八つとも実旧新raw同一。P順はauthenticate_anchor_metadata/accepted_oracle_top_metadata/parent_row_sources/thin_anchor、C順はanchor_metadata/base_pivot_metadata/ThinAnchor/restore_physical_anchor。root公開baseline45388/109ed508…とのline/offset/bytes/SHAを別に照合し、metadata入口の実call文脈も記帳した。Pは旧continuation/anchorでthin_anchorを終えた後にpromote、Cは旧restore後に別promote、ThinAnchorの新利用だけは明示された1578投影を渡す。old64を新128へ改名しない。旧8範囲のraw一致だけでwrapper/roots/globalの意味を自動承認しない。

F15. 公開loader certificateのexact itemはname/baseline/current/byte_identical、rangeはfile/offset/bytes/sha256。baselineはbatch-parent相対のcheckout-sources/search/*v3.py、currentはcheckout相対のsearch/*v4.py。新registryの八raw領域からWF自身が同型へ射影し、P parent-intakeとC checker_old_loader_regionsへ結ぶ。共通4算術raw範囲は保持19実行closureの全file pinへ再結合する。historical6 sourceは非実行のaudit-history-sourcesへ全保存、二資料票/全五execution開始終了/中間/always/finalへregistryと原文hashを結ぶ。共有two kernelsのCURRENT_RUN call coverage NOT_MEASURED / third independent falseを維持する。

F16. 作者最終static metadataは、全source pin、全EOF partition、旧8raw、旧109環境字段、旧closure三表、全埋込み/dedent、最終宣言差分の全raw逆置換を閉じた。新P/C自身・新WF・自己試験・数値payloadはローカルで実行していない。現在の最終提案に未確定pinや未接続blockはない。root全静読・別WF契約読取・具体的WFの司令塔承認を経てexactpathで公開する段階であり、本便だけではその承認や新GHA成功を主張しない。新run ID/commit SHAはまだ存在しないため記入しない。

AUDIT_1055_VERDICT: STATIC_WORKFLOW_READY
