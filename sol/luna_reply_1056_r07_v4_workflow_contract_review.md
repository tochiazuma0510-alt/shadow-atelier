# Luna Reply1056 — v4 workflow 公開契約の限定別読

F1. 結論と責任範囲
Task1056 の四問に対する必須修理は 0 件。WF作者とは別に、公開 metadata、親輸送、通常・停止 gate を読んだ限定静的 PASS とする。私は C v4 作者なので、本票を C 実装自体の独立監査とはしない。新 P 算術本文・私的作者票は読んでいない。新 run、三群 selftest、通常 P/C の実行結果は未観測で、数学の閉鎖・新128候補の全独立・cross-checked/verified の昇格を主張しない。

F2. 読取版と全file pins
TEMP の略記 T は C:/Users/81905/AppData/Local/Temp/shadow-atelier-audit163/。Task と公開 ABI v1/v2/v3 は全文読了。通常 driver 本文・prefix/suffix は全文読了し、最終版への全制御差分を閉じた。大きな歴史 raw registry 配列と全 source partition 表の逐行再監査は Task1056 の除外範囲であり、root が担当する。本票では registry の全file/埋込 bytes、公開 schema/status/source roles、移行表の型・全EOF比較手続、8 loader context、共有TCBの限定を確認した。

| 対象 | bytes | SHA256 |
|---|---:|---|
| sol/luna_task_1056_r07_v4_workflow_contract_review.md | 2628 | fb75874b04130fa6b6bf2609a10970cb94a3c25bd2d5b13b26b3aac5e2ffff41 |
| T/task1053/interface-v1.md | 13530 | 10061db5daa3dc5d8f6026e66036fdf1661f49803d484ab5969ed6d5358f08af |
| T/task1053/interface-v2.md | 4617 | b93f1a61d93059e413ce722a9d5e87179da4a7901c8ee5bba0bef5f6062f0656 |
| T/task1053/interface-v3.md | 2122 | 5ea88cff048cd813836c9acc40ba1284521dfc25232c4f71b7945f1ae8a77ca1 |
| T/task1055/driver.py | 529340 | 22942fcb260d55657be6c80afb3babd768c271ed562127b5ca2f1a0bc033dbae |
| T/task1055/workflow-prefix-v4.txt | 8440 | dfe339d585448ae55ef848b13401036f38ddf4480c0f3663e97c85e133015e5d |
| T/task1055/workflow-suffix-v4.txt | 5195 | 23182ee7bde264693a50c9e48a4b1b4c3b17bdddc5d0cb614762a573cf168047 |
| T/task1055/inheritance-registry-v4.json | 235914 | 36ae3dc38419bcb711499b4f0216f1d9997d10fb6d23ff96cc8e79a48efc1867 |
| T/task1055/.github/workflows/d972-r07-fixed-lambda-cycle-batch-v4.yml | 599085 | e22c225a3f8706b648543c260b3ba603f6b6620cdcfadcdf573199b0f4f339f4 |

最終 LF は driver 5721、prefix 166、suffix 98、registry 1659、WF 5985。読取対象を T/task1056/review-initial-* と review-final-candidate-* へ raw copy して固定した。初稿 driver は 293429 B / 64431dbc38541432cdd095f24b9e91fc190e8b8584db329a7d5f435adb67f4ad。最終 driver から registry 登録blockを元へ戻し、旧 DRAFT 拒否1行の除去とコメント2行を対応させると、残り全文が ordinal text で完全一致した。prefix の差分はコメント1行と P/C の bytes/SHA 4定数だけ、suffix は全bytes不変。最終WFはその prefix＋driver の YAML字下げ＋suffix と全文一致。新 registry の埋込235914 Bは単独JSONと全bytes一致。比較記録は T/task1056/final-candidate-text-comparison-v2.json（Python/source/AST実行なし）。
公開 P pin 284974 / 3ba71767585b6a49efccb5d20bb60eb8939848669c19692a63018b9486f41d36、C pin 261170 / a29380ec00876225cc618c7025d671a3da79aea3b31b829dedba13c59ba84633 が env と registry の CURRENT_RUN_EXECUTABLE に一致する。P本文はこの pin 認証のためにも読んでいない。

F3. 旧64起点と batch親1578の受付
旧15 role/continuation は元64段・rank1450/gen8155のまま認証し、batch-parent を16番目へ追加する。acceptance は schema/parents/anchor/batch_anchor/code/runtime/registration の exact7 key。旧 anchor.completed_steps=64 と新 batch_anchor.accepted_parent_batch_rows=128、rank1578/gen8283、DERIVED225、今回 processed=0 を別字段として保持する。batch親に不存在の completed_steps を付けて元HEADと称する経路はWFにない。
親の実 v3 HEAD/result/C/final、元 source/runtime/launch、225祖先、128候補×6相、128物理行・instruction・target・manifestを保存hashへ結ぶ。checkpoint は初期0＋selection3＋6×128の sequence0..771、総772件。selection3＋candidate768＋final1の相時計総772と対応は別であり、finalをcheckpoint772へ足さない。row target.json は plain3 key の全file SHA、packed remainder は別SHAのまま、row instruction と DERIVED親の両結合を読む。旧15入力の歴史 inventory は相対path文字列順のコピーへ整列して比較し、旧ファイルを書き換えない。
P の parent-intake.json と C の parent_intake_sha256、anchor_accepted_parent_batch_rows=128、batch_observation、checker_old_loader_regions の公開差を final gate で結ぶ。C loader順は anchor_metadata/base_pivot_metadata/ThinAnchor/restore_physical_anchor、各itemは name/baseline/current/byte_identical、rangeは file/offset/bytes/sha256。前者の P loader 列とは混同しない。

F4. 全file事前照合・36空directory復元・16親保全
batch親は実 run34023589045/1、artifact9987222571、ZIP369233546 B / 781c9f467bd38305c524a0a2bf5b361f45e75bc4234d9cf6e891e01175db9e2e へ固定される。live tuple/同branch/成功・expiry・全ZIP pin・safe extractionから、全11437 file/1267599138 Bを旧 envelope全file表と照合してから mkdir に進む。元fileの祖先3439 dirを完全一致させ、足りない集合が登録36だけと要求する。
32 fixture空dirは元 fixture ZIP の全6881 entry（4600 files/2281 directories）を全bytes/SHA/EOF/CRCで読み、残4dirも元 intake-control inventory の空・安全pathへ結ぶ。復元予定全pathの包含/非symlink/不存在を先に確認し、親順作成・各直後Exists・全再scanで3475 dirへの一致を記帳する。復元後全files canonical SHA 115c912a735b18f483bf85cdfe5fce5cb591b87816f12529e25be18117ba4598、dirs SHA b34abb0e22435e2328b6f9b892f8a652aab6f50d640644e1ed09c0f1852072f2 を受領条件へ結ぶ。未知の欠損を無言で補完しない。
途中停止では取得済みZIP/展開基線・plan/実作成・例外を残す。always は元全files不変と directory が元集合＋登録36以内であることを確認する一方、all36完成の旗を別にする。全16親・source/raw・acceptance・driver/WF・監査票・post-P output の before/after 不変を満たさない場合は PASS にしない。取得親ZIPを再uploadしない方針は明示され、REPORTへ全tuple/pin/全inventory・元小receiptと監査票を保存する。

F5. 通常実行・停止・fixtureの契約
source受付は P4/C4＋保持19 Python＋raw3 の計24file（実行Python21）と exact runtime を認証する。歴史 P1..3/C1..3 の6 source は別の非実行 copy とし、16数学親や実行closureへ加えない。metadata16回帰、P3群の拒否数[30,10,6]、C3群[28,9,6]を公開群名・型・完了receiptと結ぶ。旧数学suite再走0を保持する。
一回fresh P（128/1/refill=false、内部5400秒/7168 MiB）→post-P全output baseline→C（内部10800秒/7168 MiB、producer limits別引数）→always保全→final。P/Cの親引数に --batch-parent-root を含み、selftestはP/C各fresh --selftest-rootと300秒を使用する。最終完成PASSは、実exit0、期限切れ/TERMなし、stdoutとresult全bytes一致、通常C全比較、全before/after完了の積である。
P exit3 の保存済み適格prefixは C の対象にできるが、成功 gate は完成terminal・全flag・全実exit0を要求する。早期未形成・資源停止・FAILは execution/diagnostic/partial inventory のまま残り、run-receipt の current/candidate を完成値へ昇格しない。Cが未実行の場合を成功件数に加えない。最終新lambdaの oracle は常に null、今回選定した親1578 lambdaの section/cochain/tree 結果は別の current observation として扱う。
各fixture subtreeを before-P/before-C/after-C で全files＋empty/hidden dirsまで比較し、alwaysは実在全fixtureの明示directory entry付きZIPを作って全entry再読する。comparison=INCOMPLETEでも実在分のarchive成功なら archive.status=PASSとなり得るが、both_completed_roots_unchanged=falseのままで、完成candidateの最終gateは拒否する。未形成rootを空の成功fixtureへ置き換えない。

F6. 225祖先・公開観測とterminal
parent-intakeは既受領親の1578行と旧1450-start target/current1578 targetに対する公開pairing receipt、旧64＋親128、全225祖先を明示する。新選定開始と完成selectionのhash、P/C observation、実witness/reduction/decisionの全file hashを同じ受付へ結ぶ。
公開 ABI v3 の current observation は intake済みかつ selectionが実HEAD sequence>=3へcommitしたものだけ、first_processing_completeは第一decisionまでの sequence>=9だけ。durable tailをそのcountsへ足さない。WFの最終観測gateは完成runにだけ到達し、途中・早期の本文はP/Cが保存した診断として保持する。first INDEPENDENTは processed0・親span零・当該raw pairing非零という条件付き一件の受領比較であり、残り候補すべて独立とは推論しない。
BATCH_COMPLETE/COMPLETE_ZERO/LINEAR_MEMBERSHIPを型別にgateする。新 accepted/ dependent と rank=1578+accepted、generation=8283+accepted、225+accepted親を一致させる。Linearの未処理尾はSKIPPED_AFTER_LINEAR/null readout、同語adapterはNEW_BATCH_SAME_WORD_ADAPTER_PENDING。他terminalはNOT_APPLICABLE。全A0/grade2決着・新final lambda oracle完了を追加主張しない。

F7. registry と未監査範囲
歴史60範囲は元76867 B / 9fe3d9cf1449c3535618a8c7618c6ab6e5fa4426f0f902c419fbbf91ad873b38の全rawを別保存し、今の変更証明として流用しない。新registryは作者の STATIC_WORKFLOW_AUTHOR_REGISTRY と明示され、P3→P4/C3→C4の全partition/no-gap/no-overlap/全EOF・各変更分類と、旧loader raw一致＋旧64の呼出文脈をGHAで記帳する。公開registryの8loader context/保持側・現側pin/型と通常receipt生成を読んだ。大きな全range内容と新P/C算術の全差分についてはrootの別読を本票で代行しない。共有4kernelの current_run_call_coverage=NOT_MEASURED、第三独立性なしも保持される。
最終静的確認で必須findingなし。実行したのは許可されたPowerShell/.NETの読取・文字列比較・copy/hash/公開JSON metadataだけで、Python/import/AST/compile/数学/GHA/network/Git/credential/新agentは0。書込は本票とT/task1056のみ。新P/C/WF・旧source/票・実親を変更していない。実run/数学の後続判定はroot brokerの成果受領に残す。

AUDIT_1056_VERDICT: STATIC_CONTRACT_PASS
