#!/usr/bin/env python3
"""Independent checker for ``d972_b4_magnus_ideal_v1.py`` receipts.

The producer uses bitsets and highest pivots.  This checker deliberately uses
sets of monomial tuples and lowest pivots.  It rebuilds every two-sided ideal
row, proves mutual span with the receipt basis, re-evaluates all relators,
rho^5, and all 972 norms, and authenticates the separate exact word/key
artifact in the compact 36-point marked model.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import tempfile
from pathlib import Path
from typing import Iterable, Sequence


NGEN = 6
RELATOR_COUNT = 158
ROOF_COUNT = 972
TARGET_KEY_DIGEST = (
    "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
)
CANONICAL_RHO = [[-6, -5, -3], [3], [5], [-3, -2, -1], [-5, -4, -1], [1]]
TUPLE_DIGEST = (
    "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
)


def cj(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).encode("ascii")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def monomials(d: int) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = [()]
    for n in range(1, d + 1):
        out.extend(itertools.product(range(NGEN), repeat=n))
    return out


def xor_sets(left: set[tuple[int, ...]], right: set[tuple[int, ...]]) -> set[tuple[int, ...]]:
    # symmetric_difference_update is intentionally explicit: coefficients
    # are in F2, not integer counts.
    out = set(left)
    out.symmetric_difference_update(right)
    return out


def append_set(poly: set[tuple[int, ...]], g: int, d: int) -> set[tuple[int, ...]]:
    return {m + (g,) for m in poly if len(m) < d}


def eval_word(word: Iterable[int], d: int) -> set[tuple[int, ...]]:
    poly: set[tuple[int, ...]] = {()}
    for raw in word:
        n = int(raw)
        if n == 0 or abs(n) > NGEN:
            raise ValueError(f"invalid signed generator {n}")
        g = abs(n) - 1
        if n > 0:
            poly = xor_sets(poly, append_set(poly, g, d))
        else:
            total = set(poly)
            power = set(poly)
            for _ in range(d):
                power = append_set(power, g, d)
                total = xor_sets(total, power)
            poly = total
    return poly


def eval_minus_one(word: Iterable[int], d: int) -> set[tuple[int, ...]]:
    """Return E(word)-1; relator rows have their constant term removed."""
    poly = eval_word(word, d)
    poly.discard(())
    return poly


def rho_sub(word: Sequence[int], rho: Sequence[Sequence[int]]) -> list[int]:
    out: list[int] = []
    for raw in word:
        n = int(raw)
        if n == 0 or abs(n) > NGEN:
            raise ValueError(f"bad rho letter {n}")
        image = list(rho[abs(n) - 1])
        if n > 0:
            out.extend(image)
        else:
            out.extend(-x for x in reversed(image))
    return out


def rho_pow(word: Sequence[int], rho: Sequence[Sequence[int]], power: int) -> list[int]:
    out = list(word)
    for _ in range(power):
        out = rho_sub(out, rho)
    return out


def norm(word: Sequence[int], rho: Sequence[Sequence[int]]) -> list[int]:
    out: list[int] = []
    for k in reversed(range(5)):
        out.extend(rho_pow(word, rho, k))
    return out


def lift_roof(word: Sequence[int]) -> list[int]:
    """Lift an F2=(u,v) roof word to U_M=(X12,X23)=(generator 1,4)."""
    out: list[int] = []
    for raw in word:
        n = int(raw)
        if n in (1, -1):
            out.append(n)
        elif n == 2:
            out.append(4)
        elif n == -2:
            out.append(-4)
        else:
            raise ValueError(f"invalid F2 roof letter {n}")
    return out


def bits(poly: set[tuple[int, ...]], index: dict[tuple[int, ...], int]) -> int:
    out = 0
    for m in poly:
        out |= 1 << index[m]
    return out


def from_hex(value: object, max_bits: int) -> int:
    if not isinstance(value, str) or not value or any(c not in "0123456789abcdefABCDEF" for c in value):
        raise ValueError("invalid ideal basis hex row")
    row = int(value, 16)
    if row.bit_length() > max_bits:
        raise ValueError("ideal basis row exceeds monomial space")
    return row


def add_low(basis: dict[int, int], row: int) -> None:
    while row:
        pivot = (row & -row).bit_length() - 1
        old = basis.get(pivot)
        if old is None:
            basis[pivot] = row
            return
        row ^= old


def reduce_low(basis: dict[int, int], row: int) -> int:
    while row:
        pivot = (row & -row).bit_length() - 1
        old = basis.get(pivot)
        if old is None:
            return row
        row ^= old
    return 0


def ideal_rows(rel_polys: Sequence[set[tuple[int, ...]]], d: int,
               mons: Sequence[tuple[int, ...]], index: dict[tuple[int, ...], int]) -> dict[int, int]:
    levels = [[m for m in mons if len(m) == n] for n in range(d + 1)]
    generated: dict[int, int] = {}
    for rel in rel_polys:
        if not rel:
            continue
        mindeg = min(map(len, rel))
        for total in range(d - mindeg + 1):
            for ll in range(total + 1):
                rr = total - ll
                for left in levels[ll]:
                    for right in levels[rr]:
                        rowset = {
                            left + mid + right
                            for mid in rel
                            if len(left) + len(mid) + len(right) <= d
                        }
                        if rowset:
                            add_low(generated, bits(rowset, index))
    return generated


# --- independent compact marked model for word/key authentication ---------
Perm = tuple[int, ...]


def compose(p: Perm, q: Perm) -> Perm:
    return tuple(q[p[i] - 1] for i in range(len(p)))


def inverse(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, x in enumerate(p, 1):
        out[x - 1] = i
    return tuple(out)


def ppow(p: Perm, n: int) -> Perm:
    if n < 0:
        return ppow(inverse(p), -n)
    out = tuple(range(1, len(p) + 1))
    for _ in range(n):
        out = compose(out, p)
    return out


def direct_sum(p: Perm, q: Perm) -> Perm:
    n = len(p)
    return tuple(p) + tuple(n + x for x in q)


def block(p: Perm, offset: int, size: int) -> Perm:
    vals = tuple(p[offset + i] - offset for i in range(size))
    if set(vals) != set(range(1, size + 1)):
        raise ValueError("permutation does not preserve compact block")
    return vals


def make_dn(n: int) -> tuple[Perm, Perm]:
    r = tuple(list(range(2, n + 1)) + [1])
    s = tuple(((n - (j - 1)) % n) + 1 for j in range(1, n + 1))
    if compose(compose(s, r), inverse(s)) != inverse(r):
        raise ValueError("D_n compact model relation failed")
    return r, s


def make_gn(n: int) -> tuple[Perm, Perm]:
    r, s = make_dn(n)

    def tr(p: Perm, which: int) -> Perm:
        out = list(range(1, 3 * n + 1))
        off = (which - 1) * n
        for j in range(1, n + 1):
            out[off + j - 1] = off + p[j - 1]
        return tuple(out)

    x = compose(compose(tr(r, 1), tr(s, 2)), tr(s, 3))
    sr = compose(s, r)
    y = compose(compose(tr(sr, 1), tr(r, 2)), tr(sr, 3))
    return x, y


def gf8_mul(a: int, b: int) -> int:
    result = 0
    for i in range(3):
        if (b >> i) & 1:
            result ^= a << i
    for i in (4, 3):
        if (result >> i) & 1:
            result ^= 11 << (i - 3)
    return result


def gf8_inv(a: int) -> int:
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise ValueError("GF(8) inverse failed")


def mat_perm(matrix: list[list[int]]) -> Perm:
    a, b = matrix[0]
    c, d = matrix[1]
    out = [0] * 9
    out[0] = 1 if c == 0 else 2 + gf8_mul(a, gf8_inv(c))
    for x in range(8):
        num = gf8_mul(a, x) ^ b
        den = gf8_mul(c, x) ^ d
        out[1 + x] = 1 if den == 0 else 2 + gf8_mul(num, gf8_inv(den))
    return tuple(out)


def compact_generators() -> tuple[Perm, Perm]:
    g9x, g9y = make_gn(9)
    s = mat_perm([[1, 0], [1, 1]])
    t = mat_perm([[4, 3], [1, 5]])
    w = compose(s, inverse(t))
    x4 = compose(w, w)
    y4 = compose(compose(inverse(s), x4), s)
    return direct_sum(g9x, x4), direct_sum(g9y, y4)


def eval_compact(word: Iterable[int], gens: Sequence[Perm]) -> Perm:
    out = tuple(range(1, len(gens[0]) + 1))
    for raw in word:
        n = int(raw)
        if n == 0 or abs(n) > len(gens):
            raise ValueError("invalid compact word letter")
        out = compose(out, ppow(gens[abs(n) - 1], 1 if n > 0 else -1))
    return out


def d9_coords(p: Perm) -> list[int]:
    r, s = make_dn(9)
    for a in range(9):
        for e in range(2):
            if p == compose(ppow(r, a), ppow(s, e)):
                return [a, e]
    raise ValueError("compact D9 coordinate failed")


def nested_key(word: Sequence[int], m: int, gens: Sequence[Perm]) -> list[object]:
    image = eval_compact(word, gens)
    first = block(image, 0, 27)
    second = block(image, 27, 9)
    return [int(m), [d9_coords(block(first, 9 * i, 9)) for i in range(3)], list(second)]


def flat_key(key: object) -> str:
    if not isinstance(key, list) or len(key) != 3:
        raise ValueError("artifact key shape")
    m, can9, can4 = key
    if not isinstance(m, int) or not isinstance(can9, list) or len(can9) != 3:
        raise ValueError("artifact key D9 shape")
    if not isinstance(can4, list) or len(can4) != 9:
        raise ValueError("artifact key PSL shape")
    coords: list[int] = []
    for pair in can9:
        if not isinstance(pair, list) or len(pair) != 2 or any(not isinstance(x, int) for x in pair):
            raise ValueError("artifact key D9 coordinate")
        coords.extend(pair)
    if any(not isinstance(x, int) for x in can4):
        raise ValueError("artifact key PSL coordinate")
    return "(" + str(m) + ";" + ",".join(map(str, coords)) + ";" + ",".join(map(str, can4)) + ")"


def load_artifact(path: Path) -> tuple[set[tuple[str, tuple[int, ...]]], set[str], str, list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-word-key-artifact/v1" or obj.get("count") != ROOF_COUNT:
        raise ValueError("word/key artifact schema/count")
    rows = obj.get("rows")
    if not isinstance(rows, list) or len(rows) != ROOF_COUNT:
        raise ValueError("word/key artifact rows")
    if obj.get("source_target_key_digest") != TARGET_KEY_DIGEST:
        raise ValueError("word/key artifact target digest")
    if obj.get("frozen_tuple_sha256") != TUPLE_DIGEST:
        raise ValueError("word/key artifact tuple digest")
    actual = sha(cj(rows))
    if obj.get("canonical_bytes_sha256") != actual:
        raise ValueError("word/key artifact canonical digest")
    gens = compact_generators()
    pairs: set[tuple[str, tuple[int, ...]]] = set()
    keys: set[str] = set()
    tuple_rows: list[object] = []
    legacy_empty_rows: list[int] = []
    for row_index, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word/key row shape")
        m, key, word = row
        if not isinstance(m, int) or not isinstance(key, list):
            raise ValueError("word/key row types")
        if isinstance(word, str) and word == "":
            legacy_empty_rows.append(row_index)
            word = []
        if not isinstance(word, list):
            raise ValueError("word/key row word type")
        if key[0] != m or any(not isinstance(x, int) or x == 0 or abs(x) > 2 for x in word):
            raise ValueError("word/key signed F2 row")
        computed = nested_key(word, m, gens)
        if computed != key:
            raise ValueError("word/key compact evaluation mismatch")
        fkey = flat_key(key)
        w = tuple(int(x) for x in word)
        if (fkey, w) in pairs or fkey in keys:
            raise ValueError("duplicate exact word/key")
        pairs.add((fkey, w))
        keys.add(fkey)
        tuple_rows.append(key)
    if sha(cj(tuple_rows)) != TUPLE_DIGEST or len(keys) != ROOF_COUNT:
        raise ValueError("word/key frozen tuple reconstruction mismatch")
    return pairs, keys, sha(path.read_bytes()), legacy_empty_rows


def check_degree(receipt: dict[str, object], obj: dict[str, object], d: int,
                 artifact_pairs: set[tuple[str, tuple[int, ...]]], artifact_sha: str) -> dict[str, object]:
    degree = receipt.get("degrees")
    if not isinstance(degree, dict) or str(d) not in degree:
        raise ValueError(f"receipt missing degree {d}")
    got = degree[str(d)]
    if not isinstance(got, dict):
        raise ValueError("degree receipt shape")
    mons = monomials(d)
    index = {m: i for i, m in enumerate(mons)}
    rels = [[int(x) for x in w] for w in obj["all_relators"]]
    rho = [[int(x) for x in w] for w in obj["rho_words"]]
    roofs = [[int(x) for x in w] for w in obj["roof_words"]]
    keys = [str(x) for x in obj["target_keys"]]
    rel_poly = [eval_minus_one(w, d) for w in rels]
    generated = ideal_rows(rel_poly, d, mons, index)
    basis_hex = got.get("ideal_basis_hex")
    if not isinstance(basis_hex, list):
        raise ValueError("receipt ideal basis missing")
    receipt_rows = [from_hex(x, len(mons)) for x in basis_hex]
    candidate: dict[int, int] = {}
    for row in receipt_rows:
        add_low(candidate, row)
    if len(candidate) != len(receipt_rows):
        raise ValueError("receipt ideal basis is dependent")
    for row in generated.values():
        if reduce_low(candidate, row):
            raise ValueError("receipt basis does not contain generated ideal")
    for row in candidate.values():
        if reduce_low(generated, row):
            raise ValueError("receipt basis contains a non-ideal row")
    if len(generated) != len(candidate):
        raise ValueError("receipt ideal rank mismatch")
    if got.get("monomial_count") != len(mons) or got.get("ideal_rank") != len(candidate):
        raise ValueError("receipt dimension metadata mismatch")
    if got.get("quotient_dimension") != len(mons) - len(candidate):
        raise ValueError("receipt quotient dimension mismatch")

    def residue(word: Sequence[int]) -> int:
        return reduce_low(candidate, bits(eval_minus_one(word, d), index))

    rel_bad = [i + 1 for i, p in enumerate(rel_poly) if residue(rels[i])]
    rho_bad = [g for g in range(1, 7) if residue(rho_pow([g], rho, 5) + [-g])]
    row_receipts = got.get("rows")
    if not isinstance(row_receipts, list) or len(row_receipts) != ROOF_COUNT:
        raise ValueError("receipt roof row count")
    failures: list[dict[str, object]] = []
    for i, raw in enumerate(roofs):
        lifted = lift_roof(raw)
        w = norm(lifted, rho)
        r = residue(w)
        rr = row_receipts[i]
        if not isinstance(rr, dict) or rr.get("index") != i + 1:
            raise ValueError("receipt roof index")
        if rr.get("residue_hex") != format(r, "x"):
            raise ValueError(f"receipt residue mismatch at roof {i + 1}")
        expected_key = keys[i]
        if (expected_key, tuple(raw)) not in artifact_pairs:
            raise ValueError(f"input roof word absent from word/key artifact at {i + 1}")
        if rr.get("target_key") != expected_key:
            raise ValueError(f"receipt exact target-key mismatch at roof {i + 1}")
        if r:
            failure = {"index": i + 1, "target_key": expected_key,
                       "residue_hex": format(r, "x"), "norm_word": w}
            failures.append(failure)
            if rr.get("norm_word") != w:
                raise ValueError(f"receipt witness word mismatch at roof {i + 1}")
    binding = got.get("artifact_binding")
    if not isinstance(binding, dict) or binding.get("artifact_sha256") != artifact_sha:
        raise ValueError("receipt artifact binding metadata mismatch")
    if got.get("relator_bad") != rel_bad or got.get("rho5_bad_generators") != rho_bad:
        raise ValueError("receipt relator/rho5 gate mismatch")
    expected_status = "DEFECT_CANDIDATE" if failures and not rel_bad and not rho_bad else (
        "UNKNOWN_GATE_FAIL" if failures else "ALLPASS_UNKNOWN")
    if got.get("status") != expected_status:
        raise ValueError(f"receipt degree status mismatch: {got.get('status')} != {expected_status}")
    if got.get("roof_defect_count") != len(failures):
        raise ValueError("receipt roof defect count mismatch")
    if got.get("first_defect") != (failures[0] if failures else None):
        raise ValueError("receipt first witness mismatch")
    return {"degree": d, "ideal_rank": len(candidate), "quotient_dimension": len(mons) - len(candidate),
            "roof_defect_count": len(failures), "status": expected_status}


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--receipt", type=Path, required=True)
    ap.add_argument("--input", type=Path, default=Path("ci/out/d972_b4_p2_magnus_input_v1.json"))
    ap.add_argument("--artifact", type=Path, default=Path("ci/out/d972_b4_word_key_artifact_v1.json"))
    ap.add_argument("--output", type=Path,
                    default=Path(tempfile.gettempdir()) / "d972_b4_magnus_check_v1.json")
    args = ap.parse_args(argv)
    result: dict[str, object]
    try:
        if lift_roof([1, 2, -2]) != [1, 4, -4]:
            raise ValueError("F2-to-U_M roof lift regression failed")
        receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
        obj = json.loads(args.input.read_text(encoding="utf-8"))
        if receipt.get("schema") != "d972-b4-magnus-ideal/v2":
            raise ValueError("receipt schema drift")
        if obj.get("schema") not in {"d972-b4-p2-magnus-input/v1",
                                      "d972-b4-p2-magnus-input/v2"}:
            raise ValueError("input schema drift")
        if obj.get("rho_words") != CANONICAL_RHO:
            raise ValueError("legacy rho map rejected; require universal_v2 canonical rho")
        if ("rho_words_source" in obj and
                obj.get("rho_words_source") != "universal_v2_canonical"):
            raise ValueError("rho_words_source is not universal_v2_canonical")
        if len(obj.get("all_relators", [])) != RELATOR_COUNT or len(obj.get("roof_words", [])) != ROOF_COUNT:
            raise ValueError("input count gate")
        if receipt.get("input_sha256") != sha(args.input.read_bytes()):
            raise ValueError("receipt input hash mismatch")
        if obj.get("target_key_digest") != TARGET_KEY_DIGEST:
            raise ValueError("input target digest drift")
        if obj.get("all_relators_sha256") != sha(cj(obj["all_relators"])):
            raise ValueError("input relator digest mismatch")
        if obj.get("roof_words_sha256") != sha(cj(obj["roof_words"])):
            raise ValueError("input roof digest mismatch")
        keys = [str(x) for x in obj["target_keys"]]
        if len(keys) != ROOF_COUNT or len(set(keys)) != ROOF_COUNT:
            raise ValueError("input target-key count/uniqueness")
        if sha(("\n".join(sorted(keys)) + "\n").encode()) != TARGET_KEY_DIGEST:
            raise ValueError("input target-key set digest mismatch")
        artifact_pairs, artifact_keys, artifact_sha, legacy_empty_rows = load_artifact(args.artifact)
        if legacy_empty_rows:
            raise ValueError(
                "word/key artifact has legacy empty-string rows; use corrected artifact "
                f"(rows={legacy_empty_rows})"
            )
        if set(keys) != artifact_keys:
            raise ValueError("input target keys differ from independent artifact")
        artifact_meta = receipt.get("artifact")
        if not isinstance(artifact_meta, dict) or artifact_meta.get("sha256") != sha(args.artifact.read_bytes()):
            raise ValueError("receipt artifact file hash mismatch")
        degrees = receipt.get("degrees")
        if not isinstance(degrees, dict) or not degrees:
            raise ValueError("receipt degrees missing")
        summaries = []
        for dtext in sorted(degrees, key=int):
            d = int(dtext)
            summaries.append(check_degree(receipt, obj, d, artifact_pairs, artifact_sha))
        defects = [x for x in summaries if x["status"] == "DEFECT_CANDIDATE"]
        status = "B4_A_SIDE_CROSSCHECKED" if defects else "UNKNOWN_ALLPASS_CONTINUE"
        result = {"schema": "d972-b4-magnus-independent-check/v1", "status": status,
                  "input_sha256": sha(args.input.read_bytes()), "artifact_sha256": artifact_sha,
                  "degrees": summaries,
                  "finite_image_argument": (
                      "T_d/I_d is finite-dimensional over F2; its unit group is finite of 2-power order. "
                      "For rho^5=1, the rho-stable finite-index core is the intersection of the five "
                      "rho-translates of the kernel (equivalently the diagonal map into H^5)."
                  )}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, sort_keys=True))
        return 0 if status == "B4_A_SIDE_CROSSCHECKED" else 2
    except (OSError, TypeError, ValueError, KeyError, json.JSONDecodeError) as exc:
        result = {"schema": "d972-b4-magnus-independent-check/v1", "status": "REJECTED",
                  "reason": str(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
