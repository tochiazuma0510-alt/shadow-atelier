import sys, os
sys.path.insert(0, r"C:\Users\81905\Desktop\shadow-atelier\crosscheck")
import check_koubou83_survival_v3 as C2
from collections import deque

P = 5
INVP = {i: pow(i, -1, P) for i in range(1, P)}


def gfp_vec_add(a, b): return [(x + y) % P for x, y in zip(a, b)]
def gfp_vec_sub(a, b): return [(x - y) % P for x, y in zip(a, b)]
def gfp_vec_scale(a, s): return [(x * s) % P for x in a]
def gfp_is_zero(v): return all(x == 0 for x in v)
def gfp_low_nonzero(v):
    for i, x in enumerate(v):
        if x != 0:
            return i
    return None


def gfp_reduce_track(v, coeff, pivots):
    v = list(v); coeff = list(coeff)
    while True:
        low = gfp_low_nonzero(v)
        if low is None:
            break
        pv = pivots.get(low)
        if pv is None:
            break
        prow, pcoeff = pv
        factor = v[low]
        v = gfp_vec_sub(v, gfp_vec_scale(prow, factor))
        coeff = gfp_vec_sub(coeff, gfp_vec_scale(pcoeff, factor))
    return v, coeff


def gfp_add_row(v, coeff, pivots):
    v2, c2 = gfp_reduce_track(v, coeff, pivots)
    if not gfp_is_zero(v2):
        low = gfp_low_nonzero(v2)
        inv = INVP[v2[low]]
        pivots[low] = (gfp_vec_scale(v2, inv), gfp_vec_scale(c2, inv))
        return True
    return False


def foxp(word, X, Xinv, Y, Yinv, degree):
    p = [0] * degree
    q = [0] * degree
    prefix = 0
    for t in word:
        if t == 1:
            p[prefix] = (p[prefix] + 1) % P
            prefix = X[prefix]
        elif t == -1:
            prefix = Xinv[prefix]
            p[prefix] = (p[prefix] - 1) % P
        elif t == 2:
            q[prefix] = (q[prefix] + 1) % P
            prefix = Y[prefix]
        elif t == -2:
            prefix = Yinv[prefix]
            q[prefix] = (q[prefix] - 1) % P
        else:
            raise ValueError(t)
    return p + q, prefix


def build_Dp_rows(X, Y, degree):
    rows = []
    for i in range(degree):
        row = [0]*degree; row[X[i]] = (row[X[i]]+1)%P; row[i] = (row[i]-1)%P
        rows.append(row)
    for i in range(degree):
        row = [0]*degree; row[Y[i]] = (row[Y[i]]+1)%P; row[i] = (row[i]-1)%P
        rows.append(row)
    return rows


def kernel_of_rows_p(rows, domain_dim):
    pivots = {}
    kernel_basis = []
    for i in range(domain_dim):
        v = rows[i]; coeff = [0]*domain_dim; coeff[i] = 1
        if not gfp_add_row(v, coeff, pivots):
            v2, c2 = gfp_reduce_track(v, coeff, pivots)
            assert gfp_is_zero(v2)
            kernel_basis.append(c2)
    return len(pivots), kernel_basis


def build_window_p(id2):
    info2 = C2.build_window(id2)
    X, Xinv, Y, Yinv = info2['X'], info2['Xinv'], info2['Y'], info2['Yinv']
    degree = info2['degree']; m0 = info2['m0']; kappa = info2['kappa']

    Dp_rows = build_Dp_rows(X, Y, degree)
    rank_Dp, ker_basis_p = kernel_of_rows_p(Dp_rows, 2*degree)
    dim_ker_Dp = len(ker_basis_p)

    cbar_inv = C2.ev_word(m0, X, Xinv, Y, Yinv)
    word_of = [None]*degree; word_of[0] = []
    dq = deque([0])
    while dq:
        c = dq.popleft()
        for arr, tok in ((X,1),(Xinv,-1),(Y,2),(Yinv,-2)):
            nxt = arr[c]
            if word_of[nxt] is None:
                word_of[nxt] = word_of[c]+[tok]; dq.append(nxt)

    def rightmul_from(start, word):
        cur = start
        for t in word:
            if t==1: cur=X[cur]
            elif t==-1: cur=Xinv[cur]
            elif t==2: cur=Y[cur]
            elif t==-2: cur=Yinv[cur]
        return cur

    permL = [rightmul_from(cbar_inv, word_of[h]) for h in range(degree)]

    def apply_phi_p(vec2d):
        p = vec2d[:degree]; q = vec2d[degree:]
        return [p[permL[g]] for g in range(degree)] + [q[permL[g]] for g in range(degree)]

    Up_pivots = {}
    for v in ker_basis_p:
        img = gfp_vec_sub(apply_phi_p(v), v)
        gfp_add_row(img, [0]*(2*degree), Up_pivots)
    rank_Up = len(Up_pivots)
    dim_Vp = dim_ker_Dp - rank_Up + 1
    return dict(order=info2['order'], kappa=kappa, rank_Dp=rank_Dp, dim_ker_Dp=dim_ker_Dp,
                rank_Up=rank_Up, dim_Vp=dim_Vp)


if __name__ == '__main__':
    for id2 in (154161, 154163):
        r = build_window_p(id2)
        print(id2, 'P=5', r)
