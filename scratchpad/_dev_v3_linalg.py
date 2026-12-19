import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from _dev_v3_full import (load_deep15_records, get_window_words, M0_SPEC,
                           build_relators, build_group, ev_word)
from _dev_v3_pbcoords import pbcoords
from _dev_v3_core import parse_word, invert_word


def lowbit_index(v):
    return (v & -v).bit_length() - 1


def reduce_track(v, coeff, pivots):
    while v:
        low = lowbit_index(v)
        pv = pivots.get(low)
        if pv is None:
            break
        pvv, pvc = pv
        v ^= pvv
        coeff ^= pvc
    return v, coeff


def add_row(v, coeff, pivots):
    v2, c2 = reduce_track(v, coeff, pivots)
    if v2 != 0:
        low = lowbit_index(v2)
        pivots[low] = (v2, c2)
        return True
    return False


def fox2(word, X, Xinv, Y, Yinv, degree):
    """word: list of signed 1/2 (x,y tokens). Returns 2*degree-bit int:
    low 'degree' bits = x-derivative coefficient vector, next 'degree' bits = y-derivative."""
    p = 0
    q = 0
    prefix = 0
    for t in word:
        if t == 1:
            p ^= (1 << prefix)
            prefix = X[prefix]
        elif t == -1:
            prefix = Xinv[prefix]
            p ^= (1 << prefix)
        elif t == 2:
            q ^= (1 << prefix)
            prefix = Y[prefix]
        elif t == -2:
            prefix = Yinv[prefix]
            q ^= (1 << prefix)
        else:
            raise ValueError(t)
    return p | (q << degree), prefix  # also return final prefix = ev(word) from coset 0


def build_D_rows(X, Xinv, Y, Yinv, degree):
    """rows[i] for i in 0..degree-1: e_{X[i]} + e_i (x-sector); rows[degree+i]: e_{Y[i]}+e_i."""
    rows = [0] * (2 * degree)
    for i in range(degree):
        rows[i] = (1 << X[i]) ^ (1 << i)
        rows[degree + i] = (1 << Y[i]) ^ (1 << i)
    return rows


def apply_D(vec384, rows, dim384):
    out = 0
    v = vec384
    while v:
        low = lowbit_index(v)
        out ^= rows[low]
        v &= v - 1
    return out


def kernel_of_rows(rows, domain_dim, codomain_bits):
    """rows: list of domain_dim vectors (each an int with codomain_bits bits),
    representing the images of the domain standard basis e_0..e_{domain_dim-1}.
    Returns (rank, kernel_basis) where kernel_basis is a list of domain_dim-bit ints,
    each a genuine kernel vector (independent, in row-echelon form on the pivot side)."""
    pivots = {}
    kernel_basis = []
    for i in range(domain_dim):
        v = rows[i]
        coeff = 1 << i
        added = add_row(v, coeff, pivots)
        if not added:
            v2, c2 = reduce_track(v, coeff, pivots)
            assert v2 == 0
            kernel_basis.append(c2)
    return len(pivots), kernel_basis


class RREFTracker:
    """Row-echelon tracker over F2^(384+1) domain (bit 384 = the 't' parity coordinate),
    with coefficient tracked over an accepted-basis-word index space (arbitrary width)."""

    def __init__(self):
        self.pivots = {}  # pivot_col -> (value_int, coeff_int)

    def add_seed(self, v):
        # seed rows (e.g. U's basis), coeff irrelevant -> coeff=0
        return add_row(v, 0, self.pivots)

    def try_add_basis(self, v, coeff_bit):
        return add_row(v, coeff_bit, self.pivots)

    def reduce_get_coords(self, v):
        v2, c2 = reduce_track(v, 0, self.pivots)
        return v2, c2  # v2 should be 0 if v lies in the spanned space; c2 = coords (bitmask over basis indices)


def build_window(id2, verbose=False):
    words = get_window_words(id2)
    m0 = M0_SPEC[id2]
    relators = build_relators(words, m0)
    order, X, Xinv, Y, Yinv = build_group(relators)
    degree = order
    cbar_inv = ev_word(m0, X, Xinv, Y, Yinv)  # = c-bar^{-1} per spec pin (== ev(m0))
    # kappa
    cur = ev_word(m0, X, Xinv, Y, Yinv)
    kappa = 1
    while cur != 0:
        cur = ev_word(m0, X, Xinv, Y, Yinv, start=cur)
        kappa += 1

    D_rows = build_D_rows(X, Xinv, Y, Yinv, degree)
    rank_D, ker_basis = kernel_of_rows(D_rows, 2 * degree, degree)
    dim_ker_D = len(ker_basis)

    # spanning tree word-per-coset for Left-mult (Cayley) construction
    word_of = [None] * degree
    word_of[0] = []
    from collections import deque
    dq = deque([0])
    while dq:
        c = dq.popleft()
        for gi, (arr, tok) in ((0, (X, 1)), (1, (Xinv, -1)), (2, (Y, 2)), (3, (Yinv, -2))):
            nxt = arr[c]
            if word_of[nxt] is None:
                word_of[nxt] = word_of[c] + [tok]
                dq.append(nxt)
    assert all(w is not None for w in word_of)

    def rightmul_from(start, word):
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
        return cur

    g0 = cbar_inv  # phi = left-mult by c-bar^{-1} = left-mult by ev(m0)
    permL = [rightmul_from(g0, word_of[h]) for h in range(degree)]  # permL[h] = g0*h

    def apply_phi(vec2d):
        p = vec2d & ((1 << degree) - 1)
        q = vec2d >> degree
        newp = 0
        newq = 0
        for g in range(degree):
            src = permL[g]
            if (p >> src) & 1:
                newp |= (1 << g)
            if (q >> src) & 1:
                newq |= (1 << g)
        return newp | (newq << degree)

    # U = (phi - I)(Ker D) = span of (phi(v) xor v) for v in ker_basis
    U_pivots = {}
    for v in ker_basis:
        img = apply_phi(v) ^ v
        add_row(img, 0, U_pivots)
    rank_U = len(U_pivots)
    dim_V = dim_ker_D - rank_U + 1

    if verbose:
        print(id2, 'order=', order, 'kappa=', kappa, 'rank_D=', rank_D,
              'dim_Ker_D=', dim_ker_D, 'rank_U=', rank_U, 'dim_V=', dim_V)

    return dict(id2=id2, words=words, m0=m0, order=order, X=X, Xinv=Xinv, Y=Y, Yinv=Yinv,
                degree=degree, kappa=kappa, cbar_inv=cbar_inv, D_rows=D_rows,
                rank_D=rank_D, ker_basis=ker_basis, dim_ker_D=dim_ker_D,
                U_pivots=U_pivots, rank_U=rank_U, dim_V=dim_V, word_of=word_of,
                permL=permL, apply_phi=apply_phi)


if __name__ == '__main__':
    for id2 in (154161, 154163):
        build_window(id2, verbose=True)
