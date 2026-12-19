"""Canary check: does the mathematician's H1(m,f)/H2(m,f) B3-level formula,
rewritten into PB3-generator-index words (via GAP Reidemeister-Schreier,
scratchpad/koubou158_m2_hexagon_gen.g) and pushed through the 5 cofaces,
evaluate (in E4=Q4 x Pi4[3]) to the SAME group elements as the known-correct
m=0 hexagon construction (f(x,y)*f(x,z)^-1*f(y,z) style, as used by
search/d972_b345_relfrat3_wordexpr_v8.py's build_wordexpr_candidate and by
search/koubou158_L3_radical_v1_1.py's own nabla_b construction at slot 0)?

Comparison is by EVALUATED VALUE in E4 (perm,pc pair), not literal word
text -- GAP's Reidemeister-Schreier rewriting is not word-canonical, so a
literal-byte requirement on the *word* would be ill-posed; value equality
in the same finite quotient used throughout this lane is the operationally
meaningful form of "byte match" available here.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, "search")
import koubou158_L3_core_v1_1 as core  # noqa: E402

ROOT = Path(".")
q3 = json.loads((ROOT / core.Q3_CHIEF).read_text(encoding="utf-8"))
e4 = core.E4(q3)

cofaces_3_4 = q3["formulas"]["cofaces_3_4"]  # 5 slots x 3 pairs (A12,A13,A23)
FIXED_WORD = core.FIXED_WORD


def reduce_word(w):
    return core.reduce_word(w)


def inv_word(w):
    return core.inv_word(w)


def pp_words(words):
    out = []
    for w in reversed(words):
        out.extend(w)
    return reduce_word(out)


def word_substitute(word, images):
    # images: list indexed 0.. for letters 1,2,3,... (pb3-index alphabet)
    out = []
    for letter in word:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else inv_word(img))
        out = reduce_word(out)
    return out


def f2_substitute(word, x_word, y_word):
    out = []
    for letter in word:
        if letter == 1:
            out.extend(x_word)
        elif letter == -1:
            out.extend(inv_word(x_word))
        elif letter == 2:
            out.extend(y_word)
        elif letter == -2:
            out.extend(inv_word(y_word))
        else:
            raise RuntimeError("bad F2 letter")
        out = reduce_word(out)
    return out


def eval_e4(word):
    return e4.eval(word)


# ---- parse GAP output ----
gap_out = (ROOT / "scratchpad" / "koubou158_m2_gap_output.txt").read_text(encoding="utf-8")
# GAP wraps long lines with a trailing backslash-newline; join those first
gap_out = gap_out.replace("\\\n", "")
words_by_tag = {}
for line in gap_out.splitlines():
    line = line.strip()
    m = re.match(r"^(H[12]_WORD_M\d+)\s+(.*)$", line)
    if m:
        tag, rest = m.groups()
        nums = [int(x) for x in rest.split()] if rest.strip() else []
        words_by_tag[tag] = nums

print("parsed tags:", sorted(words_by_tag.keys()))

# ---- ground truth m=0 hexagon per slot ----
gt_h1 = []
gt_h2 = []
for slot in range(5):
    x = cofaces_3_4[slot][0]
    y = cofaces_3_4[slot][2]
    z = inv_word(pp_words([x, y]))
    u = inv_word(pp_words([y, x]))
    fxy = f2_substitute(FIXED_WORD, x, y)
    fxz = f2_substitute(FIXED_WORD, x, z)
    fyz = f2_substitute(FIXED_WORD, y, z)
    fux = f2_substitute(FIXED_WORD, u, x)
    fuy = f2_substitute(FIXED_WORD, u, y)
    h1 = pp_words([fxy, inv_word(fxz), fyz])
    h2 = pp_words([inv_word(fux), inv_word(fxy), fuy])
    gt_h1.append(eval_e4(h1))
    gt_h2.append(eval_e4(h2))

# ---- my construction: PB3-index word -> push through coface -> eval ----
def push_and_eval(pb3_word, slot):
    images = [cofaces_3_4[slot][0], cofaces_3_4[slot][1], cofaces_3_4[slot][2]]
    pb4_word = word_substitute(pb3_word, images)
    return eval_e4(pb4_word), pb4_word


all_results = {}
for m in [0, 2, 3, 5, 6, 8]:
    h1w = words_by_tag.get(f"H1_WORD_M{m}")
    h2w = words_by_tag.get(f"H2_WORD_M{m}")
    if h1w is None or h2w is None:
        print(f"m={m}: MISSING GAP OUTPUT")
        continue
    row = {"h1": [], "h2": []}
    for slot in range(5):
        v1, w1 = push_and_eval(h1w, slot)
        v2, w2 = push_and_eval(h2w, slot)
        row["h1"].append(v1)
        row["h2"].append(v2)
    all_results[m] = row

print()
print("=== CANARY (m=0) ===")
canary_pass = True
for slot in range(5):
    match1 = all_results[0]["h1"][slot] == gt_h1[slot]
    match2 = all_results[0]["h2"][slot] == gt_h2[slot]
    print(f"slot={slot} hex1 match={match1} hex2 match={match2}")
    if not match1 or not match2:
        canary_pass = False
print("CANARY_PASS =", canary_pass)

# save raw data for cert-writing later
import pickle
with open("scratchpad/koubou158_m2_canary_raw.pkl", "wb") as fh:
    pickle.dump({"all_results": all_results, "gt_h1": gt_h1, "gt_h2": gt_h2,
                 "canary_pass": canary_pass, "words_by_tag": words_by_tag}, fh)
print("saved raw data")
