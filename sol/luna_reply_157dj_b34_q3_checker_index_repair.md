# Luna reply 157dj - B34 positive-first checker index repair

Date: 2026-08-18

## Verdict

```text
B34_Q3_CHECKER_INDEX_REPAIR_READY_FOR_GHA
```

The positive-first checker, driver checker pin, and the two authorized history
replies are repaired. The producer, workflows, frozen inputs, finite universe,
and mathematical predicates were not edited. No GAP, Git, GHA, or heavy Python
was run.

## 1. Producer-versus-checker diagnosis

GHA run `32134100496` found a B345 witness at exponent `2`, correction `1` and
then failed only at `Pi4 settlement inverse compositions`. The positive-first
lane copied the same settlement checker code.

The failure was a deterministic checker false negative, not a producer false
positive and not a pc multiplication-orientation error:

- `PcCollector.unit(i)` is a one-based API: it writes at `row[i-1]`;
- the old composition loop used zero-based `i in range(pc.n)` and compared the
  first generator round trip with `unit(0)`, which Python interpreted as the
  last coordinate through `row[-1]`;
- the producer constructs the actual GAP endomorphism, requires
  `IsBijective(hP)`, constructs `InverseGeneralMapping(hP)`, and exports the
  images of every pc generator under both maps;
- evaluating the coordinates of `forward(g_i)` under the inverse images is
  exactly `inverse(forward(g_i))`, and the reverse substitution is exactly
  `forward(inverse(g_i))`. Their order in the checker was already correct.

Thus the producer evidence remains intact; only the expected pc basis vector
was indexed incorrectly.

## 2. Exact checker repair

`PcCollector.unit` now fails closed unless `1 <= i <= n`. A single factored
inverse-pair helper is used by the production settlement validator. It:

1. canonicalizes both image lists;
2. validates the forward and inverse maps independently as homomorphisms;
3. iterates zero-based `idx in range(pc.n)`;
4. compares both `inverse(forward(g_idx))` and
   `forward(inverse(g_idx))` with `pc.unit(idx + 1)`.

The separate endpoint deletion-after-insertion loop had the same latent
zero/one-based error. It now compares its zero-based `idx` with
`pc3.unit(idx + 1)`. Read-only scans found no remaining zero-based `unit(i)` or
`unit(idx)` call; the existing calls using `i in range(1,n+1)` remain unchanged.

No receipt field, settlement predicate, terminal mapping, or candidate gate was
removed or weakened.

## 3. Rank-2 regression and self-test

The checker self-test now constructs an elementary-abelian exponent-three
rank-2 collector. The identity/identity homomorphism pair must pass. A swapped
forward map paired with the identity inverse is a pair of individually valid
homomorphisms but not a mutual inverse, and must reject. The identity case would
have failed under the old `unit(idx)` code, so this is a genuine regression
canary rather than a source-text assertion.

The first permitted invocation stopped before this canary because the new
fixture initially omitted the PB2 marked `a12` row and the pre-existing marked
pair gate rejected it. After that fixture-only correction, the parent expressly
authorized one corrective invocation. It passed in 5.0 seconds:

```text
D972_B34_Q3_CHECKER_SELFTEST_PASS mutations=8 orientation_canaries=1 inverse_pair_canaries=2 formula_sha256=b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef
```

No further Python or GAP command was run.

## 4. Static and pin audit

- Producer SHA remains exactly
  `a93760fe6f766de2363260e04d373374c856d018c8f04d720ea8904bf42c9d48`.
- Driver producer pin is unchanged and its only executable change is the new
  checker SHA pin.
- Both inverse composition orders occur in the shared helper.
- The Pi4 settlement and endpoint loops both use `idx + 1`.
- The final checker contains the rank-2 positive and negative canaries.
- The formula digest remains
  `b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef`.

The no-Git instruction was observed. Equivalent read-only whitespace,
conflict-marker, and final-newline scans are used instead of a Git command.

## 5. Final files and hashes

| File | Bytes | SHA256 |
|---|---:|---|
| `search/d972_b34_q3_positive_first_v1.g` (unchanged reference) | 75,025 | `a93760fe6f766de2363260e04d373374c856d018c8f04d720ea8904bf42c9d48` |
| `search/check_d972_b34_q3_positive_first_v1.py` | 90,196 | `43ac9ea69556715148c67922a2a69eba9964c6c66dbcc9578cb27d51e64fe1ab` |
| `search/d972_b34_q3_positive_first_driver_v1.g` | 5,862 | `64fabd0e97c6951d2ce4a242f5d89a26b4c5eacecfbfa524c2e8d077f726e633` |
| `sol/luna_reply_157de_b34_q3_positive_first.md` | 10,116 | `d2f1277349d4afe0e05b1b1baaccd9997760ad7fac9884da300aeb37794bc234` |
| `sol/luna_reply_157dh_b34_q3_checked_write_repair.md` | 5,312 | `7ffb1b673145760e05db24432735ce03efd802afd3798776820edd68f25c95fb` |

The new 157dj reply is not self-hashed inside itself; its final hash is taken
after the file is closed.
