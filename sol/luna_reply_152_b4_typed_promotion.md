# Luna reply 152 — B4 typed finite-promotion lane

## 判定

固定した U = F6 / <<158 relators>> の IdRel all-pass は B4-B ではない。
旧 driver が出す B4_B_DIRECT_LOGGED_TERMINAL は入力専用の歴史的 status として
扱い、今回の versioned normalizer は次へしか写像しない。

* LOCAL_972_NORMS_REPLAY_CERTIFIED
* global_status = GLOBAL_SURVIVAL_UNKNOWN

PB4 の型付け、5 本の coface、M、kernel/core、isolatedization/NFI、
source/target の全 fiber、実際の D-tilde、original-2008 B4 の GT-pair が一つでも
欠ければ UNKNOWN_* で停止する。SAT、low-index、有限 quotient all-pass は promotion
条件ではない。

## 追加した versioned files

1. search/d972_b4_u_idrel_local_status_v2.py
   * schema/status は line 31。
   * legacy receipt を独立 F6 checker で再検査してから local status に写す
     classify/normalize は lines 100--215。
   * GAP 非零、checker timeout/reject、partial stage はすべて UNKNOWN。
   * fixed-U scope の PB4/coface/M/fiber/global/cofinal/genuine/Ihara flags は
     false で固定。

2. search/d972_b4_typed_promotion_v1.py
   * canonical F6/158、rho、972 key/roof、486 duplicate map の再構成は
     lines 216--325。
   * finite permutation image と rho^5/158-relator independent-check binding は
     lines 326--398。
   * PB4/U relation bridge, five cofaces, M は lines 415--495。
   * finite normal B4-stable kernel、target-preserving core、isolatedization または
     完全な NFI/non-lift alternate route は lines 496--539。
   * B4-VAC face-core avoidance gate は lines 540--564。
   * source/target full fiber は exact keys、duplicate map、all-row non-lift を要求
     lines 566--606。
   * D-tilde は旧 reverse-rho norm から推測しない。bridge が paper の実 D-tilde
     formula を F6 word に bind し、独立 checker がその F6 word を image に直接
     評価する lines 607--670。
   * original 2008 B4 の hexagon x2 + pentagon + onto + representative
     independence は lines 671--687。
   * ordered fail-closed promotion は lines 688--761。全 finite gate と非自明
     defect のときだけ B4_A_TYPED_FINITE_PROMOTED、global は常に UNKNOWN。

3. search/d972_b4_typed_promotion_schema_v1.json
   * canonical/finite/bridge input contract と ordered gate codes は lines 36--76。
   * positive status は line 78、global unknown pin は line 92、禁止 status は
     lines 93--99。

既存の v1/v3 producer、checker、reply 152 は変更していない。旧 producer の
legacy status を直接 final artifact にしないことが dispatch 上の必須条件である。

## typed promotion theorem (receipt implication)

次の全てが独立 receipt で PROVED なら、checker の positive status は
「この finite target における typed original-B4 A witness」と解釈できる。

1. canonical source SHA と F6 six generators/158 relators、canonical rho、
   972 exact rows、486 unique norms、target keys と duplicate map が一致する。
2. six generator images が finite permutation image を作り、rho^5 と全 158
   relator images が identity。finite-image independent checker の source/checker
   SHA も一致する。
3. six U generators の PB4 images、PB4 relator presentation、全 158 relation
   replay があり、U image が単なる同数の quotient でない。
4. A.18 の 5 coface mapsそれぞれについて generator images、relation
   preservation、5-map compatibility がある。N_PB3 は N∩PB3 と同一視しない。
5. M の定義、5-face inverse-image/intersection、normality と B4-stability が
   explicit に bind される。
6. kernel は finite/normal/B4-stable、core construction は target を保存する。
   isolatedization が全 roof を閉じるか、同等に target NFI と complete
   non-lift が成立している。孤立性を単なる一つの settled 計算で代用しない。
7. source/target の両 fiber を 972 keys 全件で列挙し、exact duplicate map と
   all-row non-lift を再生する。count=972 だけでは通過しない。
8. bridge が paper の実 D-tilde formula を canonical row/key から PB4/F6 word
   へ写し、独立 checker がその image permutation と defect を一致させる。
   ここでは旧 exact_norm の reverse-rho construction を D-tilde と仮定しない。
9. Definition 2.6/2.9 の original-2008 B4 framework で hexagon 2 本、pentagon、
   onto、representative independence を確認する。2401 の gentle/B3 型を代用しない。

このとき finite image の D-tilde が identity でないことから、その target window
で B4 pentagon A-side の typed witness が得られる、というのが
B4_A_TYPED_FINITE_PROMOTED の意味である。これは global genuine の名前ではない。

## global blocker

Corollary 3.13 の genuine criterion は全ての K <= N in NFI_PB4(B4) での
survival であり、一本の finite target、fixed U all-pass、または一つの
isolated windowから cofinal compatible family は出ない。したがって本 lane は
cofinal/genuine/Ihara を自動的に昇格しない。arithmetic-image separation と
Ihara counterexample も別 receipt が必要である。

現在 repo にある finite-image/probe artifacts は typed bridge と independent
checker sidecar の全フィールドを持たず、次の実入力が未提出である。

* PB4 presentation/U relation replay の semantic map。
* 5 coface mapsと全 compatibility。
* N~ = intersection d_i^{-1}(M_sym) の finite normal B4-stable kernel/core
  certificate（isolatedization または完全 NFI/non-lift）。
* source/target 972 fibers と non-lift の full certificate。
* PENT-FORM の実 D-tilde word/formula digest と finite nonidentity。
* original B4 GT-pair の hexagon/onto/representative-independent receipt。

face-core route は、canonical d0 と rho orbit の全 25 compositesを使い、
M の S5 relabeling が不足する時は finite symmetry core M_sym を先に取る。
単純な d∘j=id retractionだけで M stability を推論する経路は採用しない。
この構造証明と D-tilde/fiber receipt が本番 A の次の blocker である。

## urgent face-core audit: STOP for the N0 route

The face-core target is not an A witness.  The cited feasibility note states
the B4-VAC theorem at docs/notes/b4_direct_adjudication_feasibility_v1_2.md:82-101:
for the two natural windows ker(tilde psi) and N_core, equation (2.20) is
identically true for every charming f, while the final characteristic window
remains unknown.  The independent rederivation and four-coordinate table
are recorded at docs/notes/b4_theorem_check_v1.md:102-113, and its
charming (I)/(3.10) descent at lines 265-284.  The unconditional PENT-FORM'
at feasibility-note lines 153-159 identifies
(2.20) with the actual D-tilde word, so this is an audit of the actual defect,
not the older reverse-rho norm.

Independently, the supplied A.18 deletion table was checked in F2 notation.
Write X=x^-1 and Y=y^-1.  In the column order
phi123, phi12_3_4, phi1_23_4, phi1_2_34, phi234, the five composites
d_i phi_j are

    d0: (x,y), (X,1), (Y,1), (x,y), (y,1)
    d1: (1,y), (y,x), (1,Y), (1,X), (y,x)
    d2: (y,1), (1,1), (y,x), (y,x), (1,1)
    d3: (y,x), (Y,y), (X,X), (y,Y), (x,y)
    d4: (1,1), (x,y), (x,y), (1,1), (1,y)

The D-tilde factors occur in the order
phi12_3_4, phi1_2_34, phi234, phi1_23_4, phi123, with the first two
inverted (the first two are the inverse product from (2.20)).  Using the
SPH/ABS substitutions from PENT-FORM' gives the following literal products,
where each displayed f(U,V) means substitution in the free group:

    d0(Dtilde) = f(X,1)^-1 f(x,y)^-1 f(y,1) f(Y,1) f(x,y)
    d1(Dtilde) = f(y,x)^-1 f(1,X)^-1 f(y,x) f(1,Y) f(1,y)
    d2(Dtilde) = f(1,1)^-1 f(y,x)^-1 f(1,1) f(y,x) f(y,1)
    d3(Dtilde) = f(Y,y)^-1 f(y,Y)^-1 f(x,y) f(X,X) f(y,x)
    d4(Dtilde) = f(x,y)^-1 f(1,1)^-1 f(1,y) f(x,y) f(1,1)

Thus every d_i(D-tilde(f)) is a product of five terms each of
which is one of: f(x,y), f(y,x), or a one-variable substitution.  For
charming f in [F2,F2], every one-variable substitution freely reduces to
the empty word because both exponent sums vanish.  The remaining identity
and swapped terms cancel in the displayed products; the d3 residual
f(x,y) f(y,x) is 1 modulo M_F by the charming (I)/(3.10) relation.
Consequently all five d_i(D-tilde(f)) reduce to 1 in Q0.  This is the
explicit B4-VAC vacuum, not a nontrivial defect.  It does not assert that
each roof representative f itself lies in M_F.

Therefore the promotion script now has an ordered
UNKNOWN_FACE_CORE_VACUOUS gate.  Any future positive bridge must prove that
its target is not N0, is a strict/different target, and includes a paper
certificate that the charming vacuum was avoided.  The present repository
has no such bridge, so no B4-A, B4-B, global genuine, or Ihara claim is made.

## GHA dispatch contract

### 1. fixed-U local receipt

GHA の GAP preamble は既存 IdRel source に次の binding を与える（絶対 path は
runner 上の checkout path）。

    D972_B4_IDREL_INPUT := "/workspace/search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
    D972_B4_IDREL_WORDS := "/workspace/search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
    D972_B4_IDREL_OUTPUT := "/workspace/artifacts/u-legacy.json";;
    D972_B4_IDREL_MAX_PASSES := 0;;
    D972_B4_IDREL_MAX_RULES := 20000;;
    D972_B4_IDREL_MAX_LOG_LENGTH := 8192;;
    D972_B4_IDREL_MAX_CONJUGATOR_LENGTH := 16384;;
    D972_B4_IDREL_MAX_LOG_LETTERS := 200000;;
    D972_B4_IDREL_MAX_REDUCED_LENGTH := 4096;;
    D972_B4_IDREL_MAX_WALL_MS := 1800000;;
    Read("/workspace/search/d972_b4_u_idrel_direct_logged_sharded_v3.g");;

Then run the postprocessor/checker on GHA:

    python search/d972_b4_u_idrel_local_status_v2.py --receipt artifacts/u-legacy.json --output artifacts/u-local.json

For a pass-1 attempt change only D972_B4_IDREL_MAX_PASSES; external GAP returncode,
checker returncode, and local status must all be checked. Direct legacy status is never
the final artifact.

### 2. typed finite promotion

The typed finite-image JSON must use d972-b4-finite-image/v2 plus the independent
checker sidecar required by the schema; the bridge must use
d972-b4-typed-bridge/v1. Dispatch:

    python search/d972_b4_typed_promotion_v1.py \
      --input search/certs/d972_b4_p2_magnus_input_v2_20260816.json \
      --words search/certs/d972_b4_word_key_artifact_v1_20260816.json \
      --finite-image artifacts/typed-finite-image.json \
      --bridge artifacts/typed-b4-bridge.json \
      --local-receipt artifacts/u-local.json \
      --output artifacts/typed-promotion.json

Exit 0 means only B4_A_TYPED_FINITE_PROMOTED; exit 2 is UNKNOWN. No production GAP or
large local Python run was performed in this turn.

## hashes and selftests

Pinned canonical input is
c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9; word artifact
file SHA is 564a921be8114bde963f679c121e8d9aa90e148c65e95e393874fcba843e9f9;
word canonical rows SHA is 283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930.

New file SHA256:

* search/d972_b4_u_idrel_local_status_v2.py:
  0d2bc6db1db08185ae1769b97ef033e5a68ce9d1320a742816a94f6834d9f83e
* search/d972_b4_typed_promotion_v1.py:
  d3f3eda2b6f098d2f1d5eca863cf90145b9f996074ef150d8eb6ee5e7b08ff0e
* search/d972_b4_typed_promotion_schema_v1.json:
  6d4eb0f9e10c2860eab888446fbc3f55b25e32b9c2ec3d6825db55dd88dc85be

Commands run:

    python -B -m py_compile search/d972_b4_u_idrel_local_status_v2.py search/d972_b4_typed_promotion_v1.py
    python -B search/d972_b4_u_idrel_local_status_v2.py --selftest
    python -B search/d972_b4_typed_promotion_v1.py --selftest

Results:

    LOCAL_STATUS_SELFTEST_PASS checks=5 global_status=GLOBAL_SURVIVAL_UNKNOWN
    TYPED_PROMOTION_SELFTEST_PASS checks=9 promoted_status=B4_A_TYPED_FINITE_PROMOTED global_status=GLOBAL_SURVIVAL_UNKNOWN

No production GAP, finite-image search, or B4 A/B claim was made.
