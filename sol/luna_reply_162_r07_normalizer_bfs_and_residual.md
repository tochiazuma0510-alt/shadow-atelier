# READ THIS FIRST — v2 supersedes the rho/coface derivation below

The frozen v1 derivation incorrectly identified the cyclic rho norm with the
literal A.18 pentagon.  See **“IMPORTANT v2 supersession”** at the end of this
file.  Direct literal replay nevertheless keeps the same `C5`; its current
grade is producer **candidate**, not cross-checked or verified.

# Luna reply 162 — R07 filtered-affine degree-five reconstruction

Date: 2026-08-25  
Role: mechanical **PRODUCER only**  
Authoritative mail: `sol/luna_task_162_r07_filtered_affine_repair_v9.md`  
Status: **candidate** (`cross_checked=false`, `verified=false`)

結論を先に書く。v9 で撤回された `beta_5=D5(F5)` は使用せず、literal group-level residual を class-5 NQ から再構成した。その actual residual に対して

```text
t = 1,  n = 1,  C5 = (313599,2,-1,-2,0,1)
D5(C5) = -beta5(actual)
```

を得た。さらに finite mark を消す明示的な 796-letter `u6 in gamma_6(F2)` を付けた literal word `c5` を作り、二つの hexagon と ordered pentagon を class 5 で直接 replay した。producer terminal は

```text
R07_D5_P3_SATURATION_PASS
R07_D5_LITERAL_SCALAR_LIFT_PASS
```

である。ただし、独立 checker の residual/matrix/relation 全比較はまだ完了していないため、これは producer candidate であり cross-checked へは昇格させない。degree 6 は homogeneous rank gate までで、actual affine residual は `AFFINE_BETA6_PENDING` である。

## 1. v9 §1 — homogeneous D5 の freeze

基底順は source

```text
XXXXY, XXXYY, XXYXY, XXYYY, XYXYY, XYYYY
```

で、target はこの順の theta 6 行、tau 6 行、3-letter Lyndon `A,B,C` の pentagon 48 行、2-letter Lyndon `X,Y` の pentagon 6 行である。従って `D5` は `66 x 6`。

```text
D5 integral SHA256 = 08d9613ba56608afae3f0b08b6b106bd5ca7bdf293b1c33e84e2f6c6bc7767b6
D5 mod-3 SHA256   = 35b39c287f3a072813f865039fdeccc89414a0ec72a90ce0891b4582ba9e5b84
rho-orbit SHA256  = c4fe2ae902b99ad0426548a6d2204f1ac802d44c4f9905210ece09746b10f5e9
```

Exact ranks:

```text
rank_Q(1+theta)                 = 3
rank_Q(1+tau+tau^2)             = 2
rank_Q(stacked hexagons)        = 4
rank_Q(D5)                      = 5
nullity_Q(D5)                   = 1
rank_F3(D5 mod 3)               = 5
nullity_F3(D5 mod 3)            = 1
normalized kernel_F3            = (1,1,0,2,2,2)
```

Canonical mod-3 unit minor:

```text
rows  = [0,1,2,8,19]
cols  = [0,1,2,3,4]
labels= theta:XXXXY, theta:XXXYY, theta:XXYXY,
        tau:XXYXY, pent:n:AABAC
det_Z = 2, det_F3 = 2.
```

`1+rho+...+rho^4` の加算順を逆転する mutation は associated graded の可換加法で同じ和になるので `EXPECTED_INERT` である。そこには偽の digest change を要求していない。

## 2. v9 §2 — false calibration の撤回

Literal base は長さ 1114。Magnus/BCH の Lyndon 座標は

```text
degree 1 = (0,0)
degree 2 = (0)
degree 3 = (1,-1) = [X+Y,[X,Y]]
degree 4 = (0,0,0)
F5       = (-3763199/12,-1/6,-1/3,1/6,-1/2,-1/12).
```

この rational `F5` を integral Hall coordinates と同一視していない。特に旧式

```text
beta_5(1,0) = D5(F5(0))
```

は producer code/cert から literal residual の名前として撤回した。保存したのは `D5(F5)` という **homogeneous linear term** だけであり、actual residual には非零の filtered affine term `A5(h3)` がある。cert は exact rational 66-vectorとして

```text
actual beta5 = A5(h3) + D5(F5)
```

を保持する。

Actual residual を構成した後の covariance addendum も replay した。`d_b=f0^-1 fb` の degree-5 Hall class は

```text
Delta_-1 = (-268800,0,0,0,0,0)
Delta_+1 = (-985600,0,0,0,0,0),
```

で、いずれも integral。literal correction law により

```text
beta5(1,b)-beta5(1,0)=D5(Delta_b)
```

となる。今回は word-length optimization に `b` を使用していない。`n=-8,1,10,19` については centered class-5 defect の power law `beta5(n,0)=n beta5(1,0)` と exact marked power replay を行った。

## 3. v9 §3 — literal integral residual と basis conversions

### 3.1 F2 の二 hexagon

Free `F2/gamma_6` を GAP/NQ で直接構成し、defect words を PC collect した。Hall-to-PC full matrixは `14 x 6`。degree-5 の選択行 `8..13` の determinant は `+1` で、forward/inverse の両行列と両 round-trip を cert に保存した。

```text
beta_theta_5 = (-313600,0,-1,0,-1,-313600)
beta_tau_5   = (0,-940800,313600,940800,627200,0).
```

### 3.2 center-removed K(0,5) の ordered pentagon

Factor order は固定して

```text
rho^4(f0) rho^3(f0) rho^2(f0) rho(f0) f0.
```

K(0,5) class-5 NQ は 95 PC generators、Hirsch length 94。PC generator 69 の relative order が 2 で非自明 power relation を持つため、48 個の `A,B,C` Hall columns と 6 個の `X,Y` Hall columnsに

```text
2 e_69 - Exponents(pc_69^2)
```

を第55 columnとして加えた。degree-5 rows `40..94` の augmented `55 x 55` matrix は

```text
det = -1, absolute index = 1,
relation rewrite coordinate = -627202.
```

Forward, inverse, full PC vectors, determinant、および両 round-trip は frozen cert にある。actual ordered-pentagon Hall coordinates は

```text
(627200,627200,-940800,-627200,-2822400,-940800,
 313600,-313600,940800,1254400,2195201,940800,
 940800,313600,3763201,2822399,2822399,940800,
 627201,313602,2195202,627200,-313601,-313600,
 0,-1568000,-313600,-627201,-1568000,-940799,
 -1254401,-313600,1254400,627201,-1568000,-1254398,
 -3763198,-1254399,-1881599,-1881599,-1254399,-313600,
 627200,-940800,313600,940800,627201,-313600,
 -313600,0,-1,0,-1,-313600).
```

Joint actual residual digest:

```text
ca5de401f46ab04a05b6eeab791fc0d3e39002eaf8348af3d1f21444115ae372
```

Class-4より下の PC coordinates は二 hexagon と ordered pentagon の全てで zero。center-removed model から PB4 への使用は v12 の central-intersection paper proof を前提にしている。

Schema erratum: frozen cert の key
`integral_basis_conversions.K05_center_removed.lower_central_factor_ranks_1_through_5`
には名前とは違って raw GAP factor lists が入っている。各 list の length が正しい ranks
`[5,4,10,21,54]` である。これは残差、変換、solve、word のいずれにも影響しない。

## 4. v7 §4 / v9 §4 — full Lambda5, Lambda6

Finite marked image `A=G36 x PSL(2,8)` で source words を保持しながら lower-central normal closure を degree 7 まで作った。各 degree-5 Lyndon word `w_i` に対して、その finite mark の逆を持つ literal `v_i in gamma_6(F2)` を求めたので

```text
w_i v_i in ker(q) intersect gamma_5(F2),
[w_i v_i] in gr_5(F2) = [w_i].
```

従って six basis vectors 全てが `Lambda5` に入り、

```text
Lambda5 basis = I6, HNF = I6, det = index = 1.
```

六つの source word lengths は

```text
[632,640,388,662,406,550]
```

で、個別 digest と全 ExtRep digest

```text
1e4ba8f557fc2aeaf0f0589afc6ae53beef0ac1d198bdc8ac7d7018a6b365c74
```

を cert に保存した。

同じ構成を degree 6 / gamma 7 で行い、basis

```text
XXXXXY, XXXXYY, XXXYXY, XXXYYY, XXYXYY,
XXYYXY, XXYYYY, XYXYYY, XYYYYY
```

に対して

```text
Lambda6 basis = I9, HNF = I9, det = index = 1.
```

九つの source word lengths は

```text
[1196,1256,588,1270,894,286,1388,870,1242]
```

で、全 ExtRep digest は

```text
28309105ffa0ff3797613676fba5acf97a3324a2b830b6e37207abdcec2eb300.
```

## 5. 追加小ゲート — exact marked quotient Q の LCS

Producer Python tuple/permutation BFS は

```text
|gamma_r(G36)|, r=1..7
= [23328,1458,729,729,729,729,729].
```

`PSL(2,8)` は order 504 の perfect factor なので、`A=G36 x PSL(2,8)` では

```text
|gamma_r(A)|
= [11757312,734832,367416,367416,367416,367416,367416].
```

GAP の literal marked-word lower-central construction も producer 側でこの `A` 列を返した。外部 `C3` は abelian で `gamma_2` から消えるが `gamma_1` には factor 3 を与える。従って full

```text
Q = (G36 x PSL(2,8)) x C3
```

について

```text
|gamma_r(Q)|, r=1..7
= [35271936,734832,367416,367416,367416,367416,367416],
|gamma_r(Q):gamma_{r+1}(Q)|, r=1..6
= [48,2,1,1,1,1].
```

特に `gamma_3(Q)` から安定し、`gamma_5(Q)=gamma_6(Q)=gamma_7(Q)`。checker の `35,271,936` と、途中の producer 値 `11,757,312` の差は、後者が `A` のみで外部 `C3` を省略していたためである。

## 6. Smith solve と literal c5

`Lambda5=Z^6` のもとで `D5` の nonzero Smith invariants は

```text
[1,1,1,1,1].
```

従って image は rational column lattice 内で saturated、`T5` は trivial、actual class `alpha5` の order は `t=1`、3-primary part は zero。最小の

```text
n > 0, n = 1 mod 9, n = 0 mod t
```

は `n=1`。Exact solve は

```text
C5 = (313599,2,-1,-2,0,1),
D5*C5 = -beta5(actual)
```

で coordinate-by-coordinate zero residual を再生した。

Literal SLP は標準 Lyndon group commutator convention `[a,b]=aba^-1b^-1` で

```text
c5_raw = XXXXY^313599 * XXXYY^2 * XXYXY^-1
         * XXYYY^-2 * XYXYY^0 * XYYYY,
c5 = c5_raw * u6,
u6 in gamma_6(F2).
```

ここで `u6` は finite mark exactification tail。checker へ渡せる helper 非共有形式は frozen cert の

```text
literal_filtered_affine_repair.literal_C5_source_word.gamma6_tail_expanded_signed_word
literal_filtered_affine_repair.literal_C5_source_word.gamma6_tail_ExtRep
```

にある。再生可能な pins は

```text
u6 length                         = 796
u6 canonical signed JSON SHA256  = 937ce63d85d9c6ab5e9dd5918e00ffd8348ba3ba8ba2def66aa3c98a8bc95c0e
normal-record combination ExtRep = [15,4,1,-3,41,1,1,-1,2,1,6,-1,13,-1,8,1].
```

Producer-side finite replay:

```text
mark(c5_raw):
  G36 = ((16,0),(12,0),(4,0))
  PSL = (0,5,2,6,1,7,4,8,3)       # zero-based one-line
  C3  = 0

mark(u6):
  G36 = ((20,0),(24,0),(32,0))
  PSL = (0,4,2,8,6,1,3,5,7)
  C3  = 0.
```

これらは互いに exact inverse で、両方の order は 63。従って `q(c5)=1`。この producer tail freeze の後に受け取った checker の raw mark は上記と一致したが、これは full residual/relation comparison ではないので全体を cross-checked とはしない。

Expanded word pins:

```text
c5 SLP SHA256                    = 99e9f230d12807d7c9defd2d7e4e3f062c0797f04a29edf2070d4cb4883bf52e
c5 freely reduced length         = 10,036,136
c5 expanded SHA256               = 677274766aba94c5c74b90897697c2fa758847b5520662671def9bf3ec491a73
f0*c5 freely reduced length      = 10,037,248
f0*c5 expanded SHA256            = 57b7f331681c4ddd4b450992636f24006e6dfcfe93b5018f5f3f9b39154406df.
```

## 7. v7 §§1–2,6 — literal replay gates

Exact marked base replay gives

```text
q(f0) = (g07,identity_PSL,0_C3),
g07 = ((4,0),(32,0),(0,0)), ord(g07)=9.
```

`n=-8,1,10,19` の全てで `q(f0^n)=q(f0)`。`c5` は exact kernel word なので `q(f0*c5)` も同じ R07 mark。

Class-5 NQ で literal words を再評価した結果:

```text
corrected theta hexagon             = identity
corrected tau hexagon               = identity
corrected ordered K(0,5) pentagon   = identity
```

である。Pentagon correction の ordered factors は

```text
rho^4(c5) rho^3(c5) rho^2(c5) rho(c5) c5.
```

また `f0` の exponent sums は zero、`c5 in gamma_5` なので `f0*c5 in [F2,F2]`。unit は `lambda=1`、charming は corrected theta replay、class-5 nilpotent quotient の onto は induced endomorphism が abelianization 上 identity であることから従う。有限 `Q` 側でも生成 projection orders `23328,504,3` を直接 replay し、Goursat で full `Q` onto とした。

従って producer candidate としてのみ

```text
R07_D5_LITERAL_SCALAR_LIFT_PASS
```

を出す。

## 8. v7 §8 / v9 §5 — degree 6 continuation

Large-prime matrixを import せず homogeneous `D6` を再構成した。

```text
shape        = 143 x 9
rank_Q       = 9
rank_F3      = 9
matrix SHA   = fadcfe12a1ba9d5d7aa1a6d4a4c2aa26aeb46aee4e537a7af5a810702c13480c
minor rows   = [0,1,2,5,9,13,21,38,50]
minor det_Z  = -70
minor det_F3 = 2.
```

Minor labels:

```text
theta:XXXXXY, theta:XXXXYY, theta:XXXYXY, theta:XXYYXY,
tau:XXXXXY, tau:XXYXYY,
pent:n:AAAABC, pent:n:AABABC, pent:n:AABCBC.
```

従って terminal は厳密に

```text
R07_D6_HOMOGENEOUS_P3_FULL_RANK / AFFINE_BETA6_PENDING.
```

`f0*c5` の actual degree-6 defect、degree-3 jet から来る filtered/quadratic terms、`beta6`、literal `C6` は未計算である。homogeneous full rank を affine solve に昇格させていない。次の frozen job は class-6 `F2` と ordered `K(0,5)` NQ で `f0*c5` の defects を直接 collectし、integral basis conversion後に `D6(C6)=-beta6` を解くものになる。これは新しい versioned cert に置くべきで、今回 freeze した v1 cert は変更しない。

## 9. v7 §9 — artifacts, reproduction, independence, resources

Frozen durable artifacts:

```text
search/d972_r07_normalizer_lift_v1.py
  SHA256 = ae84da9f319eb6c64636eed10ce7a1b5c84648731ac4b6032e677dc598117a41

search/certs/d972_r07_normalizer_lift_v1_20260825.json
  bytes  = 727381
  SHA256 = 5fc9dcd3291668890dfafe0e7a739b69bca7088556ccbf80948e506e2401b8e8
```

Cert は二回の連続 rebuild 後に runtime 非依存の byte-stable 出力へ直し、さらに read-only SHA を再確認して freeze した。再生コマンド:

```powershell
python -B search\d972_r07_normalizer_lift_v1.py
```

Contract に従い GAP source/log は `%TEMP%` のみ。Pins:

```text
d972_r07_f2_nq5_hex_producer.g
  2b72a9a6b103ec2ff1c868c2f12cdaef27c3070dbbf655a6d486adb058ff64d7
d972_r07_f2_nq5_hex_output.dat
  3734a2733b59f75ba9ae986fc033aed2ecea3af58c380169f65f242300bfb4f8

d972_r07_k05_nq5_probe.g
  958c9d4d4f8b9c63da197786c68214cc596078f14ecc28fef20f9edf6d5d7826
d972_r07_k05_nq5_output.dat
  9e4043137d0560c82b0289f095a7d78779a2bb9d3af9535c4a6ea8425a2503bd

d972_r07_joint_gamma6_kernel_producer.g
  df2c31571d4fadaf12e67b4404a546d7c30e61e0bef13138adc1b47c614ddef6
d972_r07_joint_gamma6_kernel_output.dat
  3cc649446a5dce676e0e41cb54e402b91c68791d4c474a6b2b7ae36cd189aec2

d972_r07_c5_expanded_hash.py
  6224d2b7ad42f2e808b64d38213517174c2067410246027d8a5bde0d90bba575

d972_r07_d6_homogeneous_producer.py
  dbd51179d098ba3434cafce02623b79a4adfe4d2fba6184457271b57b823ab72
d972_r07_d6_homogeneous_output.json
  f026dfce386814bcc411374c2910365d91297b3523d6a9e3438df8c5010b542b.
```

最終統合 producer は約13秒、重い local K(0,5) NQ も約195秒で、30分/2GiB route threshold を超えなかった。GHA は開始していないので run id / commit SHA はない。親 broker 以外の git/GHA 操作もしていない。

Checker には producer helper を渡さず、frozen matrices、basis labels、literal signed word/ExtRep だけを渡した。残っている独立比較は actual integral residual 全66座標、D5 digest、basis conversions、Smith、三 relation words、および required mutations（coface sign、factor omission、BCH/group-lattice conversion、non-inert ordered swap）である。不一致が出れば verdict を出さず integrity stop とする。

## 10. Interpretation guard

今回得たのは R07 の一つの **class-five literal lift candidate** と degree-six homogeneous gate である。以下はまだ主張しない。

```text
cross-checked class-five lift
verified theorem
all-degree compatible/cofinal lift
Ihara counterexample or Ihara witness
R07_IS_FAKE / B4-A / B4-B.
```

特に `gamma5(Q)=gamma6(Q)` は finite marked tail exactification を可能にするが、degree 6 以後の filtered affine compatibility や全 cofinal 段の整合選択を自動的には与えない。
# IMPORTANT v2 supersession — direct literal A.18 repair

Date: 2026-08-25  
Role: mechanical **PRODUCER only**  
Evidence grade: **candidate** (`cross_checked=false`, `verified=false`)

This section supersedes every v1 statement below that identifies the cyclic
`rho` norm with the literal ordered pentagon.  The frozen v1 bytes were not
changed.  The v1 derivation of `R07_D5_LITERAL_SCALAR_LIFT_PASS` is withdrawn;
the valid producer terminal is now the narrower

```text
R07_D5_LITERAL_A18_REPLAY_PASS_CANDIDATE
```

The structural diagnosis and the witness outcome must be separated:

```text
raw rho defect == literal A.18 defect       false
old C5 literal A.18 identity                true
direct five cofaces == defect*correction    true
C5 = (313599, 2, -1, -2, 0, 1)
```

Thus the rho/coface identification was invalid, but the same `C5` survives a
fresh literal replay.  This is a producer candidate, not yet a cross-check.

## v2.1 Literal PaB maps and exact A.18 order

The producer read the five function bodies directly from
`thirdparty/packageGT/PackageGT.zip::PackageGT/PaB.py`, executed only those AST
nodes with mathematical PB4 multiplication, and obtained

```text
fi234      : (x23,       x34,       x24)
fi1_23_4   : (x12*x13,   x24*x34,   x14)
fi123      : (x12,       x23,       x13)
fi1_2_34   : (x12,       x23*x24,   x13*x14)
fi12_3_4   : (x13*x23,   x34,       x14*x24)
```

The GAP replay used exactly

```text
fi12_3_4(f)^-1 * fi1_2_34(f)^-1
* fi234(f) * fi1_23_4(f) * fi123(f).
```

Source receipts:

```text
PackageGT.zip SHA256 = c3124483cb1464b9010c091011370db091a76561a2af923a38efb6900f645f95
PaB.py SHA256        = e54c08d3437d0706b4639d7db31f7177c1c82de9c2f820fa7b194fa1c4e378f2
five-function AST    = d81d3000ac6371cea730bc5f6fc2410213934f64e311fb73bf7a22b6695590c6
```

In the class-five nilpotent quotient of center-removed PB4, the producer
evaluated both (a) the five literal factors formed from `f0*c5` and (b) the
raw `f0` defect times the separately collected degree-five correction.  Their
full 95-coordinate PC words agree, and the common corrected vector is the
95-entry zero vector.  This is the direct/factored coface equality above.

## v2.2 Genuine FN lattice and full round-trip

The replacement basis is

```text
n = (x14,x24,x34),   h = (x12,x23).
```

There are 48 degree-five Hall columns on `n` and 6 on `h`.  They were
augmented by the exact identity-relation column
`2*pc69-Exponents(pc69^2)`.  On zero-based PC rows `40..94`, the resulting
`55 x 55` matrix has

```text
determinant = +1
index       = 1
inverse * forward = I_55
all full 95-coordinate forward round-trips = true
all recovered coordinates integral          = true
```

The nonzero relation coordinates were retained rather than silently dropped:

```text
literal beta relation coordinate     = -627199
literal correction-column coordinates = (2,2,0,2,0,2)
rho beta relation coordinate         = -313600
rho correction-column coordinates    = (1,2,1,1,1,1)
```

This removes the index-two/H1 ambiguity of the old
`(x15,x25,x35)` choice and requires equality on all 95 PC coordinates, not
only on a selected window.

## v2.3 Literal affine solve

After converting the two exact F2 hexagon defects and the five-coface
pentagon defect into the genuine additive Hall basis, the literal joint map
has

```text
shape                 = 66 x 6
rank over Q           = 5
rank over F3          = 5
nonzero Smith factors = (1,1,1,1,1)
primitive Z-kernel    = (2,-4,3,4,1,-2)
```

The exact affine equation is

```text
D5_literal * (313599,2,-1,-2,0,1)^T = -beta5_literal.
```

The integral solution family is

```text
C5 + t*(2,-4,3,4,1,-2),  t in Z.
```

Canonical receipts:

```text
literal D5 SHA256         = ed24e984ba9aa95bfa57926cdc8bd46e71f16c6d53afcce8abd6c40b7371c23d
literal beta SHA256       = 8ff0ea7a2f15f225c0762f90c4a27e13c5678a900cfab2b2a70cd71bb8521e75
literal pent block SHA256 = bd8a0a1b6d5eda03cdaac599453bf529766f744e68004c44c6bd401baadd2d90
rho pent block SHA256     = 129f20567cb040297dd0761ca44bed2587f381b7bf14274dee80601463a2067d
```

Because `C5` is unchanged, the already frozen finite-mark gamma-six tail and
literal source SLP in v1 remain the same bytes.  This v2 computation repairs
only the ordered-pentagon derivation and its target lattice.

## v2.4 Exact rho disagreement

The raw rho defect and raw literal defect are different in the same PC
presentation.  Their two correction matrices differ by rank 3 over Q.  Both
the affine residual and the correction map change, and the same `C5` cancels
the changes exactly:

```text
(D5_rho-D5_literal)*C5 + (beta_rho-beta_literal) = 0.
```

This explains mechanically why the old witness survives even though the old
identification does not.  Whether the raw rho-minus-literal word dies in the
hexagon normal closure was **not tested separately**, and no such inference is
made from the literal PASS.

## v2.5 Frozen artifacts and reproduction

Durable producer files are now frozen:

```text
search/d972_r07_normalizer_lift_v2.py
  bytes  = 18543
  SHA256 = 75214204619d43aa968e0167e218dd6ba28b0785ba82d6c6903986d381b49f25

search/certs/d972_r07_normalizer_lift_v2_20260825.json
  bytes  = 105136
  SHA256 = 549bc1017e80d9ff74a404a663727b45bb64562f3ecb5d39f7d004153da703e7
```

The second producer run reproduced the same cert digest.  The exact GAP
source/output remain in `%TEMP%` and are pinned inside the cert:

```text
d972_r07_k05_literal_fn_v2.g
  SHA256 = 14670297a08a2561e18b81ad1ae7b03a08db2c10334211de98f9eaa77960ba65
d972_r07_k05_literal_fn_v2_output.dat
  SHA256 = 4da2ce17023fffd0f83081a391a421f14bcbeae13839a182e87653f62cb68a92
```

The exact local GAP run took `1,780,281 ms` (about 29.7 minutes), with observed
working memory around 140–153 MiB.  No GHA or git operation was used.

Frozen v1 read-only pins remain

```text
v1 script SHA256 = ae84da9f319eb6c64636eed10ce7a1b5c84648731ac4b6032e677dc598117a41
v1 cert SHA256   = 5fc9dcd3291668890dfafe0e7a739b69bca7088556ccbf80948e506e2401b8e8
```

The independent checker must compare the frozen v2 bytes before any
`cross-checked` promotion.  Nothing here is Lean-verified, and this result does
not by itself establish an all-degree/cofinal lift or an Ihara counterexample.

---
