# Luna task 161 — R07 constant core の exact residual と最初の class-4 小窓

## 0. 役割と射程

`AGENTS.md` と `sol/proof_r07_constant_core_relative_lift_v4.md` を全文読んでから着手すること。
目的は Ihara 反例を宣言することではなく、R07 の

\[
f_{07}=\chi_{07}u_{07},\qquad
\chi_{07}=[x,y][y,z]^{-1}
\]

を基点として、次の correction equation に渡す exact residual を損失なく固定することである。

実装・計算は Luna の役割で行う。producer/checker を分離し、checker は immutable receipt/manifest の
path・bytes・SHA-256 を受け取るまで producer source/helper を読まないこと。git、GHA、workflow、es7ops は
本指示では認可しない。ローカル GAP を使う場合は `gap.ps1` のみを使う。

推奨返信:

```text
sol/luna_reply_161_r07_exact_residual_class4.md
```

## 1. immutable input pins

ordinary receipt:

```text
ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json
bytes 62680
SHA256 48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9
```

R07 source word SHA-256:

```text
6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00
```

R40 is a secondary comparator only:

```text
4cd378785c01a9924b081f6ccd14d392358b577d941d6a197807e3728ed855d5
```

Use paper conventions

```text
[a,b] = a*b*a^-1*b^-1
z = y^-1*x^-1
1=x, 2=y, -1=x^-1, -2=y^-1
```

and the exact word order ledger in `docs/week1-定義ノート.md` §1.5. Do not reverse a source word to accommodate a
backend convention.

## 2. Exact core decomposition

For R07 and, secondarily, R40:

1. Expand and freely reduce `chi07`, `chi40` as signed XY words.
2. Define and freely reduce
   ```text
   u07 = chi07^-1 * f07
   u40 = chi40^-1 * f40.
   ```
3. Recompose `chi*u` in the free group and require exact equality with the immutable source word.
4. Evaluate `chi`, `u`, and `f` independently in every marked factor of the ordinary receipt. Require:
   - `chi` has the frozen pure dihedral coordinates;
   - `u` is identity in the K36 dihedral factor;
   - `chi*u` has the exact R07/R40 K2 coordinates.
5. Export lossless reduced words, lengths, SHA-256 values, abelianizations, and Hall/Magnus coordinates through degree 6.

Mandatory controls: swap the commutator convention; reverse the source word; replace `z` by `x^-1*y^-1`; exchange
R07/R40. Every control must fail a registered anchor.

## 3. Exact B3 residuals in the discrete free group

Use the literal gentle equations, not quotient-specific cached booleans:

```text
H10(f) = theta(f) * f,
theta(x)=y, theta(y)=x;

H11_m(f) = g * tau(g) * tau^2(g),
g=f*y^m, tau(x)=y, tau(y)=x^-1*y^-1.
```

For `chi07`, `u07`, and `f07` at `m=0`, and for the R40 comparator at `m=18`:

1. output the exact freely reduced residual words;
2. certify identity/nonidentity by free reduction;
3. compute the first nonzero lower-central/Magnus degree through degree 8, with exact integer coefficients;
4. reconstruct the same truncated coefficients by a second implementation that shares no word/Magnus helper.

The expected sign or depth is not a pass condition. In particular, `chi07 in gamma3` is a calibration, not permission to
force its complete residual to zero.

## 4. Exact ordered pentagon residual

Use 2008.00066 printed p.13 (2.20) and printed p.49 (A.18):

```text
Dpap(f) = phi12,3,4(f)^-1 * phi1,2,34(f)^-1
          * phi234(f) * phi1,23,4(f) * phi123(f).
```

For the same words:

1. build all five coface substitutions independently;
2. evaluate the exact PB4 word;
3. certify identity/nonidentity by a faithful Artin action on a free group, recording the first moved free generator and
   its exact reduced image when nonidentity;
4. independently cross-check by a second PB4 representation/normal-form route;
5. verify all four ordinary strand deletions are identity for every commutator representative;
6. compute the first nonzero LCS/Magnus degree through degree 8, over the integers and modulo (p=2,3,5,7).

Include a mandatory old-order mutant

```text
phi234(f) * phi1,23,4(f) * phi123(f)
* phi1,2,34(f)^-1 * phi12,3,4(f)^-1
```

and require a noncommuting discriminator. Do not call a degree-(d) truncation an exact PB4 identity.

## 5. First informative class-4 target

The earlier p=2/p=3 row36 canaries are class 3 and are structurally compatible with pentagon blindness through degree 3.
They must not be rerun as if they were new evidence.

Using §§3--4:

1. determine the first degree in which an actual R07 residual is nonzero;
2. if it is degree 4, select the smallest exact finite (p\ne5) quotient detecting it;
3. construct a **typed B4-normal isolated** window (J\) with (J_3\le K2), or return the exact missing typing datum;
4. materialize the complete raw R07 fibre
   \[
   [36s,\chi_{07}u_{07}c],
   \quad s\in\mathbf Z/(J_{\rm ord}/36),
   \quad c\in K2_{F_2}/J_{F_2},
   \]
   and run unit, both hexagons, charming, onto, exact reduction, and ordered pentagon on every row;
5. separately report the `s=0` and constant-dihedral condition `u07*c in K^(Q)_F2` subfibre.

If the full typed fibre is too large, stop with exact group orders, candidate count, memory estimate, and a lossless
quotient/linearization proposal. A bounded word search or one representative is not a substitute for the full fibre.

## 6. Claim boundary and terminal

Permitted conclusions are only:

- exact discrete residual and its first detected depth;
- survival/death in one named typed finite window with complete fibre coverage;
- branch-local status for `s=0,k=2`;
- UNKNOWN with an exact resource or typing blocker.

Forbidden promotions: genuine, fake, all-prime, cofinal, 648-wide, or Ihara counterexample.

End the reply with input/output bytes and SHA-256 values, exact commands/runtimes, producer/checker firewall statement,
destructive-control results, `verified=false`, and one scoped terminal:

```text
R07_EXACT_RESIDUAL_CROSS_CHECKED__CLASS4_TARGET_READY
R07_TYPED_CLASS4_FIBRE_SURVIVES__ONE_WINDOW_ONLY
R07_TYPED_CLASS4_FIBRE_EMPTY__ONE_WINDOW_ONLY
R07_CLASS4_STOP_TYPING_OR_RESOURCE_EXACT
R07_EXACT_RESIDUAL_FAIL_CLOSED_CONVENTION_MISMATCH
```
