# Sol(max) Task725 — v485 canonical packed connection transducer audit

## Verdict

`PASS_WITH_TEXT_REPAIR`

The linear-algebraic transducer is correct and closes the paper construction of `g(ker ell)` under its stated conditional inputs. One finite serialization clarification is required: the 8,059-trit coefficient row occupies 2,015 bytes and therefore has one unused trailing trit. V485 must state its canonical value and the exact base-3 byte arithmetic. This does not alter the theorem, recurrence, cache ceiling, or claim boundary.

No implementation, proof edit, real artifact, GHA run, or git operation was performed. `verified=false`.

## Audited inputs

| input | bytes | LF | SHA-256 |
|---|---:|---:|---|
| v485 | 8,453 | 227 | `5bd928b48ac4581b4a5b96999d35782841d3c8294c52fda33e78e239ee24e983` |
| v483 | 8,383 | 226 | `60b745781b5a10ada68445b852ca8c79958a8ac2ae2fb7a5b922275afbcc7393` |
| v474 | 12,755 | 321 | `a0ae668799de33d79b5e80ca2a6b7b50224770528b1201d8fb999506757c08c9` |
| Task626 | 6,645 | 132 | `b05e8a7e2ec46f49ba8b3399c0d2b876dddfdd5fa8cc1781a472e17828e3430e` |
| Task647 | 37,363 | 740 | `def1be12d5c8337daf82c1f25427c936b2d5d55875cd27109d9487189c4e5cfb` |

## Findings

### 1. Types and global order — PASS

V485 fixes

```text
E = F3^8059,
L = F3^32260,
P = F3^48384,
```

and the authenticated global P1 offer order `i=0,...,8058`. For each canonical v483 lift `tilde b_i`, physical aggregation through precision two is split as `v_i=(ell_i,g_i) in L direct-sum P`, so `ell(e_i)=ell_i` and `g(e_i)=g_i` are genuine linear maps on the same ordered basis. The lower part contains the registered degree-zero, degree-one and auxiliary coordinates; the top is the homogeneous physical degree-two row. Nothing is inferred from a previously stored rank.

This is compatible with v483's global offsets `0,505,1008,1511,2014,3523,5035,6547,8059` and with v474's `E/L/P` decomposition. All six occurrences, two components and six coupled monomials remain upstream of this split.

### 2. Signs, reductions and scale — PASS

With a normalized lower pivot triple satisfying

```text
L_p = ell(u_p),  G_p = g(u_p),
```

the exact offered coefficient vector and its two images are

```text
r_i = e_i - sum_p a_{i,p} u_p,
R_i = ell_i - sum_p a_{i,p} L_p = ell(r_i),
C_i = g_i   - sum_p a_{i,p} G_p = g(r_i).
```

These are the correct subtraction signs for the registered packed-echelon convention. If the leading coefficient of `R_i` is `alpha_i`, the normalization scalar is `sigma_i=alpha_i^{-1}`. Over `F3`, this is `1` for lead `1` and `2` for lead `2`. Applying the same `sigma_i` to `r_i`, `R_i`, and `C_i` is essential and sufficient to preserve both equalities exactly. V485 does so in (2.3).

The reduction list is correctly indexed by pivot insertion ids and stored in encounter order. Since each pivot id determines its accepted-offer record, this remains unambiguous even when leads are nonmonotone.

### 3. Kernel basis and connection image — PASS

Every earlier `u_p` was created from an offer strictly smaller than `i`, hence its support is contained in `e_0,...,e_{i-1}`. Therefore `r_i` has coefficient exactly one at `e_i`.

For dependent indices `i in D`, `k_i=r_i` lies in `ker ell`. In a nonzero linear relation among the `k_i`, choose the largest dependent index with nonzero coefficient. Its `e_i` coordinate is that coefficient and cannot be contributed by any smaller-index vector, a contradiction. Thus the `k_i` are independent.

Exactly `rank(ell)=r` offers become pivots, so `|D|=8059-r=dim ker ell`. The independent family `(k_i)_(i in D)` is consequently a basis of the kernel. Linearity then gives

```text
span(c_i : i in D)
= span(g(k_i) : i in D)
= g(ker ell).
```

No independence of the physical `c_i` follows or is claimed; `g` may collapse kernel directions. This is the precise `Conn` term needed by v474.

### 4. Flat cache and ancestry — PASS

The proposed records are lossless:

- every accepted offer stores its coefficient row `u_p`, normalized lower row `L_p`, and normalized top companion `G_p`;
- every dependent offer stores `k_i` and `c_i`; it needs no lower row because its checked remainder is zero;
- every record binds offer/kind, ordered reductions, pivot lead/scale or dependent lower-zero, offsets/lengths/hashes, the v483 lift-row hash, and predecessor digest.

Future lower reduction needs only accepted `L_p`; simultaneous coefficient/top reduction needs the matching accepted `u_p/G_p`. Replay can recompute raw `ell_i/g_i` from the authenticated v483 lift and compare (2.2) coordinatewise. For MEMBER ancestry, a dependent record gives the literal identity

```text
c_i = sum_j (k_i)_j g_j,
```

and each `g_j` returns through its v483 lift DAG. Thus one coefficient row and one top row per offer, plus lower rows only for pivots, loses neither replay information nor ancestry.

### 5. Packed arithmetic — text repair required

The byte counts and total are correct:

```text
ceil(8059/4) = 2015
2015*8059    = 16,238,885
8065*8059    = 64,995,835
12096*8059   = 97,481,664
total        = 178,716,384 bytes.
```

`32260` and `48384` are divisible by four. `8059` is not: its final coefficient byte contains three live coordinates and one unused trit. Merely saying “four trits are packed into one byte” leaves two byte strings capable of representing the same mathematical coefficient row if the unused trit is not fixed, and it does not by itself define exact packed AXPY/replay.

Add the following finite clarification to v485 §4:

```text
For trits a_0,a_1,a_2,a_3 in {0,1,2}, encode one byte as
b = a_0 + 3*a_1 + 9*a_2 + 27*a_3 in {0,...,80}.
Decode and perform addition/scalar multiplication coordinatewise in F3,
then repack canonically. Reject bytes outside 0..80. For the 8,059-trit
coefficient row, require the unused fourth trit of byte 2,014 to be zero on
input and output; it is never an E-coordinate. Lower and top rows have no
padding. Hashes cover the resulting canonical packed bytes.
```

The independent checker must enforce that rule before row comparison. With this text, the advertised exact packed width and deterministic content addressing are well-defined. No resident `8059 x 96776` matrix is hidden: only pivot stores, one raw offer/accumulator, flat records, and the separate file-backed v483 cache are required.

### 6. Reuse across changing separators — PASS

The transducer depends only on the fixed maps `ell,g`, the global offer order, and deterministic lower elimination. It is independent of a v474 separator `lambda`. Once accepted, its dependent top records are exactly a fixed spanning family of `g(ker ell)`, so a new separator needs only to recompute every scalar pairing `lambda(c_i)` to connection EOF.

A nonzero pairing returns the already authenticated `c_i` as a primal violation. After `S` changes, prior zero pairings cannot be reused, and v485 correctly requires the pairings to reset. The lower transducer itself, its rows, and its EOF remain reusable. An interrupted current-lambda scan remains only `UNKNOWN_RESOURCE`.

### 7. Circularity and claim boundary — PASS

There is no logical circle:

1. accepted v482/P1 semantics supplies the authenticated P1 DAG;
2. v483 conditionally constructs and requires actual replay of the canonical precision-two lifts;
3. v485 applies fixed physical maps to those lifts and constructs the connection transducer;
4. v474 uses the accepted transducer together with independently accepted forward/adjoint maps and a fresh accepted `rho2`.

V474 motivates the required interface but is not used to prove the v483 lifts or v485 kernel identity. V485 neither assumes nor decides membership of `rho2`.

## Claim boundary

After the canonical padding/byte rule is inserted, the proper status is:

```text
CANONICAL CONNECTION TRANSDUCER:       PAPER-CLOSED (conditional inputs)
EXACT PACKED CACHE CEILING:            178,716,384 bytes
ACTUAL 8,059-OFFER REPLAY:             PENDING
ACTUAL CONNECTION EOF:                 PENDING
FRESH RHO2 / GRADE-TWO DECISION:       PENDING
A0 / COMMON / COMPATIBLE COFINAL LIFT: NOT DECLARED
FAKE / IHARA:                          NOT DECLARED
verified:                              false
```

No mathematical recurrence or numerical ceiling needs correction. Only the canonical packed representation must be stated explicitly before implementation/release.

The final reply byte/LF/final-LF/SHA-256 receipt is supplied externally after sealing because embedding its own digest would change its preimage.

`TASK725_R07_V485_CANONICAL_CONNECTION_TRANSDUCER_PASS_WITH_TEXT_REPAIR`
