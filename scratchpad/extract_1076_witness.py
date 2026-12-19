P = 691
P2 = P * P


def mat_mul(A, B, mod):
    return [[(A[0][0]*B[0][0]+A[0][1]*B[1][0]) % mod, (A[0][0]*B[0][1]+A[0][1]*B[1][1]) % mod],
            [(A[1][0]*B[0][0]+A[1][1]*B[1][0]) % mod, (A[1][0]*B[0][1]+A[1][1]*B[1][1]) % mod]]


def mat_pow(A, n, mod):
    result = [[1, 0], [0, 1]]
    base = A
    while n > 0:
        if n & 1:
            result = mat_mul(result, base, mod)
        base = mat_mul(base, base, mod)
        n >>= 1
    return result


def mat_inv_mod_p2(A):
    a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
    det_p = (a*d - b*c) % P
    det_p_inv = pow(det_p, -1, P)
    inv_p = [[(d*det_p_inv) % P, (-b*det_p_inv) % P], [(-c*det_p_inv) % P, (a*det_p_inv) % P]]
    I = [[1, 0], [0, 1]]
    X0 = inv_p
    AX0 = mat_mul(A, X0, P2)
    two_minus = [[(2*I[i][j] - AX0[i][j]) % P2 for j in range(2)] for i in range(2)]
    X1 = mat_mul(X0, two_minus, P2)
    chk = mat_mul(A, X1, P2)
    assert chk == [[1, 0], [0, 1]], f"inverse lift failed: {chk}"
    return X1


def det2(M, mod):
    return (M[0][0]*M[1][1] - M[0][1]*M[1][0]) % mod


def reconstruct(ahat, bhat, label):
    detA = det2(ahat, P2)
    detB = det2(bhat, P2)
    lamA = (-pow(detA, -1, P2)) % P2
    lamB = pow(detB, -1, P2)

    def diag(d1, d2):
        return [[d1, 0], [0, d2]]

    a0 = mat_mul(diag(lamA, 1), ahat, P2)
    b0 = mat_mul(diag(lamB, 1), bhat, P2)
    atilde = mat_pow(a0, P, P2)
    btilde = mat_pow(b0, P, P2)
    btilde_inv = mat_inv_mod_p2(btilde)
    sigma1 = mat_mul(btilde_inv, atilde, P2)
    btilde2 = mat_mul(btilde, btilde, P2)
    sigma2 = mat_mul(atilde, btilde2, P2)
    xbar = mat_mul(sigma1, sigma1, P2)
    ybar = mat_mul(sigma2, sigma2, P2)
    trace_xbar_p2 = (xbar[0][0] + xbar[1][1]) % P2
    trace_xbar_p = trace_xbar_p2 % P
    trace_ybar_p2 = (ybar[0][0] + ybar[1][1]) % P2
    trace_ybar_p = trace_ybar_p2 % P
    print(f"=== {label} ===")
    print("xbar =", xbar)
    print("ybar =", ybar)
    print("trace(xbar) mod p^2 =", trace_xbar_p2, " mod p =", trace_xbar_p)
    print("trace(ybar) mod p^2 =", trace_ybar_p2, " mod p =", trace_ybar_p)
    print("det(xbar) mod p^2 =", det2(xbar, P2))
    return xbar, ybar


# witness A seed (F_stage2_completion_v1.md / 裁定1058, used in q4_denom_v1.g)
ahat_A = [[483, 28], [59, 208]]
bhat_A = [[245, 158], [69, 445]]
xbar_A, ybar_A = reconstruct(ahat_A, bhat_A, "1076-witness (from q4_denom_v1.g seed)")

expected_xbar = [[9115, 57725], [391912, 442339]]
print("matches asserted xbarOk value:", xbar_A == expected_xbar)
