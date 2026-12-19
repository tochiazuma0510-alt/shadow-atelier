# Luna reply 152 — registered gap-run adapter for D972 sharded v3

## 結論

既存の未追跡 v3 workflow を default branch に登録せず、登録済み
.github/workflows/gap-run.yml から「固定 bundle に束縛された 1 shard」
だけを実行する versioned GAP adapter を追加した。

追加ファイルは次の 1 個だけである。

    search/d972_dovetail_sharded_gap_run_v1.g
    SHA-256 0165d497c8bcb67b732762a7d22ac532cde5102fc5f28bc88c3a6d31f15845e0

返信以外の workflow/producer/checker/manifest は変更していない。commit、
push、dispatch、ローカル GAP、大規模計算は実施していない。

## Adapter の固定契約

固定入力は checkout 内の

    search/certs/d972_dovetail_shard_bundle_v3/
      handoff.json
      plan.json
      typed-promotion.json
      [state.json, out/, ckpt/ は resume 時のみ]

である。preamble から H、Aut(H)、shard index、target keys、または 972
行を受け取らない。従って、1 dispatch は staged plan.json の 1 shard
だけを処理し、別 shard は別の完全な bundle/plan として dispatch する。

実行順序は以下である。

1. bundle の存在、root/内部 symlink の不存在、handoff.json/plan.json
   の存在を検査し、runtime へ cp -a した後に handoff/plan を cmp
   する。
2. typed-promotion.json を必須にする。これは今回の 158 の意味変更を
   抽象 F6/158 hash 一致だけで A に昇格させないための追加 gate である。
   次を全て満たさない限り TYPED_PROMOTION_GATE_* で停止し、A は出さない。
   - schema/status が d972-b4-typed-promotion/v1 /
     B4_A_TYPED_FINITE_PROMOTED、global status は
     GLOBAL_SURVIVAL_UNKNOWN。
   - canonical input/relator/roof/target/norm/word-canonical digest が
     c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9,
     12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e,
     3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8,
     9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62,
     ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e,
     283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
     と一致し、generator/relator/roof/unique-norm count が
     6/158/972/486。
   - rho5=true、158 relators all pass、finite independent status が
     B4_A_SIDE_CROSSCHECKED。
   - gate code が次の 10 個で重複なく、全て status=PASS（typed
     promotion の実装が gate 行に出す正規フィールド）：
     UNKNOWN_NO_CANONICAL_F6_158_972、
     UNKNOWN_NO_TYPED_FINITE_IMAGE、
     UNKNOWN_NO_PB4_SEMANTIC_MAP、
     UNKNOWN_NO_FIVE_COFASE_BINDING、
     UNKNOWN_NO_M_BINDING、
     UNKNOWN_NO_KERNEL_CORE_ISOLATED、
     UNKNOWN_FACE_CORE_VACUOUS、
     UNKNOWN_NO_FULL_FIBER_COMPLETENESS、
     UNKNOWN_NO_PENTAGON_D_TILDE、
     UNKNOWN_NO_B4_GT_PAIR。
     これは typed marked F2/F6、M、rho、5 cofaces、core/S4 側
     isolatedization、source/target 972 fiber と全-row non-lift
     (settled)、original B4 onto/representative independence、実際の
     D-tilde の各 binding を欠かせない gate とするもの。
   - defect_permutation は identity でない。
3. 独立 checker の --validate-plan を実行する。ここで source-H と
   agreed cursor、Aut(H) authority、mixed-radix suffix、972 unique keys、
   manifest digest を検査する。
4. dmtcp_launch/dmtcp_restart の v4.2.0、coordinator、GAP、Python を
   要求し、v3/v2 contract をそれぞれ
   8e597b101b3ba612b3ea3cc555fe74d14021b8dcf3e73b28bcf0539a8fd34acc /
   7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df
   に固定する。4 時間で終わらない場合は manifest の
   --kcheckpoint contract (exit 2、所定 token、restart script、image)
   を検査して UNKNOWN_RESUME として artifact を残す。
5. producer が完了した場合だけ既存の独立
   check_d972_dovetail_sharded_v3.py --verify-shard を呼ぶ。A は
   checker seal が A_TERMINAL かつ typed gate が exit 0 のときだけ
   A_TERMINAL_SEALED と記録する。partial/cap/timeout/tool missing/
   checker failure/typed gate missing は全て UNKNOWN または
   FAIL_CLOSED_UNKNOWN。no-zero exhaustion は
   UNKNOWN_SHARD_SEALED であり、global B は一切出さず receipt の
   global_b_status は常に UNKNOWN_NOT_GLOBAL_B である。

全出力は ci/out/ 下に置く。最終 receipt は
ci/out/d972_dovetail_sharded_gap_run_v1.json、最終 marker は
D972_DOVETAIL_SHARDED_GAP_RUN_FINAL_MARKER である。generic workflow の
upload step に if: always() がないため、driver は GAP Error() で
落とさず、失敗理由を marker/receipt に固定して artifact を残す。

## 既存実装の監査

既存ファイルの SHA-256 は次の通り（adapter 作成前後で内容を変更していない）。

    7dc89a8c8e02ee1ce9e025365a8d91e933e0c1c4509398b9135f3ca1545d375e  .github/workflows/gap-run.yml
    b8bcedad74d8c4692e691656e66d62847f2d50fe100cb7cbe75d58380e054359  .github/workflows/d972-dovetail-sharded-v3.yml
    4a4ce206650ce729ba837d02610db263d7c23e3ba2e72bdb6bbc5d1df40ab57c  search/d972_dovetail_sharded_v3.py
    db5eb9df9d53108d74717f02eabc816cf337e3ec38eec5ba18aed55e75adab94  search/check_d972_dovetail_sharded_v3.py
    50d18b9be2c69fd2e9718908bfb6c3303c41edd66612d147257a55cb051f6a64  search/d972_dovetail_shard_plan_v1.py
    9c1099f4bffb01fba3a6136710c89ca637f4c26b0a3057a1c82da97b150eb22a  search/d972_dovetail_sharded_worker_v3.g
    afd55fcc2f151cbad6809f1741122988fcac506b27893216e0c4e4b72a31d469  search/d972_dovetail_sharded_manifest_v3.json
    0f90776483342f84eb4424e4fbc4a8e7407672a070f3ed493260b3c09a1963f8  search/d972_dovetail_manifest_v2.json
    93d54d70a42ad283d95fed981eb2732ed8c8dd7fb37da5772fd6d486038f69f2  search/d972_dovetail_worker_v2.g

重要な line-level 判定は以下。

- gap-run.yml:5-28,91-125 は script/preamble/out_dir/timeout しか
  受け取らず、preamble は verbatim に Read() 前へ挿入する。actions:
  read、source run id、source artifact download、DMTCP install はない。
  :156-161 の upload は if: always() なしだが、adapter は GAP 例外を
  出さず fail-closed receipt を書く。
- 未追跡 d972-dovetail-sharded-v3.yml:106-185,198-227 は completed v2
  artifact/API、exact Aut(H)、plan を正しく作る authoritative route。
  :325-406 は DMTCP supervisor、:408-416 は独立 postcheck、
  :418-475 は always receipt/artifact である。ただしこの workflow 自体
  は default 登録されていない。
- d972_dovetail_shard_plan_v1.py:5-8,203-210 は v2 workflow では
  D972_TASK_G が producer 内部生成のため
  PLAN_ONLY_NOT_DISPATCHABLE_WITH_CURRENT_WORKFLOW_V2 と明記する。
- producer は d972_dovetail_sharded_v3.py:204-258,299-372 で handoff/
  plan を検査し、:601-711,848-911 で 972 target、exact task、DMTCP
  contract、resumable state を固定する。checker は
  check_d972_dovetail_sharded_v3.py:301-303,546-570,640-699 で worker
  envelope、ledger、972、A/UNKNOWN seal を独立再構成する。
- d972_dovetail_sharded_manifest_v3.json:20-43 は same-H agreed suffix、
  partial/cap UNKNOWN、global B 禁止、DMTCP contract を明記する。

現在の worktree には
search/certs/d972_dovetail_shard_bundle_v3 が存在しない。従って今
gap-run.yml を SELFTEST:=0 で dispatch しても source bundle gate で
停止するだけであり、これは意図した安全な結果である。generic
gap-run.yml だけから completed v2 artifact を API download して fresh
handoff を作ることは不可能である。実 shard を走らせるには、親が trusted
v3 route で作った handoff/plan/state/out/ckpt と typed-promotion receipt
を固定 bundle として同じ commit に stage し、runner に DMTCP 4.2.0 を
用意する必要がある。これを満たせない場合は未登録 v3 workflow の登録を
優先すべきで、adapter が source provenance を推測してはならない。

## Adversarial typed-promotion audit and hardening (2026-08-17)

The original `search/d972_b4_typed_promotion_v1.py` is not a certificate
replayer. `proof()` (lines 96-103) accepts any `status=PROVED` plus any
lowercase 64-hex `certificate_sha256`; it never opens the claimed file.
`proof_rows()` (lines 106-120) checks only nonempty unique positive
`source_index` values. Consequently PB4 relation rows, coface rows, M,
kernel/core/NFI, face-core, fibers, and GT-pair rows can be fabricated with
arbitrary content and an arbitrary digest. The pentagon path independently
evaluates the supplied `dtilde_word` (lines 653-662), but its source/formula
and replay certificates remain shape-only. `load_finite()` likewise trusts
the 158 booleans and independent receipt rather than re-evaluating every
relator word. This is a concrete receipt-only forgery route, not a proof of
the bridge.

Added the independent, producer-free hardening contract/checker:

    search/check_d972_b4_typed_promotion_hardened_v1.py
    search/d972_b4_typed_promotion_hardening_manifest_v1.json

The checker requires a positive receipt to bind an evidence-manifest file,
ten per-gate certificate files, and a separate marked-rho derivation file.
It rejects absolute/parent-escaping paths and symlinks, reads each file,
recomputes every byte SHA, collection digest, and per-row digest, requires
the exact independent row counts (158/5/1/972/5 as appropriate), and checks
typed signed-word replay assertions instead of bare flags. The marked-rho
file must carry `meaning_version=marked-F2-M-rho-v1`, the exact current
F2/M/rho/cofaces/S4_core/fiber972/settled/onto/actual_Dtilde marker set,
the frozen rho words and rho digest, six derivation rows, and a recomputed
derivation digest. Receipt certificate bindings must equal the SHA of the
actual staged files; a self-declared hex string is insufficient.

The checker intentionally does not claim that an evidence row's mathematical
`claim` is formally proved: it closes the receipt-only forgery and stale-rho
binding holes, while the replay artifact itself remains subject to the
independent mathematical checker. Old typed receipts lacking the evidence
manifest/marked-rho sidecar therefore become UNKNOWN, never A.

Type correction: `M=K^(9) intersection N_S4` is PB3/PB3-NFI data. The
hardening contract names that entry `m_pb3`, requires object type
`PB3_NFI_M`, and rejects both `B4_stable=true` and `b4_stable=true` on it.
The B4-normal object is a distinct `b4_refinement` entry, typed
`PB4_B4_REFINEMENT`, built from the five coface images and separately bound
in both receipt and evidence manifest. A legacy `M_binding.B4_stable` field
is rejected before any evidence is considered; it cannot be used as a B4
normality certificate.

`search/d972_dovetail_sharded_gap_run_v1.g` now runs this hardening checker
after the existing inline typed gate and before plan/runtime execution. A
nonzero hardening exit writes `TYPED_PROMOTION_HARDENING_STOP`; the final
`A_TERMINAL_SEALED` branch additionally requires hardening exit 0. The
driver receipt records the hardening exit and checker/manifest SHA-256s.
There is no workflow/dispatch/commit change.

Minimal adversarial fixtures are built into the checker self-test: a fake
positive receipt with all ten PASS rows, arbitrary 64-hex values, and a
nonidentity defect is rejected for missing evidence; a manifest-shaped fake
is rejected for the missing exact entry/marked-rho bundle.

Static checks (no GAP):

    python -B -m py_compile search/check_d972_b4_typed_promotion_hardened_v1.py
    python -B search/check_d972_b4_typed_promotion_hardened_v1.py --self-test
      HARDENING_SELFTEST_PASS receipt_only_forgery=covered marked_rho=required m_type_confusion=covered
    python -B -c "import json; json.load(open('search/d972_b4_typed_promotion_hardening_manifest_v1.json'))"
      MANIFEST_JSON_PASS

Current SHA-256 (uncommitted; parent must stage/commit atomically):

    d972_dovetail_sharded_gap_run_v1.g
      b1e856a769e3a169ef928e78d053551ffad876ef54c0b693fc091c7bf9f6f4c6
    check_d972_b4_typed_promotion_hardened_v1.py
      846d9a99cc2ee95408ef023354457397b39e4ac2305ad27bea730b0390b6c9d3
    d972_b4_typed_promotion_hardening_manifest_v1.json
      d0e1230ee423c118954fda06a61d5337c217aef86743b77b95f77c4f87696586

## dispatch recipe

まず GAP/producer を起動しない preflight：

    gh workflow run gap-run.yml --ref <bundle-commit> -f script=search/d972_dovetail_sharded_gap_run_v1.g -f preamble='D972_SHARD_ADAPTER_SELFTEST:=1;;' -f out_dir=search/certs -f timeout_min=10 -f with_pquot_packages=false

trusted bundle と DMTCP 4.2.0 が同じ <bundle-commit> に存在すると親が
確認した後だけ、SELFTEST:=0 と timeout_min=330 に変えて 1 shard を
実行する。with_pquot_packages=false のままでよい。artifact 名は既存
workflow 固定の gap-run-out で、回収対象は少なくとも

    ci/out/d972_dovetail_sharded_gap_run_v1.json
    ci/out/d972_dovetail_sharded_gap_supervisor.log
    ci/out/d972_dovetail_sharded_gap_checker.log
    ci/out/d972_dovetail_sharded_gap_runtime_v1/

である。現在は bundle 不在なので actual dispatch は推奨しない。

## 検査結果

ローカル GAP は実行していない。軽量な Python/static 検査だけを行った。

    python -B -m py_compile search/d972_dovetail_sharded_v3.py search/check_d972_dovetail_sharded_v3.py search/d972_dovetail_shard_plan_v1.py search/d972_b4_typed_promotion_v1.py
      rc=0
    producer --self-test
      SELFTEST_PASS schema=d972-dovetail-sharded-state/v3 gap_overlap_missing_duplicate_tamper=covered
      rc=0
    checker --self-test
      SELFTEST_PASS schema=d972-dovetail-shard-final-seal/v3 suffix_gap_overlap_missing_duplicate_tamper=covered
      rc=0
    shard_plan --self-test
      SELFTEST_PASS schema=d972-dovetail-shard-plan/v1
      rc=0
    typed promotion --selftest
      TYPED_PROMOTION_SELFTEST_PASS checks=9 promoted_status=B4_A_TYPED_FINITE_PROMOTED global_status=GLOBAL_SURVIVAL_UNKNOWN
      rc=0

GAP source の固定文字列 decode/literal audit は 93 supervisor lines、
8,547 chars、inline Python の typed-gate/source-run 両方の syntax PASS。
QUIT 実行、workflow 書換え、commit/push/dispatch はない。

Calibration run 31954675447 の coset-cap はこの adapter の A には流用
せず、既存方針どおり UNKNOWN として扱う。
