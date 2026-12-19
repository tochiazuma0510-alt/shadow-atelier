"""Independent checker for the exact D972 shadow power spectrum.

The checker does not import the GAP producer and does not use a GAP or SymPy
group helper.  It replays the authenticated common words from the frozen
972-row artifact in an explicitly reconstructed degree-36 roof, then applies
Prop. 2.14/(2.55) with plain tuple permutations.  The serialized product
table is checked against that independent replay before powers and orders are
accepted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
ARTIFACT_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
SCHEMA = "d972-power-spectrum/v1"

Perm = tuple[int, ...]


def require(ok: bool, msg: str) -> None:
    if not ok:
        raise ValueError(msg)


def cjson(x: Any) -> bytes:
    return json.dumps(x, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()


def digest(x: Any) -> str:
    return hashlib.sha256(cjson(x)).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ident(n: int) -> Perm:
    return tuple(range(1, n + 1))


def pprod(a: Perm, b: Perm) -> Perm:
    """GAP right-action product: (i)^(a*b)=((i)^a)^b."""
    require(len(a) == len(b), "permutation degree mismatch")
    return tuple(b[a[i] - 1] for i in range(len(a)))


def pinv(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, x in enumerate(p, 1):
        out[x - 1] = i
    return tuple(out)


def ppow(p: Perm, n: int) -> Perm:
    if n < 0:
        return ppow(pinv(p), -n)
    out = ident(len(p))
    while n:
        if n & 1:
            out = pprod(out, p)
        p = pprod(p, p)
        n >>= 1
    return out


def paper_prod(xs: Iterable[Perm]) -> Perm:
    vals = list(xs)
    require(vals, "empty paper product")
    out = ident(len(vals[0]))
    for x in reversed(vals):
        out = pprod(out, x)
    return out


def make_dn(n: int) -> tuple[Perm, Perm]:
    r = tuple(range(2, n + 1)) + (1,)
    s = tuple(((n - (j - 1)) % n) + 1 for j in range(1, n + 1))
    require(pprod(pprod(s, r), pinv(s)) == pinv(r), "D_n relation drift")
    return r, s


def make_gn(n: int) -> tuple[Perm, Perm]:
    r, s = make_dn(n)

    def tr(p: Perm, which: int) -> Perm:
        out = list(range(1, 3 * n + 1))
        off = (which - 1) * n
        for j in range(n):
            out[off + j] = off + p[j]
        return tuple(out)

    sr = pprod(s, r)
    return (pprod(pprod(tr(r, 1), tr(s, 2)), tr(s, 3)),
            pprod(pprod(tr(sr, 1), tr(r, 2)), tr(sr, 3)))


def gf8_mul(a: int, b: int) -> int:
    z = 0
    for i in range(3):
        if (b >> i) & 1:
            z ^= a << i
    for i in (4, 3):
        if z & (1 << i):
            z ^= 0b1011 << (i - 3)
    return z


def gf8_inv(a: int) -> int:
    require(1 <= a <= 7, "GF(8) inverse drift")
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise ValueError("GF(8) inverse missing")


def gf8_perm(m: list[list[int]]) -> Perm:
    a, b = m[0]
    c, d = m[1]
    out = [1 if c == 0 else 2 + gf8_mul(a, gf8_inv(c))]
    for x in range(8):
        num = gf8_mul(a, x) ^ b
        den = gf8_mul(c, x) ^ d
        out.append(1 if den == 0 else 2 + gf8_mul(num, gf8_inv(den)))
    return tuple(out)


def direct_sum(a: Perm, b: Perm) -> Perm:
    n = len(a)
    return a + tuple(n + x for x in b)


def build_roof() -> tuple[Perm, Perm]:
    x9, y9 = make_gn(9)
    s = gf8_perm([[1, 0], [1, 1]])
    t = gf8_perm([[4, 3], [1, 5]])
    w = pprod(s, pinv(t))
    x4 = pprod(w, w)
    y4 = pprod(pprod(pinv(s), x4), s)
    return direct_sum(x9, x4), direct_sum(y9, y4)


def d9_coords(p: Perm) -> list[int]:
    r, s = make_dn(9)
    for a in range(9):
        for e in range(2):
            if p == pprod(ppow(r, a), ppow(s, e)):
                return [a, e]
    raise ValueError("D9 coordinate drift")


def block(p: Perm, offset: int, size: int) -> Perm:
    z = tuple(p[offset + i] - offset for i in range(size))
    require(set(z) == set(range(1, size + 1)), "roof block drift")
    return z


def key_for_word(word: list[int], x: Perm, y: Perm, m: int) -> list[Any]:
    f = eval_word(word, (x, y))
    p27, p9 = block(f, 0, 27), block(f, 27, 9)
    return [int(m), [d9_coords(block(p27, 9 * i, 9)) for i in range(3)], list(p9)]


def key_text(key: list[Any]) -> str:
    return "(" + str(int(key[0])) + ";" + ",".join(
        str(int(v)) for pair in key[1] for v in pair
    ) + ";" + ",".join(str(int(v)) for v in key[2]) + ")"


def eval_word(word: Iterable[int], gens: tuple[Perm, Perm]) -> Perm:
    out = ident(len(gens[0]))
    for letter in word:
        require(isinstance(letter, int) and letter and abs(letter) <= 2, "bad signed word")
        g = gens[abs(letter) - 1]
        out = pprod(out, g if letter > 0 else pinv(g))
    return out


def load_artifact() -> list[list[Any]]:
    require(file_sha(ARTIFACT) == ARTIFACT_SHA, "artifact SHA drift")
    obj = json.loads(ARTIFACT.read_bytes())
    rows = obj.get("rows")
    require(obj.get("schema") == "d972-b4-word-key-artifact/v1" and
            obj.get("count") == 972 and isinstance(rows, list) and len(rows) == 972,
            "artifact shape drift")
    require(obj.get("canonical_bytes_sha256") == ROWS_SHA and
            digest(rows) == ROWS_SHA, "artifact row digest drift")
    require(obj.get("source_target_key_digest") == TARGET_SHA and
            obj.get("frozen_tuple_sha256") == TUPLE_SHA and
            digest([r[1] for r in rows]) == TUPLE_SHA, "artifact target digest drift")
    return rows


def row_key(row: list[Any]) -> str:
    return key_text(row[1])


def line_digest(lines: list[str]) -> str:
    return hashlib.sha256(("\n".join(lines) + "\n").encode()).hexdigest()


def search_authenticated_outside() -> str:
    """Search only for a fully lossless, semantically bound outside label.

    Existing campaign receipts often contain a number called 648, or a
    complement of a 324-row image.  Neither is an arithmetic label.  A future
    accepted label must explicitly bind the semantic M, both frozen digests,
    and 648 lossless rows; otherwise this lane remains UNKNOWN.
    """
    for path in ROOT.joinpath("search", "certs").rglob("*.json"):
        try:
            obj = json.loads(path.read_bytes())
        except (OSError, ValueError):
            continue
        if not isinstance(obj, dict):
            continue
        if (obj.get("semantic_roof") == "M=K^(9) intersect N_S4 via D972BuildBase; compact degree 36"
                and obj.get("target_key_digest") == TARGET_SHA
                and obj.get("source_artifact_sha256") == ARTIFACT_SHA
                and isinstance(obj.get("outside_rows"), list)
                and len(obj["outside_rows"]) == 648
                and obj.get("outside_rows_lossless") is True):
            return "AUTHENTICATED_LABEL_FOUND_BUT_NOT_CONSUMED_BY_V1"
    return "UNKNOWN_MISSING_AUTHENTICATED_LABEL"


def compose_shadow(i: int, j: int, words: list[list[Any]], x: Perm, y: Perm) -> tuple[int, Perm]:
    m1, m2 = int(words[i][0]), int(words[j][0])
    f2 = eval_word(words[j][2], (x, y))
    u2 = 2 * m2 + 1
    a = ppow(x, u2)
    b = paper_prod([pinv(f2), ppow(y, u2), f2])
    substituted = eval_word(words[i][2], (a, b))
    return ((2 * m1 * m2 + m1 + m2) % 18, paper_prod([f2, substituted]))


def check(receipt_path: Path) -> dict[str, Any]:
    receipt = json.loads(receipt_path.read_bytes())
    require(receipt.get("schema") == SCHEMA, "schema gate failed")
    require(receipt.get("final_marker") == "D972_POWER_SPECTRUM_GAP_FINAL", "final marker gate failed")
    require(receipt.get("status") == "POWER_SPECTRUM_COMPLETE", "producer status is not complete")
    require(receipt.get("row_count") == 972, "row count gate failed")
    require(receipt.get("semantic_roof") ==
            "M=K^(9) intersect N_S4 via D972BuildBase; compact degree 36" and
            receipt.get("roof_order") == 1469664 and
            receipt.get("pure_quotient_order") == 1469664 and
            receipt.get("source_artifact_sha256") == ARTIFACT_SHA and
            receipt.get("source_artifact_rows_sha256") == ROWS_SHA,
            "semantic roof/source binding drift")
    require(receipt.get("outside_label_status") == "UNKNOWN_MISSING_AUTHENTICATED_LABEL" and
            receipt.get("outside_rows") is None and receipt.get("outside_order_histogram") is None and
            receipt.get("outside_inference_forbidden") is True, "outside fail-closed gate failed")
    require(search_authenticated_outside() == "UNKNOWN_MISSING_AUTHENTICATED_LABEL",
            "outside label search found no consumable authenticated binding")

    words = load_artifact()
    x, y = build_roof()
    rows = receipt.get("rows")
    require(isinstance(rows, list) and len(rows) == 972, "receipt rows missing")
    expected = {row_key(r): (int(r[0]), r[2]) for r in words}
    require(len(expected) == 972, "artifact key collision")
    frozen_keys = sorted(expected)
    require(receipt.get("target_key_digest") == TARGET_SHA, "target digest metadata drift")
    got_keys = [r.get("target_key") for r in rows]
    require(got_keys == frozen_keys, "frozen row-key order drift")

    # Replay every authenticated word and bind it to the producer's lossless f.
    replay_words: list[list[Any]] = []
    row_by_pair: dict[tuple[int, Perm], int] = {}
    row_lines: list[str] = []
    for i, row in enumerate(rows):
        require(row.get("row_index") == i and row.get("settled") is True, "row index/settled drift")
        key = row.get("target_key")
        require(key in expected, "unknown target key")
        m, word = expected[key]
        require(row.get("m") == m, "row m/key mismatch")
        f = tuple(int(v) for v in row.get("f", []))
        require(len(f) == 36 and set(f) == set(range(1, 37)), "lossless compact f drift")
        replay = eval_word(word, (x, y))
        require(f == replay, "common-word roof replay mismatch")
        require(key_text(key_for_word(word, x, y, m)) == key,
                "frozen target key replay mismatch")
        row_by_pair[(m, f)] = i
        replay_words.append([m, word, f])
        row_lines.append(f"{m}|{key}|[" + ",".join(str(v) for v in f) + "]")
    require(len(row_by_pair) == 972, "duplicate lossless shadow rows")
    # The producer row order is now bound to both the authenticated words and
    # the canonical roof key, not merely to a set digest.

    table = receipt.get("product_table")
    require(isinstance(table, list) and len(table) == 972 and
            all(isinstance(r, list) and len(r) == 972 for r in table),
            "product table shape drift")
    row_words = words_for_rows(rows, words)
    computed: list[list[int]] = []
    for i in range(972):
        out: list[int] = []
        for j in range(972):
            m, f = compose_shadow(i, j, row_words, x, y)
            pos = row_by_pair.get((m, f))
            require(pos is not None, "independent product left row set")
            out.append(pos)
        computed.append(out)
    require(table == computed, "serialized product table mismatch")
    product_lines = [",".join(str(v) for v in r) for r in computed]
    require(receipt.get("row_digest_sha256") == line_digest(row_lines), "row digest mismatch")
    require(receipt.get("product_table_sha256") == line_digest(product_lines), "product digest mismatch")

    identity = int(receipt.get("identity_index", -1))
    require(0 <= identity < 972, "identity index range")
    require(all(table[identity][i] == i and table[i][identity] == i for i in range(972)),
            "identity multiplication mismatch")
    orders: list[int] = []
    inverses: list[int] = []
    for i in range(972):
        invs = [j for j, v in enumerate(table[i]) if v == identity and table[j][i] == identity]
        require(len(invs) == 1, "inverse uniqueness mismatch")
        inverses.append(invs[0])
        cur = identity
        order = None
        for n in range(1, 974):
            cur = table[cur][i]
            if cur == identity:
                order = n
                break
        require(order is not None, "exact order missing")
        orders.append(order)
    require(receipt.get("orders") == orders and receipt.get("inverse_indices") == inverses,
            "serialized order/inverse mismatch")
    require(receipt.get("order_histogram") ==
            [[int(k), int(v)] for k, v in sorted(Counter(orders).items())],
            "serialized order histogram mismatch")
    require(receipt.get("orientation_canaries") == {
        "paper_product_is_gap_reverse": True, "lambda_product": True, "identity": True
    }, "orientation canary metadata drift")
    return {"status": "D972_POWER_SPECTRUM_CHECKER_PASS", "row_count": 972,
            "orders": sorted(set(orders)), "outside_label_status": receipt["outside_label_status"]}


def words_for_rows(rows: list[dict[str, Any]], words: list[list[Any]]) -> list[list[Any]]:
    by_key = {row_key(w): w for w in words}
    return [[int(r["m"]), r["target_key"], by_key[r["target_key"]][2]] for r in rows]


def self_test() -> None:
    p = (2, 3, 1)
    q = (1, 3, 2)
    require(paper_prod([p, q]) == pprod(q, p), "paper orientation self-test")
    require((2 * (2 * 1 * 2 + 1 + 2) + 1) % 18 == ((2 * 1 + 1) * (2 * 2 + 1)) % 18,
            "lambda self-test")
    print("D972_POWER_SPECTRUM_CHECKER_SELFTEST_PASS")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--receipt", type=Path, default=Path("ci/out/d972_power_spectrum_v1.json"))
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return 0
    result = check(args.receipt)
    print(json.dumps(result, sort_keys=True))
    print("D972_POWER_SPECTRUM_CHECKER_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
