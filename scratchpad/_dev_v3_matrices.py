import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from _dev_v3_linalg import build_window, fox2, RREFTracker, reduce_track
from _dev_v3_pbcoords import pbcoords
from _dev_v3_core import invert_word, word_power, parse_word

REPO_ROOT = r"C:\Users\81905\Desktop\shadow-atelier"


def load_cert():
    with open(os.path.join(REPO_ROOT, "search", "certs", "koubou83_survival_v3_20260822.json"), encoding='utf-8') as f:
        return json.load(f)


def Phi_vec(sigma_word, m0, X, Xinv, Y, Yinv, degree):
    w, k = pbcoords(sigma_word)
    mword = w + word_power(m0, -k)
    fvec, ev = fox2(mword, X, Xinv, Y, Yinv, degree)
    assert ev == 0, ("Phi: mword not identity, ev=%d" % ev)
    return fvec | ((k % 2) << (2 * degree))


# ---- GF2 matrix-as-columns helpers (matrix = list of d column-bitmask ints) ----

def mat_identity(d):
    return [1 << i for i in range(d)]


def mat_mul(A, B, d):
    # (A@B) column i = XOR over k where bit k of B[i] set: A[k]
    out = [0] * d
    for i in range(d):
        acc = 0
        b = B[i]
        while b:
            k = (b & -b).bit_length() - 1
            acc ^= A[k]
            b &= b - 1
        out[i] = acc
    return out


def mat_add(A, B, d):
    return [A[i] ^ B[i] for i in range(d)]


def mat_eq(A, B):
    return A == B


def build_basis_and_S(id2, verbose=True):
    info = build_window(id2)
    X, Xinv, Y, Yinv = info['X'], info['Xinv'], info['Y'], info['Yinv']
    degree = info['degree']
    m0 = info['m0']
    words = info['words']

    tracker = RREFTracker()
    for low, (v, _c) in info['U_pivots'].items():
        tracker.add_seed(v)

    accepted_words = []
    coeff_counter = 0
    for wstr in words:
        sw = parse_word(wstr)
        vec = Phi_vec(sw, m0, X, Xinv, Y, Yinv, degree)
        added = tracker.try_add_basis(vec, 1 << coeff_counter)
        if added:
            accepted_words.append(sw)
            coeff_counter += 1
    d = len(accepted_words)
    assert d == info['dim_V'], (d, info['dim_V'])

    def red_coords(vec):
        v2, c2 = reduce_track(vec, 0, tracker.pivots)
        assert v2 == 0, "red_coords: vector not in span (remainder nonzero)"
        return c2

    def S_of_letter(letter):
        # conjugate each basis word by the given signed generator (1,-1,2,-2 -> use +-1/+-2 sigma letter)
        cols = []
        for n_i in accepted_words:
            conj = [letter] + n_i + [-letter]
            vec = Phi_vec(conj, m0, X, Xinv, Y, Yinv, degree)
            cols.append(red_coords(vec))
        return cols

    S1 = S_of_letter(1)
    S2 = S_of_letter(2)
    S1inv = S_of_letter(-1)
    S2inv = S_of_letter(-2)

    I = mat_identity(d)
    check_S1_inv = mat_eq(mat_mul(S1, S1inv, d), I)
    check_S2_inv = mat_eq(mat_mul(S2, S2inv, d), I)
    braid_ok = mat_eq(mat_mul(mat_mul(S1, S2, d), S1, d), mat_mul(mat_mul(S2, S1, d), S2, d))

    def S_of_word(sw):
        M = I
        table = {1: S1, -1: S1inv, 2: S2, -2: S2inv}
        for t in sw:
            M = mat_mul(M, table[t], d)
        return M

    all_words_identity = True
    bad_words = []
    for wstr in words:
        sw = parse_word(wstr)
        M = S_of_word(sw)
        if not mat_eq(M, I):
            all_words_identity = False
            bad_words.append(wstr)

    if verbose:
        print(id2, 'd=', d, 'S1Sinv1=I:', check_S1_inv, 'S2Sinv2=I:', check_S2_inv,
              'braid:', braid_ok, 'all N-words -> I:', all_words_identity, 'bad:', len(bad_words))

    return dict(info=info, accepted_words=accepted_words, d=d, X=X, Xinv=Xinv, Y=Y, Yinv=Yinv,
                degree=degree, m0=m0, tracker=tracker, red_coords=red_coords,
                S1=S1, S2=S2, S1inv=S1inv, S2inv=S2inv, S_of_word=S_of_word,
                check_S1_inv=check_S1_inv, check_S2_inv=check_S2_inv, braid_ok=braid_ok,
                all_words_identity=all_words_identity, bad_words=bad_words)


if __name__ == '__main__':
    for id2 in (154161, 154163):
        build_basis_and_S(id2)
