import sys, os, json
sys.path.insert(0, r"C:\Users\81905\Desktop\shadow-atelier\crosscheck")
import check_koubou83_survival_v3 as C2
import check_koubou83_survival_k3 as C3


def gf3_reduce(v, pivots):
    v2, _c = C3.gf3_reduce_track(v, [0] * len(v), pivots)
    return v2


def build_full_tracker3(id2):
    w3 = C3.build_window3(id2)
    degree = w3['degree']
    m0 = w3['m0']
    X, Xinv, Y, Yinv = w3['X'], w3['Xinv'], w3['Y'], w3['Yinv']

    words = C2.get_window_words(id2)

    tracker_pivots = dict(w3['U3_pivots'])  # seed with U3 (coeff irrelevant, use dummy zero coeff dim)
    # rebuild seed pivots with coeff-dim = 0 (we don't need coeffs for this task, only remainder)
    seeded = {}
    for low, (row, _coeff) in w3['U3_pivots'].items():
        seeded[low] = (row + [0], [])  # pad to 2*degree+1 (the extra [t3] coord)
    accepted_count = 0
    for wstr in words:
        sw = C2.parse_word(wstr)
        wxy, k = C2.pbcoords(sw)
        mword = wxy + C2.word_power(m0, -k)
        fvec, ev = C3.fox3(mword, X, Xinv, Y, Yinv, degree)
        assert ev == 0
        vec = fvec + [k % 3]
        v2, _c = C3.gf3_reduce_track(vec, [], seeded)
        if not C3.gf3_is_zero(v2):
            low = C3.gf3_low_nonzero(v2)
            lead = v2[low]
            inv = C3.INV3[lead]
            seeded[low] = (C3.gf3_vec_scale(v2, inv), [])
            accepted_count += 1
    print(id2, 'accepted basis words:', accepted_count, 'expect dim_V3=', w3['dim_V3'])
    return w3, seeded


def Phi3_vec_full(sigma_word, m0, X, Xinv, Y, Yinv, degree, assert_ev=True):
    w, k = C2.pbcoords(sigma_word)
    mword = w + C2.word_power(m0, -k)
    fvec, ev = C3.fox3(mword, X, Xinv, Y, Yinv, degree)
    if assert_ev and ev != 0:
        raise AssertionError("ev=%d not identity" % ev)
    return fvec + [k % 3], ev


def main():
    with open(r"C:\Users\81905\Desktop\shadow-atelier\search\certs\koubou83_k3_witness_export_v1_20260822.json", encoding='utf-8') as f:
        export = json.load(f)

    for id2 in (154161, 154163):
        print("=" * 20, id2)
        w3, tracker = build_full_tracker3(id2)
        m0 = w3['m0']
        X, Xinv, Y, Yinv, degree = w3['X'], w3['Xinv'], w3['Y'], w3['Yinv'], w3['degree']
        key = "1152_%d" % id2
        rows = export['windows'][key]['rows']

        for label, r in rows.items():
            f_sigma = r['f_sigma']
            w_word = r['w']
            k_word = r['k']
            fpp = r['fpp']

            fw = C2.concat_reduced(f_sigma, w_word)
            reconstructed_fpp = C2.concat_reduced(fw, k_word)
            fpp_match = (reconstructed_fpp == fpp)

            try:
                vec_fpp, ev_fpp = Phi3_vec_full(fpp, m0, X, Xinv, Y, Yinv, degree, assert_ev=False)
                red_fpp = gf3_reduce(vec_fpp, tracker)
                fpp_reduces_to_zero = C3.gf3_is_zero(red_fpp)
            except Exception as e:
                ev_fpp, fpp_reduces_to_zero = 'ERR:%s' % e, None

            print(label, 'fpp_reconstruction_match=', fpp_match,
                  'ev(fpp)=', ev_fpp, 'Phi3_red(fpp)_is_zero=', fpp_reduces_to_zero)

            if label in ('PC-fam-n4', 'C6-elt2', 'C6-elt3', 'C6-elt4', 'C6-elt5', 'C6-elt6'):
                invfw = C2.invert_word(fw)
                R1 = [1] + invfw + [2] + fw + [-2, -1] + fw
                R2 = invfw + [2] + fw + [1] + invfw + [-1, -2]
                v1, ev1 = Phi3_vec_full(R1, m0, X, Xinv, Y, Yinv, degree, assert_ev=False)
                v2, ev2 = Phi3_vec_full(R2, m0, X, Xinv, Y, Yinv, degree, assert_ev=False)
                r1red = gf3_reduce(v1, tracker)
                r2red = gf3_reduce(v2, tracker)
                print('   ev1=', ev1, 'ev2=', ev2,
                      'R1_reduces_to_zero=', C3.gf3_is_zero(r1red), ' R2_reduces_to_zero=', C3.gf3_is_zero(r2red))


if __name__ == '__main__':
    main()
