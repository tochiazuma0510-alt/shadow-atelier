# Luna Task1053 — 新lambda1578/一batch128のP v4案

宛先: packet_producer。Sol/Astraが裁定2189四要件と研究者「進めて」に基づき実装を委嘱する。まず本便、1051最終票F1–F9、1052最終票、返書163 F8.121–122、ops/express/20260906_fable_astra_2189_ack.mdを全文読む。

## 許可範囲

新規返信 sol/luna_reply_1053_r07_batch_parent1578_producer_v4.md と、新規TEMP %TEMP%/shadow-atelier-audit163/task1053/ 配下だけに書く。TEMP search/d972_r07_fixed_lambda_cycle_batch_v4.py を実行可能な完全sourceとして作る。既存source/WF/task/reply/受領artifactを変更しない。Git/GHA/network/credentials/secret環境読取、Python/GAP/import/AST/compile/source実行は禁止。純PowerShell/.NETでraw読取・編集・全SHA・JSON metadata型/参照照合は可。数学実行は後のroot承認GHAだけ。新agentは禁止。PS1はASCII、その他UTF8 LF BOM無し。

## 凍結入力

P3 search/d972_r07_fixed_lambda_cycle_batch_v3.py =209926/a286dca4a2d94273d2496e16317579be06173e0e4802471b2840dc4263e5a3e8。
1051 P fixture案 %TEMP%/shadow-atelier-audit163/task1051-P-c5a8857ec48a-root-snapshot.py =220063/c5a8857ec48aec9d31117ab0762f90f41c3d1bb0f9184ef6dcb54b96e40fc3c0。
受理済み新親root %TEMP%/shadow-atelier-fixed-lambda-batch-v3-run34023589045-candidate-a1。run34023589045/1/head794c5e9f883cb5ff21b2ee087c1d4baa84ac6760/artifact9987222571/369233546 B/ZIP SHA781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e。
rank1578/gen8283/state e793896e585bd0e540e25770359e8d36d1a84d69c012d88615e5ecffc02dfba9、target7868b7806a0dc41c2bda8a1c4c6a10d1cfa2c2e6968aadf561e93820f12053e1、lambda6a0fe9368f2ec7f28c4d8076e7d3184fb57322b9d0905a8e7c3c26b467bcee4e。128全採用/従属0/DERIVED225項/現在のnew_lambda_oracle=null。
root全metadata PASS=749800/29bf1698a2eec8ec303db4c19bc9d438658f09d36ee28f9e907b951a1155541e、裁定2187限定8条・2189受領閉鎖。登録した15親/旧1450はそのまま残す。

## 新版共通契約（root管理、他Lunaと数値helper共有禁止）

- SCHEMA d972.r07.fixed-lambda-cycle-batch.v4、P/C basename v4、WF .github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml。128候補一batch、全54433chord+2aux/四character/full source/8059P1は維持。P5400秒/C10800秒/RSS7168MiB、outer6000/11400、selftest300秒のcap不変。UNKNOWNは有効結果。
- 元15 ROLESの順を保持し末尾batch-parentを加える。CLI --batch-parent-root。acceptanceの旧anchorは旧64/1450/8155のまま保持し、新batch_anchorを別のplain exactキーとして追加する（schema/parents/anchor/batch_anchor/code/runtime/registrationの7キー）。portable/parent-layoutにもbatch_anchorを保持。old accepted schemaと新実行schemaの境界を明示。
- 最初に新batch_anchorの正確なキー/descriptor名/producer start字段/parent-row source/比較結果報告型を小さなTEMP interface-v1.mdへ固定してroot・packet_checker・packet_bounds_auditへ送る。これは共有metadata契約であり算術実装の共有ではない。互換性の修正はrootに報告して版を上げる。C/WFの実装は別担当。

## P実装要件

1. authenticate_anchor_metadata/thin_anchor/旧parent_row_sourcesなど旧1450 loaderの生byte本文を可能な限り完全保持し、新authenticate_batch_parent/promote_batch_anchorを別関数として足す。旧loaderの戻り値を後で拡張し、グローバル変更で旧型前提を壊さない。保存できない部分があれば実装前にrootへ理由と最小差分。旧l.attach_stepへv3batch instructionを流用しない。
2. 新16親のwhole artifact tuple/全files/dirs/source/runtime/owner/source/start/parent-layout/fixed/selection/progress/checkpoint/invocation/HEAD/result/final/実成功checkerをfull pinで結ぶ。旧15親が受理済みbatch-parentの登録と完全一致すること。parent batchの全128候補と128行の相互参照、4file行、6相、physical instruction、plain targetとpacked targetの別hash、rolling state/target chain、旧97項+新128項=225を別adapterで認証する。旧E/source/reduction solveは再走しない。metadata受領と新lambda直接pairingを分離。
3. 旧1450 normalized rowsへ新128 rowsを挿入順に付加。new row_sources=parent-row/role=batch-parent、受理済み行pin/local file offsetへ束縛。old64 steps/new128 accepted parent rows/新packet processed0を別字段へ持つ。新current rank1578/gen8283/head/target/lambdaが全final payloadへ一致。旧225のDERIVED祖先を保持し、後続採用で伸びる型へ97固定を修正。
4. P自身の実演算でlambda1578が全1578行を殺し、旧batch-start targetとcurrent1578 targetへ各1と測る。previous_targetは直前batchのstart.targetと正確に名指す。新section/cochain/全54433chord+2auxを通常run_selectionで再計算。lambda非依存fixed部分の再利用は全pinで結ぶ。
5. 初回独立予言は、候補存在/最初の処理完了/親span零/選定raw非零pairingの条件付き。候補無しNOT_APPLICABLE、未到達resource NOT_OBSERVED、観測時実outcomeと比較する。128採用や候補存在をgateへ強制しない。新oracle failed_count/first_failed_index/first_failed_edgeを旧36274/70/125と旧新lambda/state/parent pin付きで記録。全失敗集合の単調性や次独立率は予言しない。
6. 1051の実DEPENDENT陽性/別陰性を組み込み既存拒否を保持しP[30,10]、fixture保全/scope/interfaceと未実行札を正しく維持。新parent型の陰性が必要なら別群として提案しrootと件数を合意、既存literal件数を黙って変えない。正常本走/SELFTESTとも例外を成功へ変えない。

## 返信・引継ぎ

可読の完全sourceを早めに保存。実source全bytes/SHA/LF、全変更差分、旧loaderのraw区間比較と正確なbefore/after境界、全数値核の継承/変更一覧、独立性の限界、new ABIと実呼び出し鎖を最大140行程度。未実行/STATIC_IMPLEMENTATION_READY又はNEEDS_FIX。最終行 AUDIT_1053_VERDICT: を必記。rootだけが後にsource/WF昇格・commit/push/runをbrokerする。
