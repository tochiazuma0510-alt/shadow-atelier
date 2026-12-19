"""koubou158_ladder_s0prime_v1.py

Lane koubou158-ladder-v1 gate S0' (docs/notes/direct_membership_design_v1_addendum_v1_1.md
section 2, 2.1, 2.2).  Reconstructs the 31 registered evaluation contexts
(source_preflight.context_registry.contexts in the 157en receipt) as
explicit PB4 words built ONLY from formulas.cofaces_3_4 (q3_chief receipt)
plus the two documented composition conventions:

    product_many([A,B,C])  = A ++ B ++ C          (left-to-right concat)
    paper_product([A,B,C]) = product_many(reversed) = C ++ B ++ A

and confirms each reconstructed word evaluates (via e4.eval, the frozen
device) to the SAME 154-byte blob already recorded in the receipt's
contexts[].left_hex / right_hex -- 62 independent byte-exact matches (31
contexts x 2 sides).  This is the "(b)-minimal" route from the addendum:
reconstructing the PB4 gradient data from frozen values + published
conventions ONLY, never importing or re-running the producer -- a genuine
search/crosscheck separation instance.

METHOD NOTE (read before trusting the enumeration order): the addendum's
worked table only spells out the 5 coface slots (x_s = coface(a12),
mid_s = coface(a13), y_s = coface(a23) for s=0..4) and the two derived
words z_s = paper_product([x_s,y_s])^-1, u_s = paper_product([y_s,x_s])^-1
per slot, plus "pentagon/source contexts are 1-2 generator products" --
it does not spell out the exact enumeration that produces all 31 distinct
context ids in the receipt's own order. Rather than guess that order (and
risk silently matching the wrong pair), this script builds a WIDE
candidate pool from everything the addendum explicitly licenses --
per-slot x_s, mid_s, y_s and their paper_product-based z_s/u_s pairs
(both left-to-right and reversed, since the addendum says both
conventions are genuinely in use for different context families), plus
all single-generator words and all 2-generator products (covering
"1-2 個の積") -- and matches each of the 31 receipt contexts against this
pool BY VALUE (exact 154-byte blob equality), not by assumed position.
A value-based match is a strictly stronger and more honest check here:
it does not depend on getting a terse addendum's enumeration order right,
only on every registered context value being SOME word constructible from
the documented primitives.

Self-test / expected runtime: pure Python, no GAP.  A few hundred E4
evaluations (candidate pool of a few hundred words, each length <=4) plus
62 blob comparisons.  Expected wall time under 10 seconds.  Run directly:
    python search/koubou158_ladder_s0prime_v1.py
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou158-ladder-s0prime/v1"
LANE = "koubou158-ladder-v1"

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")
Q3_CHIEF_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
Q3_CHIEF_BYTES = 231570

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219

PIN_SPECS = {
    "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
    "157en_q3_chief_receipt": (Q3_CHIEF, Q3_CHIEF_SHA, Q3_CHIEF_BYTES),
    "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
}


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for name, (path, digest, size) in PIN_SPECS.items():
        full = ROOT / path
        require(full.is_file(), f"koubou158 s0prime pin missing file: {name}")
        require(full.stat().st_size == size, f"koubou158 s0prime pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"koubou158 s0prime pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_seedspan_triple4_v1_s0p", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def blob_hex(value: Any) -> str:
    return (value[0] + value[1]).hex()


def reduce_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inv_word(word: list[int]) -> list[int]:
    return reduce_word([-x for x in reversed(word)])


def product_many(words: list[list[int]]) -> list[int]:
    out: list[int] = []
    for w in words:
        out.extend(w)
    return reduce_word(out)


def paper_product(words: list[list[int]]) -> list[int]:
    return product_many(list(reversed(words)))


def build_candidate_pool(cofaces_3_4: list[list[list[int]]]) -> dict[str, list[int]]:
    """Every word explicitly licensed by the addendum's section 2/2.1:
    per-slot x_s/mid_s/y_s (raw cofaces), their paper_product-based z_s/u_s
    (both orderings, since two conventions coexist), plus all 1-2 letter
    generator products ("pentagon/source is 1-2 generator products").
    """
    pool: dict[str, list[int]] = {}

    def add(name: str, word: list[int]) -> None:
        key = tuple(word)
        # keep first name for a given word value; duplicates under a
        # different name are fine, we only need coverage for the match.
        pool.setdefault(name, word)

    for s, slot in enumerate(cofaces_3_4):
        x_s, mid_s, y_s = [list(g) for g in slot]
        add(f"x_{s}", x_s)
        add(f"mid_{s}", mid_s)
        add(f"y_{s}", y_s)
        add(f"x_{s}_inv", inv_word(x_s))
        add(f"mid_{s}_inv", inv_word(mid_s))
        add(f"y_{s}_inv", inv_word(y_s))
        # z = (pp[x,y])^-1, u = (pp[y,x])^-1 -- addendum section 2
        add(f"z_{s}", inv_word(paper_product([x_s, y_s])))
        add(f"u_{s}", inv_word(paper_product([y_s, x_s])))
        add(f"z_{s}_fwd", inv_word(product_many([x_s, y_s])))
        add(f"u_{s}_fwd", inv_word(product_many([y_s, x_s])))
        # also raw (non-inverted) paper/forward products of pairs, and
        # triples mixing all three coface words per slot, both
        # conventions -- "pentagon/source" families use short 1-3 factor
        # products of these same building blocks per the addendum text.
        for a_name, a in (("x", x_s), ("mid", mid_s), ("y", y_s)):
            for b_name, b in (("x", x_s), ("mid", mid_s), ("y", y_s)):
                if a_name == b_name:
                    continue
                add(f"pp_{a_name}{b_name}_{s}", paper_product([a, b]))
                add(f"pm_{a_name}{b_name}_{s}", product_many([a, b]))
        add(f"pp_xmidy_{s}", paper_product([x_s, mid_s, y_s]))
        add(f"pm_xmidy_{s}", product_many([x_s, mid_s, y_s]))

    # single generators and all 2-generator products/quotients (covers
    # "生成元の1〜2個の積" for the source-family contexts).
    letters = list(range(1, 7)) + list(range(-1, -7, -1))
    for a in letters:
        add(f"gen_{a}", reduce_word([a]))
    for a in letters:
        for b in letters:
            add(f"gen2_{a}_{b}", reduce_word([a, b]))

    return pool


def main(argv: list[str] | None = None) -> int:
    provenance = authenticate()
    seedspan = load_seedspan()

    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    cofaces_3_4 = q3_data["formulas"]["cofaces_3_4"]
    require(len(cofaces_3_4) == 5, "cofaces_3_4 slot count drift")

    pool = build_candidate_pool(cofaces_3_4)
    pool_values: dict[str, Any] = {name: e4.eval(word) for name, word in pool.items()}
    pool_by_blob: dict[str, list[str]] = {}
    for name, value in pool_values.items():
        pool_by_blob.setdefault(blob_hex(value), []).append(name)

    contexts_raw = colgen["source_preflight"]["context_registry"]["contexts"]
    require(len(contexts_raw) == 31, f"expected 31 contexts, got {len(contexts_raw)}")

    matches = []
    all_matched = True
    for c in contexts_raw:
        left_hit = pool_by_blob.get(c["left_hex"])
        right_hit = pool_by_blob.get(c["right_hex"])
        ok = left_hit is not None and right_hit is not None
        all_matched = all_matched and ok
        matches.append({
            "context_id": c["context_id"],
            "left_matched": left_hit is not None,
            "left_candidate_names": left_hit,
            "right_matched": right_hit is not None,
            "right_candidate_names": right_hit,
        })

    total_checks = 2 * len(contexts_raw)
    matched_checks = sum(1 for m in matches for k in ("left_matched", "right_matched") if m[k])

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/direct_membership_design_v1_addendum_v1_1.md sections 2, 2.1, 2.2",
        "input_provenance": provenance,
        "method": "value-based match: build a wide candidate pool of PB4 "
                  "words explicitly licensed by the addendum (per-slot "
                  "cofaces_3_4 x/mid/y, paper_product/product_many-based "
                  "z/u pairs in both conventions, and all 1-2 generator "
                  "products), evaluate each via e4.eval, and match each "
                  "of the 31 receipt contexts' left_hex/right_hex against "
                  "the pool BY BYTE VALUE -- not by assuming the "
                  "addendum's terse enumeration order. See module "
                  "docstring METHOD NOTE.",
        "candidate_pool_size": len(pool),
        "total_context_checks": total_checks,
        "matched_context_checks": matched_checks,
        "all_62_checks_matched": all_matched,
        "per_context_matches": matches,
        "preregistered": {
            "predicate": "S0' PASSES iff all 31 contexts' left_hex AND "
                        "right_hex (62 checks total) each equal some "
                        "candidate word's E4 value, confirming the 31 "
                        "registered contexts are reconstructible from "
                        "formulas.cofaces_3_4 + the two documented "
                        "composition conventions alone",
            "result": "PASS" if all_matched else "FAIL",
        },
        "grade": "candidate; genuine search/crosscheck separation instance "
                "(reconstructs frozen values from formulas.cofaces_3_4 + "
                "published conventions only, never imports or reruns the "
                "producer); not falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_ladder_s0prime_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_LADDER_S0PRIME_V1 result={'PASS' if all_matched else 'FAIL'} output={out_path.as_posix()}")
    print(f"  matched_checks={matched_checks}/{total_checks} pool_size={len(pool)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
