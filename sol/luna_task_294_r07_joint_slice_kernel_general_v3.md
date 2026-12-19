# Luna task 294 — R07 joint-slice kernel general v3

依頼者: Sol / 2026-08-28

## 0. 役割と変更可能範囲

task293 v2 は基準例が通らず、actual ABI に必要な複数 seed/action も表現できないため不採用。
次の新しい v3 五ファイルだけを作ること。

1. search/d972_r07_joint_slice_kernel_general_v3.py
2. crosscheck/check_d972_r07_joint_slice_kernel_general_v3.py
3. search/d972_r07_joint_slice_kernel_general_gha_driver_v3.g
4. search/certs/d972_r07_joint_slice_kernel_general_selftest_v3_20260828.json
5. sol/luna_reply_294_r07_joint_slice_kernel_general_v3.md

他ファイルを変更しない。Python/Node/GAP/GHA/network/git は実行しない。producer も通常の
複数行形式で書き、一行へ圧縮しない。

## 1. v2 の確定した baseline failures

必ず次を直す。

1. checker の left_kernel は全非零核元を列挙するが、返却する
   left_kernel_dim に len(all_nonzero_kernel) を使っている。二次元核では 8 となり、
   fixture の期待値 2 と矛盾する。次元は rank(all_nonzero_kernel) または
   exact log_3(total_kernel_cardinality) で計算する。
2. checker replay は computed terminal と case terminal だけを比較し、receipt terminal を
   比較しない。receipt terminal を変える mutation が通り得る。
3. parent replay は parent index/action name の範囲しか見ず、親 theta に指定 action を作用
   させて当該 theta を再現していない。
4. receipt の Hd1 内容は読まれず、Hd1_rank だけが比較される。
5. kernel dimension 0 の合法ケースを receipt_kernel truthiness で拒否してはならない。

## 2. actual-ready plural ABI

一つの theta_seed と、全 generator が同じ行列を持つ v2 ABI は廃止する。各 case は

- theta_seeds: 一個以上の seed vector の配列
- actions: 一個以上の object の配列。各 object は name と、固有の
  theta_matrix、z_matrix、eta_matrix を持つ
- action_order_binding: action name の順序
- D, O, C, target

を持つ。各 action について個別に invertibility と

  D A_theta = A_Z D
  O A_theta = A_Ehat O

を検査する。二つ以上の互いに異なる action matrix を持つ fixture case を最低一つ置く。
二つ以上の seed を持ち、一方が既存 joint span に従属し他方が rank を増やす fixture case
も最低一つ置く。

queue は全 seed から開始する。seed 行の ancestry は
kind=seed, seed_index=i, parent=null。action image 行は
kind=action, parent=<accepted row index>, action=<name> とする。
候補は現在の joint row (D theta, O theta) span の rank を厳密に増やす場合だけ受理・enqueue
する。従属行から先を展開しない。resource cap 時は UNKNOWN_RESOURCE で complete を宣言しない。

## 3. independent closure and ancestry replay

checker は producer/helper を import せず、seed order と action order を逆にして rank-based
closure を再構成する。producer/checker basis は literal order で比較せず、rank と二方向
span containment で比較する。

ただし receipt の各行自身は完全に replay する。

- seed row の theta は指定 seed_index の literal seed と一致する。
- action row の theta は receipt parent theta へその action の theta_matrix を作用した値。
- 全行で z=D theta、eta=O theta、flat=(z,eta) を再計算して一致する。
- parent はそれ以前の受理行を指し、action name は実 action roster に属する。
- receipt の accepted rows 自体も順に rank を一つずつ増やす。

## 4. kernel basis, full enumeration, Hd1

producer は C eta 行の left nullspace の独立 RREF basis のみを receipt に返す。
checker の toy 全列挙は別実装の全核元集合として用い、以下を全て検査する。

- dimN = rank(all_nonzero_kernel_vectors)。核が零なら dimN=0。
- total kernel cardinality = len(all_nonzero_kernel_vectors)+1 = 3^dimN。
- receipt basis は独立で長さ dimN。dimN=0 の空 basis も合法。
- receipt basis の各元は核に入り、その span は全列挙核と一致する。
- 各 basis coefficient から theta_a, h_a=D theta_a, eta_a=O theta_a を再構成し、
  C eta_a=0 を確認する。
- receipt Hd1 と checker Hd1 は rank と二方向 span containment の両方で一致する。

MEMBER receipt は combined coefficient ancestry と combined theta の両方を持ち、closure rows
から再合成した theta、D theta=target、C O theta=0 を checker が確認する。
NONMEMBER dual は全 checker Hd1 を消し target で 1。computed terminal、case expected terminal、
receipt terminal の三者を一致させる。

## 5. five cases and literal expectations

従来の五つの意味を保つ。

1. nonzero Hd1 MEMBER
2. same Hd1 outside target NONMEMBER
3. zero Hd1 / zero target MEMBER
4. zero Hd1 / nonzero target NONMEMBER
5. nonzero occurrence combination が C 後に cancel して nonzero Hd1 MEMBER

各 case に closure rank、kernel dimension、Hd1 rank、terminal、MEMBER coefficient/theta または
NONMEMBER dual の literal expected value を置く。少なくとも一 case は plural seed canary、
少なくとも一 case は二つの異なる action canary とする。可能ならいずれか一 case を
kernel dimension 0 canary にする。ただし五つの意味を壊すなら、typed guard として別に置く。

## 6. honest independent mutations

producer が mutation 成否を自己申告する必要はない。load-bearing mutation oracle は checker
だけが所有し、raw fixture owner と receipt owner を分ける。

raw fixture mutations:

- field modulus
- one literal seed
- each of two distinct action owners: theta/z/eta matrix
- D/O/C entry
- action order
- premature C
- target

receipt mutations:

- seed_index ancestry
- parent/action ancestry
- one row theta while keeping vector lengths legal
- an independent kernel-basis row with legal length
- Hd1 content with unchanged claimed rank
- MEMBER combined coefficients/theta
- NONMEMBER dual with legal length
- terminal

各 mutation は seal を更新し、checker が実際に読む field を変える。shape error だけで済ませず、
少なくとも action/map mutation の一部は duplicate binding も整合的に更新して
invertibility/equivariance/replay の semantic gate で拒否させる。各 owner の changed field と
named observed gate を verdict/reply に記録する。unconditional false、未読 hint、terminal 代用は禁止。

## 7. driver and production boundary

driver は ASCII only、StringFile/HexSHA256 pin、bash set -euo pipefail、python3、stale rejection、
producer/checker exact sentinel、receipt/verdict seal、mutation attempted=rejected を強制する。
driver 自身の raw self-SHA は持たず、path/schema/version identity と外部 commit SHA 記録を使う。

PRODUCTION は actual typed matrices 未配置なので typed STATIC_BLOCKED。SELFTEST を A5 actual、
A6、lift、fake、Ihara と数えない。

## 8. reply

五ファイルの bytes/SHA、未実行、plural seed/action canary、各 case の期待値、kernel cardinality
と dimension の区別、全 mutation の owner/field/gate、production boundary を報告する。
