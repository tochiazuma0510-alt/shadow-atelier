# Luna reply: exact Magnus degree-5 shard lane (canonical v2)

The legacy pinned input was rejected after the rho audit.  The authoritative
map is

```text
[[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]]
```

The shard, merge, and producer loaders now enforce this map (and accept the
canonical `d972-b4-p2-magnus-input/v2` schema).  Thus no result based on the
legacy `caef3c...` input is used below.

## Exact implementation

`search/d972_b4_magnus_ideal_shard_v1.py` uses the fixed length-then-lexicographic
monomial order, base-6 monomial indices, and the complete row span of

```text
u * (E(r)-1) * v,       |u|+degree(E(r)-1)+|v| <= d
```

for every assigned relator.  Shards are disjoint by relator index modulo
`--shard-count`; they are not independent relator-row approximations.
`search/d972_b4_magnus_ideal_merge_v1.py` authenticates exact coverage
1..158, merges the shard row spaces over F2, and evaluates every relator,
rho^5 gate, and all 972 lifted roof norms.  It evaluates long roofs in exact
quotient coordinates (no hash compression), then replays nonzero rows in the
full bitset algebra for receipt compatibility with the independent checker.

Example matrix commands (the eight shard commands are parallel-safe):

```powershell
python -B search/d972_b4_magnus_ideal_shard_v1.py `
  --degree 5 --shard-index $env:INDEX --shard-count 8 `
  --input search/certs/d972_b4_p2_magnus_input_v2_20260816.json `
  --output $env:TEMP\d972_b4_magnus_d5_shard_${env:INDEX}_of_8.json

python -B search/d972_b4_magnus_ideal_merge_v1.py `
  --degree 5 --input search/certs/d972_b4_p2_magnus_input_v2_20260816.json `
  --artifact search/certs/d972_b4_word_key_artifact_v1_20260816.json `
  --shard-dir $env:TEMP --shard-count 8 `
  --pattern 'd972_b4_magnus_d5_shard_{index}_of_{count}.json' `
  --output $env:TEMP\d972_b4_magnus_d5_merge.json
```

## Canonical degree-5 result

Input and binding pins:

```text
input SHA256       c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
all-relator digest 12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e
rho digest         23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed
roof digest        3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8
target-key digest  9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
word/key SHA256    564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

The eight shard ranks were

```text
[6915, 7117, 4474, 5502, 6848, 2817, 3873, 5610]
```

and their exact merge gave:

```text
monomial count       9331
ideal rank           9299
quotient dimension   32
relator_bad          []
rho5_bad_generators  []
roof count           972
roof defects         0
status               ALLPASS_UNKNOWN
```

The receipt records the eight shard hashes (indices 0 through 7):

```text
a8c9a55ed3a4ea1d5102e238a687e905c7631313815a3e32d81b7e53d8bf35ee
32d228ce60c38a0d56ce996a19c9bd8f8be34ddb84662e10ebae3eceadc81d87
ea53761d44ef8714cc7ed812400e429f221f0902737874861c83b609642b1122
c704d1fca21bc7df483706ee1086e4aab11326086e57f843b5293007fbba8cef
c8feafd9921d905a807a26de2dd2811821f5692236571c0c8c54628ca32e7453
440e8680550fad9ae5ae1f906a50a0a973dacc7df92bbabd51cab144b597ec93
b5db9a5f57085ba4fe0eead587065deeb6122994685e7fb9f00ce9778f09cf53
60ddc9e16d21bacd71ffd49b45f3aca1193dc5758e74ea33a2c77198cf7df8ac
```

The lossless receipt is
[d972_b4_magnus_d5_merge_v1_20260816.json](../search/certs/d972_b4_magnus_d5_merge_v1_20260816.json),
SHA256
`67eaf85e6740986f489eb788a5d4bd2fde10a9353cf00402cfd68ecfbe57ad5d`.
This is an all-pass finite quotient result, not a B4-A proof and not a
nonexistence claim.

## Independent audit state

The independent checker was updated to accept canonical v2 input and reject
the legacy rho map.  Canonical d=2,3,4 producer receipts were independently
checked with ranks/dimensions 27/16, 233/26, and 1524/31; each was
`UNKNOWN_ALLPASS_CONTINUE`.  The d=4 receipt produced through the new
shard/merge path was also independently checked.  The checker invocation for
the d=5 receipt is:

```powershell
python -B search/check_d972_b4_magnus_ideal_v1.py `
  --receipt search/certs/d972_b4_magnus_d5_merge_v1_20260816.json `
  --input search/certs/d972_b4_p2_magnus_input_v2_20260816.json `
  --artifact search/certs/d972_b4_word_key_artifact_v1_20260816.json `
  --output $env:TEMP\d972_b4_magnus_d5_independent_check.json
```

That d=5 replay completed with `UNKNOWN_ALLPASS_CONTINUE` (about 405 s):
rank 9299, quotient dimension 32, and 0 roof defects.  The compact checker
receipt is
`search/certs/d972_b4_magnus_d5_check_v2_20260816.json` (SHA256
`493d8399ee7cd18f3de0dad854abf0ae55f3120ebd33a8ebd5028de5f573f55f`).

The checker rebuilds the two-sided ideal with tuple-set arithmetic and uses a
different lowest-pivot reduction, so the optimized shard path is not its
verification oracle.  Its canonical d=2..4 receipt is
`search/certs/d972_b4_magnus_check_v2_20260816.json` (SHA256
`446d2d9769800f3ecb0dc1505d5b243cc24002d124cb09e68f5444ce23aa639f`).

Source hashes for the d=5 lane:

```text
shard   0a7dd3abc05863872ec759445c8eb83855cfaeb19be68b27116967056078500c
merge   8bcaf9f1cf34ba2c6063100225e2a5da2c4f4de967e5e18989b3b4a743279f9d
producer b2e5184e31e177dcf5bfdc9fcd715e2146db877e0eccda2056cc5d7f999ae6bc
checker  cf8d9bc3586a4a328912c55620bfcca1310394eeb493e712e0794b1ee4e2ddab
```

## Finiteness and rho-stable core

For `T_d=F2<X_1,...,X_6>/(monomials of degree>d)`, the quotient
`A_d=T_d/I_d` is a finite-dimensional F2 algebra.  Its unit group is finite
(indeed a 2-group; the generated units have constant coefficient one), so
the computed map `phi:U_M -> A_d^×` has finite image.  The kernel need not be
rho-invariant.  Since rho^5 is gated in `U_M`, set

```text
K = intersection_{i=0}^4 rho^i ker(phi).
```

Equivalently use the diagonal map
`U_M -> H^5`, `u -> (phi(u),phi(rho(u)),...,phi(rho^4(u)))`, where `H` is
the finite image.  Then K is finite-index, rho-stable, and contained in
`ker(phi)`.  Therefore any nonzero norm residue in this quotient would prove
the norm word nontrivial in `U_M`, and the rho-stable refinement would be
admissible.  Here every canonical d=5 residue is zero, so the result remains
`UNKNOWN`.
