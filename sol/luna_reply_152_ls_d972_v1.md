# LS/D972 Corollary 1.8 audit (v1 report)

## Verdict

The Lochak--Schneps necessary-condition route is negative for this finite
roof: the independent factor checker finds both Corollary 1.8 equations for
all 972 rows of the existing GAP-produced roof list.  Therefore it eliminates
none of the alleged 648 non-arithmetic rows (the 648 label is not separately
encoded in the finite row stream).  This is a necessary-condition pass only;
it does not prove arithmeticity, genuineness, or a B3-gentle `A` statement.

The local finite replay was deliberately read-only and did not run a full GAP
producer.  Reproducibility correction: the first draft obtained this result
through an unpublished one-shot PowerShell here-string (`@' ... '@ | python -`)
that regex-parsed `shadows_sample.items` and built an in-memory adapter.  It
did not write a temporary adapter or a producer-output file, so that draft was
not an adequate receipt and has no adapter digest.  The adapter's input was
the same 106,913-byte canonical JSON below; it called the then-current checker
`audit` after converting each cycle string with a local regex and direct-sum
constructor.  The exact adapter-free replacement is now
`search/check_ls_d972_v3.py`, which reads the canonical JSON directly and pins
the bytes and canonical row-list digest.

Exact command actually executed for the reproducible result:

```powershell
python search\check_ls_d972_v3.py --cert search\certs\ihnec_r4b_run_20260801.json
```

The input was exactly 106,913 bytes with SHA-256
`fdf5fd367cdd00e4aafde4d1ac4ef3708e6f3efd338f7b7945646879e0002fd2`; the
canonical JSON `shadows_sample.items` row digest is
`e9e1cb711dc700b3588902b7b05f83ae0ca1967983d70d46fc22825b96b0136c`.
The direct v3 output is `PASS_LS_ALL_972`, with Q0-membership 972/972,
theta 972/972, tau 972/972, and both 972/972.

| factor / image | theta | tau | tau-xy |
|---|---:|---:|---:|
| `G9` (order 2916) | 162 | 324 | 324 |
| `PSL(2,8)` (order 504) | 63 | 56 | 56 |
| product rows | 972/972 | 972/972 | 972/972 |

Every charming `m` has 81 rows and 81/81 pass both equations:
`0,2,3,5,6,8,9,11,12,14,15,17`.  The checker chooses `tau` when
`(2*m+1) mod 3 = 1` and `tau_xy` when it is `2`; it tests theta and the
selected tau equation independently for every row.

## Formula and convention receipt

The formula was visually checked on printed PDF page 6 of
`papers/2405.11725-nonabelian-quotients-gt-elementary.pdf`, Corollary 1.8:

```text
f = theta(g)^-1 g
f x^m = tau(h)^-1 h                 if 2m+1 = 1 (mod 3)
f x^m = tau(h)^-1 x y h             if 2m+1 = -1 (mod 3).
```

The PDF SHA-256 is
`DAFA86C0F9E475800067A27DFEAAF7EF38ABFDC66A5686579AF6C5B9E3A1BCF3`.
GAP has right action `i^(a*b)=(i^a)^b`; the checker uses
`mul(a,b)[i]=b[a[i]]`.  `AbstractProd([a,b,...])` reverses a paper word for
GAP.  Consequently the exact finite targets are:

```text
theta(g)^-1*g    -> g*theta(g)^-1
f*x^m            -> x^m*f
tau(h)^-1*h      -> h*tau(h)^-1
tau(h)^-1*x*y*h  -> h*y*x*tau(h)^-1.
```

In particular paper `tau(y)=y^-1*x^-1` is GAP
`x^-1*y^-1 = inv(mul(y,x)) = mul(inv(x),inv(y))`, not `inv(mul(x,y))`.
The v2 checker contains a noncommutative PSL fixture and a negative canary
that rejects the latter value.  `search/check_ls_d972_v1.py` is retained but
must not be used: it had the `inv(mul(x,y))` tau-marking bug.  Use v2 below.

## Independent producer/checker

`search/ls_d972_producer_v1.g` freshly constructs, without reading a prior
certificate:

* `G9 := MakeGn(9)`, order 2916, `N_ord=18`, with 27 points in three 9-point
  blocks and `x=(r,s,s)`, `y=(sr,r,sr)`;
* the canonical GF(8) projective model from `S=[[1,0],[1,1]]`,
  `T=[[4,3],[1,5]]`, `x=(S*T^-1)^2`, `y=S^-1*x*S`, order 504 and `N_ord=9`;
* the 36-point block direct product `Q0=G9 x PSL(2,8)`, order 1,469,664 and
  `M_ord=18`.

It scans `DerivedSubgroup(Q0)` using both reduced-hexagon conditions and the
generation condition, then emits the two 36-point generators and every row
as a lossless permutation list between `LS_D972_JSON_BEGIN/END`.  The v2
checker independently rebuilds the factors and checks generator conventions,
row indices, `(m,f)` uniqueness, 12 x 81 row census, both equations, and full
failure targets (including the 36-point `f`) if any failure appears.

Run on a Windows GHA runner (keep outputs outside the repository):

```powershell
$prod = Join-Path $env:TEMP 'ls_d972_producer_v1.stdout'
$check = Join-Path $env:TEMP 'ls_d972_checker_v2.json'
.\gap.ps1 search\ls_d972_producer_v1.g | Out-File -FilePath $prod -Encoding utf8
python search\check_ls_d972_v2.py --producer-output $prod | Out-File -FilePath $check -Encoding utf8
Get-FileHash $prod,$check -Algorithm SHA256
Get-Content $check
```

The producer stream is the GAP candidate; agreement with this independent
Python reconstruction is `cross-checked` in project vocabulary, not Lean
`verified`.  No local full-GAP run was performed under the bounded-task rule.

## Existing canonical certificate audit

The canonical factor sources inspected were `certificates/K9.v1.json` (108
K9 shadows with `f_word`/triple data; SHA-256
`ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e`) and
`certificates/S4.v2.json` (54 settled S4 rows; its marking records the above
S/T matrices; SHA-256
`c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d`).  The
972-row GAP roof receipt is
`search/certs/ihnec_r4b_run_20260801.json` (SHA-256
`FDF5FD367CDD00E4AAFDE4D1AC4EF3708E6F3EFD338F7B7945646879E0002FD2`), with
`derived_order=367416`, `shadow_total=972`, and 81 rows for each charming m.

## Version/digest notes

* producer `search/ls_d972_producer_v1.g`: SHA-256
  `3837EF2A79651A36CC7941C75B997515EBF11D574070A2098E8CBCB44D8DBD0B`;
* superseded invalid checker `search/check_ls_d972_v1.py`: SHA-256
  `36C6A1DDD4263CC0504E0672587FB8D3F0CCCB19606EBE4B0EEF9E94D1EF34F6`;
* usable independent checker `search/check_ls_d972_v2.py`: SHA-256
  `1318C3A1A92AA9BCAF35823D70F7D9C4144A6EE1209D11E74F0075F2B4D1A1CE`;
* direct canonical-certificate checker `search/check_ls_d972_v3.py`: SHA-256
  `1E3F373C0FF59C17139C2956A359B9CBCE15044E3C028E37E3422F6AD535AE98`;
* local quick checks: `python -m py_compile search/check_ls_d972_v2.py`,
  `python search/check_ls_d972_v2.py --selftest`,
  `python -m py_compile search/check_ls_d972_v3.py`, and
  `python search/check_ls_d972_v3.py --selftest` pass
  (`LS_D972_CHECKER_V2_SELFTEST_PASS`, `LS_D972_CHECKER_V3_SELFTEST_PASS`).
