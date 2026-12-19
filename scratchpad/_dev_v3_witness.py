import sys, os
sys.path.insert(0, r"C:\Users\81905\Desktop\shadow-atelier\crosscheck")
import check_koubou83_survival_v3 as C


def solve_for_xi(A1, A2, r1, r2, d):
    """Full Gaussian elimination + back-substitution to extract an explicit
    solution xi (d-bit int) of A1.xi=r1 and A2.xi=r2, when consistent."""
    def cols_to_rows(A, d):
        rows = [0] * d
        for i in range(d):
            col = A[i]
            for k in range(d):
                if (col >> k) & 1:
                    rows[k] |= (1 << i)
        return rows
    rows1 = cols_to_rows(A1, d)
    rows2 = cols_to_rows(A2, d)
    all_rows = list(zip(rows1, [((r1 >> k) & 1) for k in range(d)])) + \
               list(zip(rows2, [((r2 >> k) & 1) for k in range(d)]))
    pivots = []  # list of (pivot_col, coef, rhs)
    for coef, rhs in all_rows:
        c, r = coef, rhs
        for pc, pcoef, prhs in pivots:
            if (c >> pc) & 1:
                c ^= pcoef
                r ^= prhs
        if c == 0:
            if r == 1:
                return False, None  # inconsistent
            continue
        low = (c & -c).bit_length() - 1
        pivots.append((low, c, r))
    # back substitution, process pivots in descending pivot-column order
    pivots_sorted = sorted(pivots, key=lambda t: -t[0])
    solved = {}
    for pc, c, r in pivots_sorted:
        val = r
        cc = c & ~(1 << pc)
        xx = cc
        while xx:
            k = (xx & -xx).bit_length() - 1
            if k in solved:
                val ^= solved[k]
            xx &= xx - 1
        solved[pc] = val
    xi = 0
    for pc, val in solved.items():
        if val:
            xi |= (1 << pc)
    return True, xi


def matvec(A, x, d):
    out = 0
    xx = x
    while xx:
        k = (xx & -xx).bit_length() - 1
        out ^= A[k]
        xx &= xx - 1
    return out


def build_witness_word(xi, accepted_words):
    w = []
    for i, aw in enumerate(accepted_words):
        if (xi >> i) & 1:
            w = C.concat_reduced(w, aw)
    return w


def process(id2, rep_name='order2'):
    cert = C.load_cert()
    bs = C.build_basis_and_S(id2)
    d = bs['d']
    key = '1152_%d' % id2
    w_cert = cert['windows'][key]
    rep_cert = next(r for r in w_cert['representatives'] if r['representative'] == rep_name)
    res = C.process_representative(bs, rep_cert)
    A1, A2, r1, r2 = res['A1'], res['A2'], res['r1'], res['r2']
    consistent, xi = solve_for_xi(A1, A2, r1, r2, d)
    print(id2, rep_name, 'consistent=', consistent)
    if not consistent:
        return None
    # verify
    ok1 = matvec(A1, xi, d) == r1
    ok2 = matvec(A2, xi, d) == r2
    print('  verify A1.xi==r1:', ok1, ' A2.xi==r2:', ok2)

    accepted_words = bs['accepted_words']
    wword = build_witness_word(xi, accepted_words)
    print('  xi popcount:', bin(xi).count('1'), 'witness word length (after free reduction):', len(wword))

    F = rep_cert['f_sigma_word']
    fw = C.concat_reduced(F, wword)
    invfw = C.invert_word(fw)
    R1p = [1] + invfw + [2] + fw + [-2, -1] + fw
    R2p = invfw + [2] + fw + [1] + invfw + [-1, -2]

    m0 = bs['m0']
    X, Xinv, Y, Yinv, degree = bs['X'], bs['Xinv'], bs['Y'], bs['Yinv'], bs['degree']
    red_coords = bs['red_coords']

    r1p_vec = C.Phi_vec(R1p, m0, X, Xinv, Y, Yinv, degree)
    r2p_vec = C.Phi_vec(R2p, m0, X, Xinv, Y, Yinv, degree)
    r1p = red_coords(r1p_vec)
    r2p = red_coords(r2p_vec)
    print('  direct Phi-only check: red(Phi(R1(f.w)))=', r1p, ' red(Phi(R2(f.w)))=', r2p, ' (0 means passes)')

    return dict(id2=id2, xi=xi, d=d, wword=wword, fw=fw, r1p=r1p, r2p=r2p,
                F=F, ok1=ok1, ok2=ok2, accepted_words=accepted_words)


if __name__ == '__main__':
    for id2 in (154161, 154163):
        process(id2)
