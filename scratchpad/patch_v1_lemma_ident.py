import json
from pathlib import Path

p = Path("search/certs/koubou83_b1_linear_v1_20260822.json")
d = json.loads(p.read_text(encoding="utf-8"))

d["lemma_IDENT_and_correction_2026_08_22"] = {
    "lemma_IDENT": (
        "settled <=> T_{-1,1}-stable <=> (under f_c=1, pinned by "
        "docs/文献ゲート_05_complex_conjugation_fc.md) exactly the B1 "
        "mirror-innerness question this cert tests"
    ),
    "correction": (
        "the contradiction is resolved as a WINDOW MIX-UP, not a computation "
        "error: witness A (trace 353) and witness B (trace 283) tested in "
        "this cert are NOT the 1076-series witness that established "
        "|GT^settled(N')|=2 and GS-GAP-1=CLOSED ([-1,1] genuine shadow) -- "
        "that witness has trace 231 mod 691 (see "
        "search/certs/koubou83_b1_linear_v2_20260822.json). The FAIL "
        "results in this cert are UNCHANGED and remain a correct finding "
        "for THOSE two windows specifically."
    ),
    "reading_retracted": (
        "the '[-1,1] stands as a LIVE non-arithmetic settled-shadow "
        "candidate' language in overall_reading above is RETRACTED for "
        "witness A and witness B: correct reading is '[-1,1] is not "
        "settled for these two windows, hence not even an element of X' "
        "there' -- this cert's own claim_boundary field remains accurate "
        "and is not affected."
    ),
    "successor_cert": (
        "search/certs/koubou83_b1_linear_v2_20260822.json (S1 window "
        "identification + S2 rerun on the TRUE 1076 witness, trace 231, "
        "which returns PASS matching the mathematician prediction)"
    ),
}

text = json.dumps(d, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
p.write_text(text, encoding="utf-8")
readback = p.read_text(encoding="utf-8")
assert readback == text
print("patched", p)
