import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from _dev_v3_linalg import build_window, fox2, RREFTracker, add_row, reduce_track, lowbit_index
from _dev_v3_pbcoords import pbcoords
from _dev_v3_core import invert_word, word_power, parse_word

REPO_ROOT = r"C:\Users\81905\Desktop\shadow-atelier"


def load_cert():
    with open(os.path.join(REPO_ROOT, "search", "certs", "koubou83_survival_v3_20260822.json"), encoding='utf-8') as f:
        return json.load(f)


def Phi(sigma_word, m0, X, Xinv, Y, Yinv, degree, assert_ev1):
    w, k = pbcoords(sigma_word)
    mword = w + word_power(m0, -k)
    fvec, ev = fox2(mword, X, Xinv, Y, Yinv, degree)
    if assert_ev1:
        assert ev == 0, "Phi: mword does not evaluate to identity (ev=%d): sigma_word len=%d" % (ev, len(sigma_word))
    parity = k % 2
    return fvec | (parity << (2 * degree)), ev, k


def test_window(id2):
    info = build_window(id2)
    X, Xinv, Y, Yinv = info['X'], info['Xinv'], info['Y'], info['Yinv']
    degree = info['degree']
    m0 = info['m0']
    words = info['words']

    # basis extraction: seed RREF with U rows, then feed window words in order
    tracker = RREFTracker()
    for low, (v, _c) in info['U_pivots'].items():
        tracker.add_seed(v)
    accepted_idx = []
    accepted_words = []
    coeff_counter = 0
    for i, wstr in enumerate(words):
        sw = parse_word(wstr)
        vec, ev, k = Phi(sw, m0, X, Xinv, Y, Yinv, degree, assert_ev1=True)
        added = tracker.try_add_basis(vec, 1 << coeff_counter)
        if added:
            accepted_idx.append(i)
            accepted_words.append(sw)
            coeff_counter += 1
    d_basis = len(accepted_words)
    print(id2, 'accepted basis words:', d_basis, 'of', len(words), 'expect dim_V=', info['dim_V'])
    assert d_basis == info['dim_V']

    # test Phi on R1/R2-like: first just test PBcoords/ev(mword) behavior on a raw F word
    cert = load_cert()
    key = '1152_%d' % id2
    w = cert['windows'][key]
    for rep in w['representatives']:
        F = rep['f_sigma_word']
        invF = invert_word(F)
        j = rep.get('m')
        rep_name = rep['representative']
        if rep_name == 'order2':
            R1 = [1] + invF + [2] + F + [-2, -1] + F
            R2 = invF + [2] + F + [1] + invF + [-1, -2]
        else:
            R1 = [1] + invF + [2] + F + [-2, -1] + F
            R2 = invF + [2] + F + [1] + invF + [-1, -2]
        for name, R in (('R1', R1), ('R2', R2)):
            try:
                w_, k_ = pbcoords(R)
                mword = w_ + word_power(m0, -k_)
                fvec, ev = fox2(mword, X, Xinv, Y, Yinv, degree)
                print(' ', rep_name, name, 'PBcoords OK, ev(mword)=', ev, '(0=identity)')
            except AssertionError as e:
                print(' ', rep_name, name, 'PBcoords FAILED:', e)


if __name__ == '__main__':
    for id2 in (154161, 154163):
        test_window(id2)
