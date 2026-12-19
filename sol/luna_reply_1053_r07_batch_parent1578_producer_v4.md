# Luna返信1053 — 新lambda1578・一batch128 P v4静的実装案

## F1. 受領・許可範囲・結論
Task1053全文、1051最終F1–F9、1052最終票、返書163 F8.121–122、2189 ackを全文読了した。最新対話帳T68–T70も読んだ。研究者「進めて」とrootの裁定2189後の委嘱に従い、指定TEMP内の新P v4完全案・静的差分・公開ABIと本返信だけを作成した。旧P3、1051案、1048受領器/票、旧source/WF/artifactは不変。
作者自己静読では、今回必要な通常入口・親metadata・追加128行・観測・保存・診断・既完readonly・新第三群・CLIの未接続箇所は0。結論はSTATIC_IMPLEMENTATION_READYであり、新P/Cの実PASS、新lambdaのoracle結果、新rankを報告する票ではない。Python/import/AST/compile/source/GAP/数学実行、network/Git/GHA/credential、新agent起動は行っていない。PowerShell/.NETによるraw編集/hash/本文差分・既存JSON metadata読取だけである。

## F2. 凍結元と完成P案
基準P3 `search/d972_r07_fixed_lambda_cycle_batch_v3.py` は209926 B / SHA256 `a286dca4a2d94273d2496e16317579be06173e0e4802471b2840dc4263e5a3e8`。1051実DEPENDENT fixture案は220063 B / `c5a8857ec48aec9d31117ab0762f90f41c3d1bb0f9184ef6dcb54b96e40fc3c0`を基点とした。
完成案は `%TEMP%/shadow-atelier-audit163/task1053/search/d972_r07_fixed_lambda_cycle_batch_v4.py`、284974 B / SHA256 `3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36`、LF4426/CR0/BOMなし/最終LF。SCHEMAは`d972.r07.fixed-lambda-cycle-batch.v4`、C basenameと登録WFもv4。元15role順を保ち、16番目にbatch-parentを加えた。
全差分 `task1053/producer-full-diff.txt` は206076 B / `51b431d40f294402dd854c0c2ff12c4ffbd73464cbc8cde4f0fd51eae5f1af42`。基準P3からの14個のゼロcontext hunkであり、全変更前後の本文を含む。未変更raw区間と各hunkを順に適用し、新source全bytesへ復元一致した。差分作成・照合は静的文字列処理で、ASTではない。

## F3. 実親を固定した入場
第16親は受領閉鎖済みrun34023589045/1、head `794c5e9f883cb5ff21b2ee087c1d4baa84ac6760`、artifact9987222571、name `d972-r07-fixed-lambda-cycle-batch-v3-candidate-34023589045-1`、369233546 B / ZIP SHA256 `781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e`、repository_id1312092366、旧WF `.github/workflows/d972-r07-fixed-lambda-cycle-batch-v3.yml`、conclusion success。
root正式全metadata PASSは749800 B / `29bf1698a2eec8ec303db4c19bc9d438658f09d36ee28f9e907b951a1155541e`。本便はその新親を消費する設計であり、その受領器を再実行していない。受領後の実親11437 file/3475 dir/1267599138 B、canonical file一覧SHA `115c912a735b18f483bf85cdfe5fce5cb591b87816f12529e25be18117ba4598`、dir一覧SHA `b34abb0e22435e2328b6f9b892f8a652aab6f50d640644e1ed09c0f1852072f2`も通常入場へ固定した。root独立再集計票726 B / `04aeed42d86ed051425206406141b9ee39af0075fde18895463b685ae281fdc9`と一致する。この一覧再集計は保存pinと実names/dirsの照合で、ここで全内容を再hashしたとの主張ではない。通常Pは全16入力の全実file内容hash/dir EOFを再計算する。
accepted HEAD/result/checker/owner/source/start/parent-layout/fixed/selection-start/selection/final/separator/packed target/packed lambda/progress/run/source-receiptの17命名descriptorを含む、23個の観測済みentry pinをsourceへ直接固定した。残り全entryもwhole inventory hashへ結ぶ。`registered-batch-parent-pins.json` は5646 B / `113578c658af84df01a43bbe8914476a2586fc5524078b105b40a0dc6993df95`。

## F4. 共通公開ABI
公開表はtask1053内の `interface-v1.md` 13530 B / `10061db5daa3dc5d8f6026e66036fdf1661f49803d484ab5969ed6d5358f08af`、`interface-v2.md` 4617 B / `b93f1a61d93059e413ce722a9d5e87179da4a7901c8ee5bba0bef5f6062f0656`、`interface-v3.md` 2122 B / `5ea88cff048cd813836c9acc40ba1284521dfc25232c4f71b7945f1ae8a77ca1`。rootは三票全文を読み採用済み。C作者へはこのmetadata契約だけを送った。
acceptanceはexact7キー `schema/parents/anchor/batch_anchor/code/runtime/registration`。旧anchorは64/1450/8155のまま、新batch_anchorは別33キーplain objectで実1578/8283を表す。host pathはportableから除き、旧15親・旧anchor・runtimeをaccepted batch-parent-layoutの射影へcanonical全一致させる。旧P3/C3と新P4/C4のsource identityを混同せず、保持P9/C10/raw3と全文runtimeだけを共通来歴として結ぶ。
新`parent-intake.json`はowner/startより先に作り、自己参照を持たない。旧4raw区間、17親receipt、97+128=225祖先、直接pairingとmetadataチェック件数へ束縛する。新startの旧anchor SHA字段は旧64親を名指したまま、accepted_batch_*、parent_intake_sha256、accepted_parent_batch_rows128、accepted_parent_target_derivations225を追加。selection-start/final/HEAD/resultのanchor_accepted_parent_batch_rows128はupstream64や今回processed0と別字段である。
現親の保存stateは`e793896e585bd0e540e25770359e8d36d1a84d69c012d88615e5ecffc02dfba9`、targetは`7868b7806a0dc41c2bda8a1c4c6a10d1cfa2c2e6968aadf561e93820f12053e1`、lambdaは`6a0fe9368f2ec7f28c4d8076e7d3184fb57322b9d0905a8e7c3c26b467bcee4e`。今回previous_targetは直前batch startの1450 target `3bba0da3f619eab5f78e715beabd22d9c7975b36f72d28ee8d7528d9d0f4648a`であり、元continuationの1386 start targetではない。

## F5. 旧loaderのraw保持と追加adapter
旧4関数のraw範囲は、column-zero defから次のcolumn-zero def直前まで空行込みで比較した。現在offsetはbyte単位。境界と全SHAは次のとおり。

|関数|旧offset / 新offset|bytes|SHA256|
|---|---:|---:|---|
|authenticate_anchor_metadata|49911 / 59588|6289|2d45494a3dbc6064b2ea08f39fba6e5288ba539e36eeeef893b427d0efca0b55|
|accepted_oracle_top_metadata|59200 / 105454|1920|47077c84812c4caf7cb782e12a43c4ee0e61126111e84fdf4b57e7339b96f610|
|parent_row_sources|61120 / 107374|2180|683367b46c3ffd5b586204e95562190fe42146a0542f8bacb3406125a616e4fa|
|thin_anchor|63300 / 109554|5144|2b2e5b425efdb999c47339888caad3c76313dcb83baaeefb9ff332b1f2aaf571|

新`authenticate_batch_parent`は旧1450入場後に別呼出しする。accepted v3 schemaを明示し、全128候補の6相/128行の4file EOF/普通整数型/physical instruction/零係数を含むtarget factor/rolling chain/plain targetとpacked targetの別hash/97+128のDERIVED配列を認証する。全772 checkpointは保存sequence0–771・その時点の候補相/件数/rolling state/targetへ照合し、実1 invocationと最終progress/HEAD/resultを結ぶ。旧treeの36274/70/125も保存failed配列・同selectionへ結び、旧24source/raw全copyと実run/runtimeを照合する。
`thin_anchor`へ渡す旧anchor_objects/14親argsと旧module globalsは変更しない。同関数で旧1450を構成後、新`promote_batch_anchor`が戻りstateの可変配列を別copyし、受理済み128 normalized rowを挿入順に足す。旧`l.attach_step`へv3 batch instructionを流さない。旧reduction/source/E/section/treeの算術再走は0であり、保存metadataを読むことと区別した。
旧128行の新source descriptorはparent-row/role=batch-parent/`output/rows/<local>/physical-normalized.bin`/offset0/length12096/実全hash。accepted batch内の旧batch-row ancestryは元の型のまま比較し、新root-relative親行descriptorへ黙って書換えない。旧64、新accepted128、今回new0のcountを保つ。

## F6. 新lambdaの通常算術と観測
通常呼出しは `run_actual → authenticate_acceptance → authenticate_batch_parent → thin_anchor → promote_batch_anchor → outer_metadata → load_private_prefix → run_selection → run_candidates → prepare_final → result_value`。新parent promotionでは新lambdaを全1578行とprevious/current両targetへ自身の`m.check_final_separator`で直接評価し、rows1578/pivots0/parent1/current1を要求する。この実測は将来GHA内で行う処理で、本便が実行した値ではない。
新固定selection lambdaで全四q/P1一巡/8059式・section/cochain/全54433 chord+2auxを通常`run_selection`で計算する。lambda非依存fixedだけは旧manifestの5キーJSON descriptorから既定3キー射影を作り、accepted batch fixedの全payloadへ一致させる。old numerical phaseを再利用して新oracleを省略する経路はない。
batch_observationは実progress/HEADのsequence>=3で初めてcurrent oracleをOBSERVEDにし、第一candidate decisionまでcommitしたsequence>=9でfirst_processing_completeを真にする。直後durable一相は観測countへ足さない。旧36274/70/125と新値を別lambda/state/親artifact/selection SHAで記録し、失敗集合の単調性・後続独立率はともにfalseとして主張しない。
初回はcandidate存在・処理完了・親span零・DERIVED1・実raw非零pairing一致を確認した場合だけINDEPENDENTとの実比較を記録する。無候補はNOT_APPLICABLE、未到達はNOT_OBSERVED。intake前の親条件はnullで、未来の候補存在/128採用をgateにしない。通常resultは条件下の不一致を拒否し、FAIL diagnosticは実不一致を偽らず表示できる。
既存new_lambda_oracle=nullは今回batchを全処理した後のfinal lambdaに対する未計算oracleであり、今回selection lambda1578の観測結果とは別である。元rho2直接read=false、DERIVEDの元hash/225祖先は保持し、今回採用行だけを加える。

## F7. 保存・停止・再受付
新parent-intakeを通常metadata辞書の先頭に加えたため、初回write_once、再受付read_only_documents、全通常file rosterと限定atomic pending、start全SHA、最終result再構成まで通る。新16入力は前後の全inventory/code/acceptance保全へ結ぶ。既存の出力/親/source/rawの包含拒否はmkdir/診断書込許可以前のまま。
診断は名前別の既定schema/false assuranceを保ちbatch_observationを追加。各歴史診断の観測はその保存checkpoint prefixへ比較する。intake未到達の保守的null診断は、既存HEADのある再受付失敗でも事後に観測済みへ昇格させない。原子phase→candidate/row→HEADの列へ新停止点は挿入していない。
既完readonly再受付は同入力・全保存prefix・final/HEAD/result/新parent-intakeの全bytesを認証し、既存resultを同bytesで返す。invocationも観測票も増やさず、認証済み完成packetへ診断を書かない旧境界を保持。通常未完prefixのUNKNOWN_RESOURCE/診断保全は有効である。

## F8. 自己試験と残る独立性限界
既存二群 `k128-version-registration-and-types` / `k128-full-roster-cutoff-and-restoration` は1051のP[30,10]を保持。古いschema拒否fixtureにbatch_anchorキーだけ足して、元の目的拒否labelへ届く形にした。1051の実DEPENDENT陽性→後続INDEPENDENT継続と、非null leadを与える陰性は実reduce/restore/publication/advanceへ接続したまま。
第三群はroot採用 `batch-parent1578-admission-and-projection`、P6拒否。bool-parent-batch-rows / bool-parent-rank / upstream-steps-128 / parent-batch-rows-64 / batch-head-as-old-anchor / packed-hash-as-plain-targetの順であり、同通常metadata helperで正例受理後に一字段だけ変え、採用済み目的labelを要求する。headerのcheckpoint/invocationは合成descriptorであり、実全1578入場・新数値算術を模したと称さない。全fixtureは明示fresh --selftest-root内へ保持する。
公開selftestは従来のsealed top字段を保ち、testsは三つの{name,status,rejected_cases}、件数P[30,10,6]を明示requireする。fixture_scopeは非空str、production_interfaces_usedはstr list、新三helperを列挙。old_success_suites0/actual_anchor_arithmetic_replayedfalse/false assurance。今回の実PASSは未観測で、F-k64-1をこの静的票だけで閉鎖しない。
1051の新合成fixtureは同一作者がP/C双方を書いた限界を継承する。Task1053/1054の新parent adapter・数値経路は別作者で、私的source/新helper/相手票の本文共有はしていない。保持TCB全体の独立性、rho2直接照合、正語/11slot、grade2判定、full A0を遡及閉鎖しない。

## F9. 静的全差分・最終handoff
`source-region-inheritance.json` は82233 B / `dc343cc3ec3787bd3db35dce58f18b1a5d0692b65d27a98feda5dd09944a32f0`。column-zero def/class全121旧区間を対応し104同一/17変化/削除0、14新区間、全hunk復元一致。区間は次のdef/classまで含むため、character_counts/input_preservation/run_candidatesの変化表示にはそれぞれ後続登録定数/WORKFLOW/DIAGNOSTIC_KEYSの差も含まれ、関数の算術本文変化と同義ではない。
別 `static-body-inheritance.json` は14933 B / `4718d96a7d049d23cd54e132cb7ac06e3be9c509f68c1a943ae38a656be927ab`。旧4loaderとencode/decode/classify/reduce/advance/final-separator/phase-store/literal/publication/checkpoint/read-final/new-selection等の37本文区間を次のcolumn-zero tokenまで切り、全raw byte同一を確認した。新adapter・入場/観測とstart/final/DERIVEDのmetadata差を、この継承票に隠していない。
自己静読中に直した実型差は、accepted HEADの小文字head schema、DERIVEDの小文字derived、oracle-view.ordinal、result.invocationsのoutput相対名への射影。WF登録をv4へ更新し、旧canaryの7-key接続を補った。最後の追加30行は既定metadata契約の全source/run/tree/ordered-event joinで、新数値核の変更ではない。
通常CLIは旧flagsに `--batch-parent-root`を追加。`--batch-size 128 --max-seconds 5400 --max-memory-mib 7168`、1batch、fresh出力を登録し、--resumeは既定の同portable入力だけ。自己試験は `--selftest --selftest-root <fresh absolute directory> --batch-size 128 --max-seconds 300 --max-memory-mib 7168`。正常exit0、資源UNKNOWN_RESOURCE exit3、その他FAIL exit1。source/CLIを本便では実行していない。
C作者公開pinは`check_d972_r07_fixed_lambda_cycle_batch_v4.py` 261170 B / `a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633`、LF3724。C[28,9,6]とchecker-only四追加字段/旧四range順は採用公開表どおりという手渡しだけを受領し、C本文は読んでいない。rootが別途全静的監査後にsource/WF昇格・単一brokerの公開/GHAを行う。本票はその前の作者freezeである。

AUDIT_1053_VERDICT: STATIC_IMPLEMENTATION_READY
