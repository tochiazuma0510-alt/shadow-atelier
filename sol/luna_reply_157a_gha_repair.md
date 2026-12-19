# Luna reply 157a — WO-157-1 D972 dovetail GHA repair audit

## 結論

推奨する clean branch の基点は **`bce25e75c60b752337208d7e9fda42dfe5127d78`** である。この固定点では `.github/workflows/d972-dovetail-v2.yml` が既に、SHA-256 固定 tarball から DMTCP 4.2.0 を build し、version/help/checkpoint exit semantics と stateful checkpoint/restart smoke を検査する形になっている。したがって、この基点からの WO-157-1 の最小差分は次の 1 件だけでよい。

- **削除**: `.github/workflows/d972-dovetail.yml`

この削除は共有 worktree に実施済みである。`d972-dovetail-v2.yml` 自体は変更していない。commit / push / dispatch は指示どおり行っていない。

`origin/master=59aa890e79ba1eb4ff111d7d750f89d9faeccb44` に source-build 部分だけを摘んで移す案は推奨しない。現 fixed point の manifest/producer/worker/checker は v1 library・state schema・semantic-M assets を digest で束縛しており、workflow と manifest だけの移植では閉包しない。`origin/master` を直接基点にするなら、テキスト上の最小差分は `runs-on: ubuntu-22.04` の 1 行 pin と旧 workflow 削除だが、この組合せについて今回の run-backed smoke 証拠はなく、DMTCP/GAP ABI も source-build 契約より弱い。従って「最小」より「既監査固定点」を採る。

## 実行証拠

### 壊れている master cron

- run **32575013338**
- event `schedule`, branch `master`, head `59aa890e79ba1eb4ff111d7d750f89d9faeccb44`
- job `resume-or-run` の `Install and inventory GAP plus DMTCP` が failure
- Noble (`ubuntu-24.04`) で `apt-get install ... gap dmtcp` が `Package 'dmtcp' has no installation candidate`、exit **100**
- 後続の static test / DMTCP smoke / campaign はすべて skipped

### 固定 source-build の Linux 実績

- run **32055311874**
- event `workflow_dispatch`, branch `sol/d972-dmtcp-provision-v420`, head **`983bd8b960c5d71ef686ee0d8a590728913f61d7`**
- `Bash syntax gate for exact DMTCP inventory step`: success
- `Install and inventory GAP plus DMTCP`: success
- `Static wrapper and independent-checker tests`: success
- `DMTCP stateful checkpoint-restart smoke test`: success
- 実測 DMTCP は `4.2.0`; release commit `f8009ce7b4ad211311ca2f72a929b975e4aa1155`; archive SHA-256 `0288457860517cf3b221da794bbf0bea8804d846fcb629a50181a7225b93a392`
- failure はその後の `Run or resume one whole-process slice`（約 2 時間 26 分後、`STATE_STOP incomplete independent calibration output`, exit 3）。これは DMTCP provisioning/smoke failure ではない。

workflow blob は `acdefa54`, run 32055311874 の head `983bd8b9`, fixed point `bce25e75` で同一である。

```text
.github/workflows/d972-dovetail-v2.yml
git blob = 03541f9d0808ad89a415a6c6694549a9cf3d836b
```

また、run head `983bd8b9` と `bce25e75` では次の core blob も一致する。

```text
search/d972_dovetail_manifest_v2.json  a01ccd2ca4c7e89e8a10ea24ecf7b08253fb4bbf
search/d972_dovetail_producer_v2.py    b9dd384201c15249532c5a94d2795db50c951ea7
search/d972_dovetail_worker_v2.g       b7054517db8da970f1caccf3dae661cacbe96ae0
```

従って `bce25e75` 上の provisioning/smoke 契約には run 32055311874 の直接証拠がある。ただし campaign の数学的成功を意味しない。

### 死んだ旧 workflow

- run **32580269313**, head `bce25e75`, event `push`
- run name/path が `.github/workflows/d972-dovetail.yml`
- created と updated が同時刻、jobs は空配列、即時 failure
- 同型の 0 秒 failure が複数 branch push で反復している。

従って旧ファイルの削除は residue cleanup として妥当である。

## predecessor と checkpoint compatibility

2026-08-23 の read-only GitHub 照合では、v2 workflow の successful run は **0 件**、live artifact `d972-dovetail-v2-state` も **0 件**だった。従って最初の修理 run は predecessor なしの genesis seed になり、旧 DMTCP image を誤って resume する危険は現時点ではない。

ただし最初の successful artifact が出来た後は、selector は全 branch の successful v2 run から最新の live artifact を自動選択する。明示 `resume_run_id` も「最新と一致」しか許さず、blank は fresh seed 指定ではない。さらに workflow は artifact 内 `source_commit` に detach し、trigger 側と source 側の supervisor **content SHA** 一致を要求する。従って 5 分 test 後は次を守る必要がある。

1. test に使った commit を fast-forward/merge で到達可能に保つ（branch を先に消さない）。
2. master 配備時に `d972-dovetail-v2.yml` の byte content を変えない。
3. DMTCP/runtime compatibility drift が起きた場合、現在の selector には fresh-seed escape hatch がないため、UNKNOWN/STATE_STOP として別修理が必要。

## 5 分 manual dispatch の判定力

`slice_minutes=5`, `resume_run_id=""` の manual dispatch は、現在 artifact がないため次を一度に検査できる。

- pinned source download/build/inventory
- producer/checker static self-tests
- Python process と GAP worker の DMTCP checkpoint/restart smoke
- campaign process tree の `--kcheckpoint`、envelope seal、artifact upload

既往 run では campaign failure は 5 分より十分後だったため、5 分 deadline で suspended generation を作る設計は妥当である。ただし実 run 未実施なので成功とは記帳しない。成功しても確立するのは **provisioning/checkpoint plumbing と UNKNOWN/RESUME artifact** のみで、A/B は引き続き UNKNOWN である。

## ローカル静的監査

- PyYAML parse: `YAML_OK steps=14`
- `python -m py_compile search/d972_dovetail_producer_v2.py search/check_d972_dovetail_v2.py`: pass
- `python search/d972_dovetail_producer_v2.py --self-test`: PASS
  - `binding_set_sha256=34132db41c7fb1b3083a8cefc5e68c61d4b69887e2dee68bd5ab443e433ed1e1`
  - `contract_sha256=f4eb427c13561354992ff5dbed2b98d53e6dce318fa586f1afe12b616fe4b741`
- ローカル Git Bash の `bash -n` は sandbox の `CreateFileMapping ... Win32 error 5` で起動不能。代わりに、同一 workflow blob に対する GHA run 32055311874 の workflow 内 bash syntax gate success を証拠とする。
- checker `--self-test` は Windows sandbox が `TemporaryDirectory` への access を拒否して未完。数学的 failure ではない。

注意: checker self-test の試行が空ディレクトリ `scratchpad/d972-v2-receipt-selftest-krla27pj` を作ったが、sandbox の deny ACL により exact-path の `Remove-Item` と `icacls` の双方が拒否された。stage 対象に含めないこと。この副作用は親へ即時通知済みである。

## 親セッションへの handoff

1. clean branch を `bce25e75` から作る。
2. この worktree の `.github/workflows/d972-dovetail.yml` 削除だけを exact-path stage する（他の大量の dirty/untracked file を絶対に含めない）。
3. commit/push 後、`slice_minutes=5`, blank predecessor で v2 を manual dispatch。
4. run ID と commit SHA、各 plumbing step、artifact upload の有無を親の最終返書に記録。
5. master cron への統合は、test commit の到達可能性と supervisor bytes を保った経路で行う。

残る blocker は親 broker による commit/push/dispatch と master 統合だけである。

## Addendum 157a-1 — 旧 workflow 削除後の genesis binding 修理

### 再 dispatch の観測

親 broker による 5 分 run **32581574880**（head `2617bfd701009582e7075dd971a3e1980274f6e1`）では次が success になった。

- DMTCP source-build / inventory
- producer/checker static self-tests
- stateful DMTCP checkpoint/restart smoke

campaign は開始直後に

```text
STATE_STOP required code absent: .github/workflows/d972-dovetail.yml
```

で停止し、artifact upload は skipped だった。従って provisioning 修理は実 run で成立した一方、genesis seed の legacy code binding が旧 workflow をなお必須としていた。

### 原因

v2 producer は fresh launch で `legacy.initial_state()` を呼ぶ。その内部の v1 `_bind_seed_integrity()` は `search/d972_dovetail_manifest_v1.json` の

```json
{"path":".github/workflows/d972-dovetail.yml","required":true,"sha256":null}
```

を bind しようとするため、v2 wrapper が state receipt を付与するより前に fail-closed していた。successful v2 artifact は引き続き 0 件なので、既存 checkpoint の migration は不要であり、行ってはならない。

### 実装した最小 versioned repair

`.github/workflows/d972-dovetail-v2.yml` の bytes は変えず、次の 2 ファイルだけを修正した。

1. `search/d972_dovetail_manifest_v2.json`
   - contract version を `d972-dmtcp-whole-process/v2.1` に更新。
   - `d972-legacy-seed-workflow-rebind/v1` を追加。
   - scope を `fresh-genesis-seed-only` に固定。
   - 旧行の exact precondition、v2 workflow への replacement、`existing_checkpoint_migration=false`、precondition drift の fail-closed を pin。
   - 新 contract SHA-256 は `343ffe0b5c14d186b6e423c449048084c2b6a03e0e651c160a61810887f0c750`。
2. `search/d972_dovetail_producer_v2.py`
   - `install_v2_adapter()` が legacy `_bind_seed_integrity` を fresh-seed 限定 wrapper で包む。
   - state schema、`integrity.ready=false`、旧 workflow 行全体が contract precondition と完全一致する場合に限り path を v2 workflow へ変更し、元の binder を呼ぶ。
   - bind 後の path / required / SHA-256 も完全一致で再検査する。
   - bound state や異なる seed row は migration せず `STATE_STOP legacy seed workflow rebind precondition drift`。
   - versioned rebind spec を v2 runtime-integrity receipt に含める。
   - producer self-test に正例と `required=false` 陰性 canary を追加。

### ローカル test

```text
python -m json.tool search/d972_dovetail_manifest_v2.json          PASS
python -m py_compile producer_v2.py checker_v2.py                  PASS
python search/d972_dovetail_producer_v2.py --self-test             PASS
legacy_seed_workflow_rebind                                        PASS
campaign_loop_fixture                                              PASS
checker expected_runtime_receipt direct reconstruction             PASS
```

新しい runtime `binding_set_sha256` は

```text
fa72f255a33a5837421489d01498e84604b21c4ed63ee0bcb8c1617c058c528f
```

である。checker の full `--self-test` は既知の Windows deny-ACL tempfile 副作用を避けて実行していない。独立 checker module の `load_manifest()` と `expected_runtime_receipt()` による direct reconstruction で、version、`existing_checkpoint_migration=false`、同じ binding-set digest を照合した。campaign の最終判定は次の Linux GHA run に委ねる。

### exact file digests（再 dispatch 用）

| path | bytes | SHA-256 |
|---|---:|---|
| `.github/workflows/d972-dovetail-v2.yml` | 32056 | `86806791346ed4cf9063a7c4fefaaa2c3aa414decc32973a3b4efa5633a41d7f` |
| `search/d972_dovetail_manifest_v2.json` | 15051 | `0abe98057b81bca1c626d0e2b6708bd82430e361b219c9c7e401f1d206e6fcf8` |
| `search/d972_dovetail_producer_v2.py` | 40727 | `0c59ff1aa54aa15e88a19302140eae9413413f03c8b7fd62f1f7685f875a08be` |
| `search/check_d972_dovetail_v2.py`（未変更） | 89493 | `ddfe0a0725f4281df3ce488e8c541dce5d890dda6a7634ce438c31db88dcd7c4` |

v2 workflow digest は修理前と同一である。次の commit では旧 workflow の削除、上記 manifest、上記 producer、および報告ファイルだけを exact-path stage すればよい。passing run が作る suspended image は引き続き UNKNOWN/RESUME であり、A/B authority はない。

## Addendum 157a-2 — 親 broker の最終 run-backed closure

本節は上の暫定 handoff、v2.1 digest 表、および「v2 workflow 未変更」という記述を置き換える。親 broker は branch `sol/157-d972-dovetail-restart` を `bce25e75c60b752337208d7e9fda42dfe5127d78` から fast-forward のみで進め、最終 head を **`66c7398c182fc3348d4714261a615f909e00b666`** とした。GitHub compare は `ahead=8`, `behind=0`, code-tree 差分 4 paths である。

| status | path |
|---|---|
| removed | `.github/workflows/d972-dovetail.yml` |
| modified | `.github/workflows/d972-dovetail-v2.yml` |
| modified | `search/d972_dovetail_manifest_v2.json` |
| modified | `search/d972_dovetail_producer_v2.py` |

### 実 run で閉じた defect chain

| head / run | 観測 |
|---|---|
| `2617bfd701009582e7075dd971a3e1980274f6e1` / `32581574880` | 旧 workflow 削除後、fresh seed の legacy binding が fail-closed。artifact なし。 |
| `97d6bf657fff1ea20b00afd5d555346321c79e0f` / `32582162761` | v2.1 rebind により 5 分 campaign まで到達。checkpoint 終了契約で停止。artifact なし。 |
| `de05adcbec00bd7aab2056ed6e206dcc009c494f` / `32582938424` | DMTCP 4.2.0 の `--kcheckpoint` を rc `0/2` の二分岐へ固定。実測 rc 2 と killed token は一致したが、launcher reap 前の image 検査 race で停止。 |
| `4a4e86e0c95c5bba0af0e15a418f4106432a88ae` / `32583373439` | bounded process-death wait、reap、image settle の順に直し campaign/envelope/secret scan は success。hidden root のため upload が空判定。 |
| `45432f0e4b75652dab8c2f7a3ed0f14e36e4bcdd` / `32583769319` | hidden file を含めると、upload action が DMTCP の外部 log path にある `:` を拒否。 |
| `7c59e60644136378270769630376ce031b49bee9` / `32584204903` | symlink sanitizer が正規の内部 restart-script link を想定外として fail-closed。 |
| `213cef57b99d1fb132e09d2bb57c5b309b6bef9b` / `32584601248` | 内部 restart link の厳密許可は成立したが、directory glob がなお外部 log path を辿り upload を拒否。 |
| `66c7398c182fc3348d4714261a615f909e00b666` / `32585104115` | sealed runtime を単一 tar に包装。fresh genesis 5 分 run の全 17 step と artifact upload が success。 |
| 同 head / `32585468349` | run `32585104115` の artifact を自動選択し、安全展開、envelope 検査、DMTCP restart、generation 1 の再 checkpoint/seal/upload まで全 step success。 |

最終 workflow は DMTCP 4.2.0 source archive/commit/SHA を固定し、checkpoint probe を次に固定する。

```text
allowed_exit_codes = [0,2]
rc=0: required token なし
rc=2: "Computation was checkpointed and killed." 必須
両枝: restart script、image set、process death を同じ postcondition とする
contract_version = d972-dmtcp-whole-process/v2.2
contract_sha256 = 5025d1cdcd3006c6a51b939aac062313aa4f419f175e53bdac386ac38331ba63
```

artifact は `.d972-runtime` directory を action の glob に直接渡さず、symlink policy と secret-like environment 検査後に `d972-dovetail-v2-state.tar` へ包装する。resume 側は archive member の root、重複、path traversal、特殊型、symlink/hardlink target を検査してから展開する。

### passing run の固定値

Fresh run `32585104115`:

```text
head                         66c7398c182fc3348d4714261a615f909e00b666
checkpoint                   rc=2, killed token present
launcher                     rc=0, images=2
envelope_sha256              e0920b3f9612960a861c9295bc61eff1678928c8371961d435f2227a0b557fb4
tar_sha256                   7e097710ad8bbc0debe96206df30501063ad5f34821af94a375c5c6dacee3c71
tar_bytes                    59811840
artifact_id                  9478908111
artifact_service_digest      sha256:bcdbc5b39ed375c01fce3b14f4528af071279b97cf67bc0f043a10270f5339e7
artifact_service_bytes       59812006
```

Resume run `32585468349`:

```text
predecessor                  32585104115
archive_restore_members      30
checkpoint                   rc=2, killed token present
launcher                     rc=0, images=2
generation                   1
parent_envelope_sha256       e0920b3f9612960a861c9295bc61eff1678928c8371961d435f2227a0b557fb4
envelope_sha256              a89b05fa79ed2c8692a5f8bd26222d5873358aa058305131ca4dbef862ffd881
envelope_image_files         6
tar_sha256                   8509cefb3bd3d449374cca9e61958c2f864cd26dbbae5ea35ba787bfe5f8f9a0
tar_bytes                    69324800
artifact_id                  9478998154
artifact_service_digest      sha256:cea10fbaa0f788e66ee49a6c1efc40bbeeb57d4c3ec0881870c126ce3147d565
artifact_service_bytes       69324966
```

generation 1 の値は download 済み tar 内 `pending-envelope.json` から親 broker が直接再読した。両 artifact の expiry は `2026-08-29`、`expired=false` だった。

### 最終 local digests

| path | bytes | SHA-256 |
|---|---:|---|
| `.github/workflows/d972-dovetail-v2.yml` | 39088 | `6eb791a13b0cc4131d1e0b5a5141fa9ff0082c5274d08adef90cb82a55d29740` |
| `search/d972_dovetail_manifest_v2.json` | 15327 | `dc0a67c3bdc5d4a15d5507d27f7eaad8a8364427e5f4480da9643e5a0d599fe7` |
| `search/d972_dovetail_producer_v2.py` | 41238 | `5f5fc4a729e13f49734fdf77a16c9d042426de092a2a801fc79e1d76785eae2b` |
| `search/check_d972_dovetail_v2.py`（未変更） | 89493 | `ddfe0a0725f4281df3ce488e8c541dce5d890dda6a7634ce438c31db88dcd7c4` |

最終 local gate は JSON parse、YAML parse（16 workflow steps）、埋込み Python 14 blocks の AST parse、producer/checker `py_compile`、producer self-test、diff check が PASS。最終 `binding_set_sha256` は `403c91d115806a9cd83a8eee3e69149a7f92b0ca5b83a282594a854d8b577de6`。Windows に `bash` がないため local `bash -n` は未実行だが、上記 2 本の final GHA run が同じ shell blocks を完走した。

この closure が確立したのは plumbing と UNKNOWN/RESUME artifact であり、探索 cargo の A/B authority や数学的格は上げない。branch は未 merge で、`master` cron の修復は commander による統合後に初めて有効になる。force-push、master push、workflow_dispatch 以外の外部変更は行っていない。
