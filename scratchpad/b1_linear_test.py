import json

P = 691
P2 = P * P


def mat_mul(A, B, mod):
    return [[(A[0][0]*B[0][0]+A[0][1]*B[1][0]) % mod, (A[0][0]*B[0][1]+A[0][1]*B[1][1]) % mod],
            [(A[1][0]*B[0][0]+A[1][1]*B[1][0]) % mod, (A[1][0]*B[0][1]+A[1][1]*B[1][1]) % mod]]


def mat_inv_mod(A, mod):
    # mod = P2 (p^2). Lift inverse mod p to mod p^2 via Newton iteration:
    # X_{k+1} = X_k (2I - A X_k) mod p^2, starting from X_0 = inverse mod p.
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    det_p = (a*d - b*c) % P
    det_p_inv = pow(det_p, -1, P)
    inv_p = [[(d*det_p_inv) % P, (-b*det_p_inv) % P], [(-c*det_p_inv) % P, (a*det_p_inv) % P]]
    I = [[1, 0], [0, 1]]
    X = inv_p
    AX = mat_mul(A, X, P2)
    twoI_minus_AX = [[(2*I[i][j] - AX[i][j]) % P2 for j in range(2)] for i in range(2)]
    X2 = mat_mul(X, twoI_minus_AX, P2)
    # verify
    chk = mat_mul(A, X2, P2)
    assert chk == [[1, 0], [0, 1]], f"inverse lift failed: A*Ainv={chk}"
    return X2


def solve_local_ring_nullspace(rows, ncols, mod, p):
    """Gaussian elimination over Z/mod (mod=p^2, local ring with maximal
    ideal (p)). rows: list of length-ncols lists (the coefficient matrix,
    each row = one linear equation = 0). Returns a basis (list of
    length-ncols vectors) spanning (a superset description sufficient for
    our purposes of) the solution space of M*v=0, found via a pivot
    strategy that prefers UNIT entries first, then handles the p-divisible
    residual by working in the associated graded (mod p) ring for the
    remaining "p-scaled" degrees of freedom.
    This is a pragmatic implementation for the SPECIFIC use case here
    (existence check for an invertible solution), not a fully general
    Z/p^2-module algorithm."""
    M = [row[:] for row in rows]
    nrows = len(M)

    def is_unit(x):
        return x % p != 0

    pivot_cols = []
    row_ptr = 0
    for col in range(ncols):
        # find a row >= row_ptr with a UNIT entry in this column
        piv = None
        for r in range(row_ptr, nrows):
            if is_unit(M[r][col] % mod):
                piv = r
                break
        if piv is None:
            continue
        M[row_ptr], M[piv] = M[piv], M[row_ptr]
        inv = pow(M[row_ptr][col] % mod, -1, mod)
        M[row_ptr] = [(x * inv) % mod for x in M[row_ptr]]
        for r in range(nrows):
            if r != row_ptr and M[r][col] % mod != 0:
                factor = M[r][col]
                M[r] = [(M[r][j] - factor * M[row_ptr][j]) % mod for j in range(ncols)]
        pivot_cols.append(col)
        row_ptr += 1
        if row_ptr == nrows:
            break

    free_cols = [c for c in range(ncols) if c not in pivot_cols]
    basis = []
    for fc in free_cols:
        v = [0] * ncols
        v[fc] = 1
        for i, pc in enumerate(pivot_cols):
            v[pc] = (-M[i][fc]) % mod
        basis.append(v)
    return basis, pivot_cols, free_cols, M


def det2(g, mod):
    return (g[0][0]*g[1][1] - g[0][1]*g[1][0]) % mod


def is_unit_mod_p2(x, p):
    return x % p != 0


def build_and_test(label, X, Y):
    Xinv = mat_inv_mod(X, P2)
    Yinv = mat_inv_mod(Y, P2)

    # unknowns v = (a,b,c,d) for g=[[a,b],[c,d]]
    # equation: g*X - Xinv*g = 0  (2x2 = 4 scalar eqns)
    # (g*X)[i][j] = sum_k g[i][k]*X[k][j]
    # (Xinv*g)[i][j] = sum_k Xinv[i][k]*g[k][j]
    def coeff_rows_for(M):
        rows = []
        # index mapping: a=g00 (idx0), b=g01(idx1), c=g10(idx2), d=g11(idx3)
        for i in range(2):
            for j in range(2):
                row = [0, 0, 0, 0]
                # + (g*M)[i][j] contributions: g[i][k]*M[k][j] for k=0,1
                for k in range(2):
                    gidx = i * 2 + k
                    row[gidx] = (row[gidx] + M[k][j]) % P2
                # - (Minv*g)[i][j] contributions handled by caller (pass Minv separately)
                rows.append(row)
        return rows

    def coeff_rows_full(M, Minv):
        rows = []
        for i in range(2):
            for j in range(2):
                row = [0, 0, 0, 0]
                for k in range(2):
                    gidx_right = i * 2 + k  # g[i][k] multiplies M[k][j]
                    row[gidx_right] = (row[gidx_right] + M[k][j]) % P2
                for k in range(2):
                    gidx_left = k * 2 + j  # g[k][j] multiplies Minv[i][k]
                    row[gidx_left] = (row[gidx_left] - Minv[i][k]) % P2
                rows.append(row)
        return rows

    rows = coeff_rows_full(X, Xinv) + coeff_rows_full(Y, Yinv)
    basis, pivots, free, M_reduced = solve_local_ring_nullspace(rows, 4, P2, P)

    # search for an invertible g among small combinations of the basis
    found_g = None
    if basis:
        import itertools
        coeffs_range = list(range(0, 5)) + [P2 - 1]
        for combo in itertools.product(coeffs_range, repeat=len(basis)):
            if all(c == 0 for c in combo):
                continue
            v = [0, 0, 0, 0]
            for c, b in zip(combo, basis):
                v = [(v[k] + c * b[k]) % P2 for k in range(4)]
            g = [[v[0], v[1]], [v[2], v[3]]]
            d = det2(g, P2)
            if is_unit_mod_p2(d, P):
                found_g = g
                break
            # also require d to be a unit mod P2 exactly (not just mod P) for true invertibility mod P2:
            # note is_unit_mod_p2 checks mod p which suffices for invertibility in Z/p^2 too
            # (units of Z/p^2 are exactly elements not divisible by p).
        if found_g is None:
            # try random-ish larger combos too (cheap, small search)
            import random
            random.seed(1234)
            for _ in range(2000):
                combo = [random.randrange(0, P2) for _ in basis]
                v = [0, 0, 0, 0]
                for c, b in zip(combo, basis):
                    v = [(v[k] + c * b[k]) % P2 for k in range(4)]
                g = [[v[0], v[1]], [v[2], v[3]]]
                d = det2(g, P2)
                if is_unit_mod_p2(d, P):
                    found_g = g
                    break

    result = {
        "label": label,
        "nullspace_dimension_over_free_params": len(basis),
        "pivot_cols": pivots,
        "free_cols": free,
        "g_exists_invertible": found_g is not None,
        "g": found_g,
        "det_g": det2(found_g, P2) if found_g else None,
    }
    if found_g:
        # verify directly
        gX = mat_mul(found_g, X, P2)
        Xinv_g = mat_mul(Xinv, found_g, P2)
        gY = mat_mul(found_g, Y, P2)
        Yinv_g = mat_mul(Yinv, found_g, P2)
        result["verify_gX_eq_Xinv_g"] = (gX == Xinv_g)
        result["verify_gY_eq_Yinv_g"] = (gY == Yinv_g)
    return result


# witness A (trace 353) -- pinned per coordinator instruction as mod 691^2 matrices
XA = [[386, 326], [476, 658]]
YA = [[175, 337], [156, 178]]

# witness B (trace 283) -- same convention
XB = [[658, 159], [595, 316]]
YB = [[399, 232], [423, 575]]

resA = build_and_test("witness_A_trace353", XA, YA)
resB = build_and_test("witness_B_trace283", XB, YB)

print(json.dumps({"witness_A": resA, "witness_B": resB}, indent=2))
