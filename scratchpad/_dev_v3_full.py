import re, sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from _dev_v3_core import parse_word, invert_word, word_power
from _dev_v3_pbcoords import pbcoords, exp_sum, FORWARD, REVERSE
from _dev_v3_tc import ToddCoxeter, GEN_IDX

REPO_ROOT = r"C:\Users\81905\Desktop\shadow-atelier"

# ---------------------------------------------------------------------------
# Load DEEP15 window records (shared registered-universe data, not producer code)
# ---------------------------------------------------------------------------

def load_deep15_records():
    path = os.path.join(REPO_ROOT, "search", "iso_census83_deep15_data.g")
    text = open(path, encoding='utf-8').read()
    recs = re.findall(r'rec\(index:=(\d+), id:=\[\s*(\d+),\s*(\d+)\s*\], words:=\[(.*?)\]\)', text, re.S)
    out = []
    for idx, id1, id2, wordsblob in recs:
        words = re.findall(r'"(.*?)"', wordsblob)
        out.append({"index": int(idx), "id": [int(id1), int(id2)], "words": words})
    return out


def get_window_words(id2):
    recs = load_deep15_records()
    cands = [r for r in recs if r["id"] == [1152, id2]]
    if id2 == 154161:
        assert len(cands) == 1
        return cands[0]["words"]
    elif id2 == 154163:
        # two records exist; use the one NOT starting with a^-6
        good = [r for r in cands if not r["words"][0].startswith("a^-6")]
        assert len(good) == 1, [r["words"][0] for r in cands]
        return good[0]["words"]
    else:
        raise ValueError(id2)


# ---------------------------------------------------------------------------
# m0 pins (given directly in the frozen math spec, not read from producer cert)
# ---------------------------------------------------------------------------

M0_SPEC = {
    154161: word_power([1], -6),          # x^-6
    154163: word_power([-1, -2], 3),       # (x^-1*y^-1)^3
}


def build_relators(window_words, m0):
    relators = []
    for wstr in window_words:
        sword = parse_word(wstr)
        w, k = pbcoords(sword)
        mword = w + word_power(m0, -k)
        relators.append(mword)
    return relators


def build_group(relators, max_cosets=5000):
    tc = ToddCoxeter(relators, max_cosets=max_cosets)
    order = tc.run()
    table = tc.final_table  # order x 4, columns: idx0=x,1=x^-1,2=y,3=y^-1
    X = [table[c][0] for c in range(order)]
    Xinv = [table[c][1] for c in range(order)]
    Y = [table[c][2] for c in range(order)]
    Yinv = [table[c][3] for c in range(order)]
    return order, X, Xinv, Y, Yinv


def ev_word(word, X, Xinv, Y, Yinv, start=0):
    cur = start
    for t in word:
        if t == 1:
            cur = X[cur]
        elif t == -1:
            cur = Xinv[cur]
        elif t == 2:
            cur = Y[cur]
        elif t == -2:
            cur = Yinv[cur]
        else:
            raise ValueError(t)
    return cur


if __name__ == '__main__':
    recs = load_deep15_records()
    for r in recs:
        if r['id'][0] == 1152:
            print(r['id'], len(r['words']), r['words'][0])

    for id2 in (154161, 154163):
        words = get_window_words(id2)
        print(id2, 'n_words=', len(words), 'first=', words[0])
        m0 = M0_SPEC[id2]
        relators = build_relators(words, m0)
        order, X, Xinv, Y, Yinv = build_group(relators)
        print(' order=', order)
        cbar_inv = ev_word(m0, X, Xinv, Y, Yinv)  # should equal ev(m0); this IS c-bar^{-1} by pin
        # kappa = order of ev(m0) as a permutation
        cur = 0
        kord = 0
        start = ev_word(m0, X, Xinv, Y, Yinv)
        cur = start
        kord = 1
        while cur != 0:
            cur = ev_word(m0, X, Xinv, Y, Yinv, start=cur)
            kord += 1
            if kord > 5000:
                raise RuntimeError("order search exceeded bound")
        print(' kappa=', kord)
