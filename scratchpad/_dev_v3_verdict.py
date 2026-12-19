import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from _dev_v3_matrices import build_basis_and_S, mat_mul, mat_add, mat_identity, mat_eq, Phi_vec, load_cert
from _dev_v3_core import invert_word


def bits_to_int(bits):
    v = 0
    for i, b in enumerate(bits):
        if b:
            v |= (1 << i)
    return v


def int_to_bits(v, d):
    return [(v >> i) & 1 for i in range(d)]


def solve_system(A1, A2, r1, r2, d):
    """Stack rows of A1 and A2 (each d x d, as columns-bitmask) into a 2d x d system
    and check consistency Ax=r. Represent as row-major: build rows as bit ints over d
    columns from the column-major A (cols are ints with bit k set if row k has a 1
    in that column) -- need actual ROWS. A is stored as list of columns (col_i = d-bit
    int, bit k = A[k][i]). Row j (bit i set if A[k=j... ] -- build rows explicitly."""
    def cols_to_rows(A, d):
        rows = [0] * d
        for i in range(d):  # column i
            col = A[i]
            for k in range(d):
                if (col >> k) & 1:
                    rows[k] |= (1 << i)
        return rows
    rows1 = cols_to_rows(A1, d)
    rows2 = cols_to_rows(A2, d)
    all_rows = list(zip(rows1, [((r1 >> k) & 1) for k in range(d)])) + \
               list(zip(rows2, [((r2 >> k) & 1) for k in range(d)]))
    # Gaussian elimination on augmented rows (coef:int over d bits, rhs:0/1), track
    # combination of ORIGINAL rows (for a Fredholm certificate lambda) via coeff bitmask
    n_rows = len(all_rows)
    pivots = {}  # pivot_col -> (coef, rhs, lambda_coeff)
    lam = None
    consistent = True
    for idx, (coef, rhs) in enumerate(all_rows):
        c = coef
        r = rhs
        lc = 1 << idx
        while c:
            low = (c & -c).bit_length() - 1
            if low in pivots:
                pc, pr, plc = pivots[low]
                c ^= pc
                r ^= pr
                lc ^= plc
            else:
                break
        if c == 0:
            if r == 1:
                consistent = False
                lam = lc  # certificate: this combination of original rows gives 0=1
                break
        else:
            low = (c & -c).bit_length() - 1
            pivots[low] = (c, r, lc)
    return consistent, lam, n_rows


def process_representative(bs, rep_cert):
    d = bs['d']
    m0 = bs['m0']
    X, Xinv, Y, Yinv, degree = bs['X'], bs['Xinv'], bs['Y'], bs['Yinv'], bs['degree']
    S1, S2, S1inv, S2inv = bs['S1'], bs['S2'], bs['S1inv'], bs['S2inv']
    S_of_word = bs['S_of_word']
    red_coords = bs['red_coords']
    I = mat_identity(d)

    F = rep_cert['f_sigma_word']
    invF = invert_word(F)
    Sf = S_of_word(F)
    Sf_inv = S_of_word(invF)  # independent construction via inverted word, not matrix-inverse

    check_Sf_inv = mat_eq(mat_mul(Sf, Sf_inv, d), I)

    # A1 = S1 + Sf^-1 * S1 * S2 + I
    term = mat_mul(mat_mul(Sf_inv, S1, d), S2, d)
    A1 = mat_add(mat_add(S1, term, d), I, d)
    # A2 = I + S2*S1*Sf*S1^-1 + S2*S1*Sf
    term1 = mat_mul(mat_mul(mat_mul(S2, S1, d), Sf, d), S1inv, d)
    term2 = mat_mul(mat_mul(S2, S1, d), Sf, d)
    A2 = mat_add(mat_add(I, term1, d), term2, d)

    R1 = [1] + invF + [2] + F + [-2, -1] + F
    R2 = invF + [2] + F + [1] + invF + [-1, -2]
    r1_vec = Phi_vec(R1, m0, X, Xinv, Y, Yinv, degree)
    r2_vec = Phi_vec(R2, m0, X, Xinv, Y, Yinv, degree)
    r1 = red_coords(r1_vec)
    r2 = red_coords(r2_vec)

    consistent, lam, n_rows = solve_system(A1, A2, r1, r2, d)

    return dict(A1=A1, A2=A2, r1=r1, r2=r2, d=d, check_Sf_inv=check_Sf_inv,
                consistent=consistent, lam=lam, n_rows=n_rows)


def bits_list_to_int(bits_list):
    v = 0
    for i, b in enumerate(bits_list):
        if b:
            v |= (1 << i)
    return v


def cols_to_int_matrix(cols):
    return cols  # already list of column ints, d bits each


def compare_matrix_to_cert(mycols, cert_bits, d):
    # cert_bits: list of d rows, each a list of d 0/1 (row-major, as read from JSON)
    # convert cert rows -> columns representation for comparison
    cert_cols = [0] * d
    for row_idx, row in enumerate(cert_bits):
        for col_idx, b in enumerate(row):
            if b:
                cert_cols[col_idx] |= (1 << row_idx)
    return mycols == cert_cols, cert_cols


def main():
    cert = load_cert()
    for id2 in (154161, 154163):
        bs = build_basis_and_S(id2, verbose=False)
        d = bs['d']
        key = '1152_%d' % id2
        w = cert['windows'][key]
        print("=== window", id2, "d=", d, "===")
        for rep_cert in w['representatives']:
            res = process_representative(bs, rep_cert)
            rep_name = rep_cert['representative']
            expect_verdict = rep_cert['verdict']
            my_verdict = 'SURVIVES-K' if res['consistent'] else 'DIES-AT-K'
            match_A1, certA1cols = compare_matrix_to_cert(res['A1'], rep_cert['A1_matrix_bits'], d)
            match_A2, certA2cols = compare_matrix_to_cert(res['A2'], rep_cert['A2_matrix_bits'], d)
            cert_r1 = bits_list_to_int(rep_cert['r1_constant_vector_bits'])
            cert_r2 = bits_list_to_int(rep_cert['r2_constant_vector_bits'])
            match_r1 = (res['r1'] == cert_r1)
            match_r2 = (res['r2'] == cert_r2)
            print(' ', rep_name, 'my_verdict=', my_verdict, 'expect=', expect_verdict,
                  'verdict_match=', my_verdict == expect_verdict,
                  'A1_match=', match_A1, 'A2_match=', match_A2, 'r1_match=', match_r1, 'r2_match=', match_r2,
                  'check_Sf_inv=', res['check_Sf_inv'])

            if 'fredholm_lambda_bits' in rep_cert:
                lam_bits = rep_cert['fredholm_lambda_bits']
                assert len(lam_bits) == 2 * d
                lam1 = bits_list_to_int(lam_bits[:d])
                lam2 = bits_list_to_int(lam_bits[d:])
                # verify lam1^T A1 + lam2^T A2 == 0 (as a d-vector) and lam1.r1+lam2.r2==1, using MY A1,A2,r1,r2
                def rowdot(lam, A, d):
                    # lam: d-bit int (row selection), A: columns list -> compute lam^T A as d-bit result vector
                    out = 0
                    for col_idx in range(d):
                        col = A[col_idx]
                        # parity of AND(lam, col)
                        x = lam & col
                        p = bin(x).count('1') & 1
                        if p:
                            out |= (1 << col_idx)
                    return out
                lhs = rowdot(lam1, res['A1'], d) ^ rowdot(lam2, res['A2'], d)
                def dotparity(a, b):
                    return bin(a & b).count('1') & 1
                rhs = dotparity(lam1, res['r1']) ^ dotparity(lam2, res['r2'])
                print('    fredholm independent check: lambda^T[A1|A2]=0 ->', lhs == 0,
                      'lambda.[r1|r2]=1 ->', rhs == 1, '(cert claims both True)')

            if 'witness_support_size' in rep_cert:
                print('    witness support_size(cert)=', rep_cert['witness_support_size'],
                      '-> independent check r1==0:', res['r1'] == 0, 'r2==0:', res['r2'] == 0)


if __name__ == '__main__':
    main()
