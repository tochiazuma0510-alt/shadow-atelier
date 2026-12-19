import sys, os
sys.path.insert(0, r"C:\Users\81905\Desktop\shadow-atelier\crosscheck")
import check_koubou83_survival_v3 as C2  # the F2 engine (Todd-Coxeter/PBcoords reused as-is)


# ---------------------------------------------------------------------------
# GF(3) linear algebra: vectors as tuples/lists of trits (0,1,2), matrices as
# lists of column-vectors (each a list of trits).
# ---------------------------------------------------------------------------

def gf3_vec_add(a, b):
    return [(x + y) % 3 for x, y in zip(a, b)]


def gf3_vec_sub(a, b):
    return [(x - y) % 3 for x, y in zip(a, b)]


def gf3_vec_scale(a, s):
    return [(x * s) % 3 for x in a]


INV3 = {1: 1, 2: 2}  # 1^-1=1, 2^-1=2 mod 3


def gf3_is_zero(v):
    return all(x == 0 for x in v)


def gf3_low_nonzero(v):
    for i, x in enumerate(v):
        if x != 0:
            return i
    return None


def gf3_reduce_track(v, coeff, pivots):
    """pivots: dict pivot_col -> (row (normalized, leading coeff=1), coeff_row).
    Reduces v (list) using pivots; returns (remainder, coeff)."""
    v = list(v)
    coeff = list(coeff)
    while True:
        low = gf3_low_nonzero(v)
        if low is None:
            break
        pv = pivots.get(low)
        if pv is None:
            break
        prow, pcoeff = pv
        factor = v[low]  # prow[low] == 1, so subtract factor*prow
        v = gf3_vec_sub(v, gf3_vec_scale(prow, factor))
        coeff = gf3_vec_sub(coeff, gf3_vec_scale(pcoeff, factor))
    return v, coeff


def gf3_add_row(v, coeff, pivots):
    v2, c2 = gf3_reduce_track(v, coeff, pivots)
    if not gf3_is_zero(v2):
        low = gf3_low_nonzero(v2)
        lead = v2[low]
        inv = INV3[lead]
        v2n = gf3_vec_scale(v2, inv)
        c2n = gf3_vec_scale(c2, inv)
        pivots[low] = (v2n, c2n)
        return True
    return False


def fox3(word, X, Xinv, Y, Yinv, degree):
    """Signed Fox derivative mod 3. word: tokens 1=x,-1=x^-1,2=y,-2=y^-1.
    Returns (p, q) each a length-degree list of trits, plus final ev (prefix)."""
    p = [0] * degree
    q = [0] * degree
    prefix = 0
    for t in word:
        if t == 1:
            p[prefix] = (p[prefix] + 1) % 3
            prefix = X[prefix]
        elif t == -1:
            prefix = Xinv[prefix]
            p[prefix] = (p[prefix] - 1) % 3
        elif t == 2:
            q[prefix] = (q[prefix] + 1) % 3
            prefix = Y[prefix]
        elif t == -2:
            prefix = Yinv[prefix]
            q[prefix] = (q[prefix] - 1) % 3
        else:
            raise ValueError(t)
    return p + q, prefix  # length 2*degree list


def build_D3_rows(X, Y, degree):
    """rows[i] (i<degree, x-sector) = e_{X[i]} - e_i ; rows[degree+i] (y-sector) = e_{Y[i]} - e_i."""
    rows = []
    for i in range(degree):
        row = [0] * degree
        row[X[i]] = (row[X[i]] + 1) % 3
        row[i] = (row[i] - 1) % 3
        rows.append(row)
    for i in range(degree):
        row = [0] * degree
        row[Y[i]] = (row[Y[i]] + 1) % 3
        row[i] = (row[i] - 1) % 3
        rows.append(row)
    return rows


def apply_D3(vec2d, rows, degree):
    out = [0] * degree
    for i, coeff in enumerate(vec2d):
        if coeff:
            r = rows[i]
            out = gf3_vec_add(out, gf3_vec_scale(r, coeff))
    return out


def kernel_of_rows3(rows, domain_dim, codomain_dim):
    pivots = {}
    kernel_basis = []
    for i in range(domain_dim):
        v = rows[i]
        coeff = [0] * domain_dim
        coeff[i] = 1
        added = gf3_add_row(v, coeff, pivots)
        if not added:
            v2, c2 = gf3_reduce_track(v, coeff, pivots)
            assert gf3_is_zero(v2)
            kernel_basis.append(c2)
    return len(pivots), kernel_basis


def build_window3(id2):
    """Reuse the F2 engine's group construction (G=PN=192, X,Y,Xinv,Yinv,m0,kappa) --
    this is purely group-theoretic (Bq, N, PN) and does not depend on the F2 vs F3
    coefficient-ring choice for the Fox-calculus homology computation."""
    info2 = C2.build_window(id2)  # reuse: order, X, Xinv, Y, Yinv, kappa, m0 etc (F2 engine)
    X, Xinv, Y, Yinv = info2['X'], info2['Xinv'], info2['Y'], info2['Yinv']
    degree = info2['degree']
    m0 = info2['m0']
    kappa = info2['kappa']

    D3_rows = build_D3_rows(X, Y, degree)
    rank_D3, ker_basis3 = kernel_of_rows3(D3_rows, 2 * degree, degree)
    dim_ker_D3 = len(ker_basis3)

    # phi = left-mult by c-bar^-1 = ev(m0), same construction as F2 (permutation-based)
    cbar_inv = C2.ev_word(m0, X, Xinv, Y, Yinv)
    from collections import deque
    word_of = [None] * degree
    word_of[0] = []
    dq = deque([0])
    while dq:
        c = dq.popleft()
        for arr, tok in ((X, 1), (Xinv, -1), (Y, 2), (Yinv, -2)):
            nxt = arr[c]
            if word_of[nxt] is None:
                word_of[nxt] = word_of[c] + [tok]
                dq.append(nxt)

    def rightmul_from(start, word):
        cur = start
        for t in word:
            if t == 1: cur = X[cur]
            elif t == -1: cur = Xinv[cur]
            elif t == 2: cur = Y[cur]
            elif t == -2: cur = Yinv[cur]
        return cur

    permL = [rightmul_from(cbar_inv, word_of[h]) for h in range(degree)]

    def apply_phi3(vec2d):
        p = vec2d[:degree]
        q = vec2d[degree:]
        newp = [0] * degree
        newq = [0] * degree
        for g in range(degree):
            src = permL[g]
            newp[g] = p[src]
            newq[g] = q[src]
        return newp + newq

    U3_pivots = {}
    for v in ker_basis3:
        img = gf3_vec_sub(apply_phi3(v), v)
        coeff0 = [0] * len(ker_basis3)  # unused (seed rows, coeff irrelevant)
        gf3_add_row(img, [0] * (2 * degree), U3_pivots)
    rank_U3 = len(U3_pivots)
    dim_V3 = dim_ker_D3 - rank_U3 + 1  # +1 for the [t3] summand

    return dict(id2=id2, order=info2['order'], X=X, Xinv=Xinv, Y=Y, Yinv=Yinv, degree=degree,
                kappa=kappa, m0=m0, cbar_inv=cbar_inv, rank_D3=rank_D3,
                dim_ker_D3=dim_ker_D3, U3_pivots=U3_pivots, rank_U3=rank_U3, dim_V3=dim_V3)


def order_of_perm(P, degree):
    cur = list(range(degree))
    n = 0
    while True:
        cur = [P[c] for c in cur]
        n += 1
        if cur == list(range(degree)):
            return n
        if n > 5000:
            raise RuntimeError("order search exceeded bound")


def probe_xn_reduces_to_zero(n, gen, Xinv_or_Yinv, w, U3_pivots, degree, letter):
    """Directly test whether gen^n (pure xy-word, letter=1 for x or 2 for y) reduces
    to zero in Ker D3 / U3 (i.e. [gen^n] == 0), via Fox3 with k=0 (bare xy-word,
    no PBcoords/m0 involved -- gen^n is already an element of <x,y>)."""
    word = [letter] * n
    vec, ev = fox3(word, w['X'], w['Xinv'], w['Y'], w['Yinv'], degree)
    _v2, coeff = gf3_reduce_track(vec, [0] * (2 * degree), U3_pivots)
    return gf3_is_zero(_v2), ev


if __name__ == '__main__':
    for id2 in (154161, 154163):
        w = build_window3(id2)
        degree = w['degree']
        print(id2, 'order=', w['order'], 'kappa=', w['kappa'], 'rank_D3=', w['rank_D3'],
              'dim_Ker_D3=', w['dim_ker_D3'], 'rank_U3=', w['rank_U3'], 'dim_V3=', w['dim_V3'],
              '(coinv=dimV3-1=', w['dim_V3']-1, ')')
        ordX = order_of_perm(w['X'], degree)
        ordY = order_of_perm(w['Y'], degree)
        print('  order(X) in G=', ordX, ' order(Y) in G=', ordY)
        for n in (12, 24, 36):
            zx, evx = probe_xn_reduces_to_zero(n, None, None, w, w['U3_pivots'], degree, 1)
            zy, evy = probe_xn_reduces_to_zero(n, None, None, w, w['U3_pivots'], degree, 2)
            print('  x^%d reduces_to_zero=' % n, zx, ' ev(x^%d)=identity?' % n, evx == 0,
                  '| y^%d reduces_to_zero=' % n, zy, ' ev(y^%d)=identity?' % n, evy == 0)
        # c^kappa probe
        cword = w['m0']  # ev(m0) = c-bar^-1; c-bar = inverse; test c^kappa i.e. (m0^-1)^kappa = m0^-kappa
        from _dev_v3_core import word_power
        c_kappa_word = word_power(w['m0'], -w['kappa'])
        vec, ev = fox3(c_kappa_word, w['X'], w['Xinv'], w['Y'], w['Yinv'], degree)
        v2, coeff = gf3_reduce_track(vec, [0]*(2*degree), w['U3_pivots'])
        print('  c^kappa reduces_to_zero=', gf3_is_zero(v2), ' ev(c^kappa)=identity?', ev==0)
