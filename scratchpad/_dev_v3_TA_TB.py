import sys, os, json
sys.path.insert(0, r"C:\Users\81905\Desktop\shadow-atelier\crosscheck")
import check_koubou83_survival_v3 as C


def matvec(A, x, d):
    out = 0
    xx = x
    while xx:
        k = (xx & -xx).bit_length() - 1
        out ^= A[k]
        xx &= xx - 1
    return out


def T_A(id2, rep_name):
    cert = C.load_cert()
    bs = C.build_basis_and_S(id2)
    d = bs['d']
    key = "1152_%d" % id2
    rep_cert = next(r for r in cert["windows"][key]["representatives"] if r["representative"] == rep_name)
    res = C.process_representative(bs, rep_cert)
    A1, A2, r1, r2 = res["A1"], res["A2"], res["r1"], res["r2"]

    F = rep_cert["f_sigma_word"]
    m0 = bs["m0"]
    X, Xinv, Y, Yinv, degree = bs["X"], bs["Xinv"], bs["Y"], bs["Yinv"], bs["degree"]
    red_coords = bs["red_coords"]
    accepted_words = bs["accepted_words"]

    n_pass = 0
    n_fail = 0
    fail_examples = []
    for j, wj in enumerate(accepted_words):
        wcoord = red_coords(C.Phi_vec(wj, m0, X, Xinv, Y, Yinv, degree))
        fw = C.concat_reduced(F, wj)
        invfw = C.invert_word(fw)
        R1p = [1] + invfw + [2] + fw + [-2, -1] + fw
        R2p = invfw + [2] + fw + [1] + invfw + [-1, -2]
        lhs1 = red_coords(C.Phi_vec(R1p, m0, X, Xinv, Y, Yinv, degree))
        lhs2 = red_coords(C.Phi_vec(R2p, m0, X, Xinv, Y, Yinv, degree))
        rhs1 = r1 ^ matvec(A1, wcoord, d)
        rhs2 = r2 ^ matvec(A2, wcoord, d)
        ok = (lhs1 == rhs1) and (lhs2 == rhs2)
        if ok:
            n_pass += 1
        else:
            n_fail += 1
            if len(fail_examples) < 3:
                fail_examples.append({
                    "j": j, "wcoord_is_unit_e_j": (wcoord == (1 << j)),
                    "lhs1": lhs1, "rhs1": rhs1, "lhs1_eq_rhs1": lhs1 == rhs1,
                    "lhs2": lhs2, "rhs2": rhs2, "lhs2_eq_rhs2": lhs2 == rhs2,
                })
    return dict(id2=id2, rep=rep_name, d=d, n_tested=len(accepted_words),
                n_pass=n_pass, n_fail=n_fail, fail_examples=fail_examples)


def T_B(id2):
    cert = C.load_cert()
    bs = C.build_basis_and_S(id2)
    d = bs['d']
    key = "1152_%d" % id2
    rep_cert = next(r for r in cert["windows"][key]["representatives"] if r["representative"] == "order3")
    res = C.process_representative(bs, rep_cert)
    A1, A2 = res["A1"], res["A2"]

    m0 = bs["m0"]
    X, Xinv, Y, Yinv, degree = bs["X"], bs["Xinv"], bs["Y"], bs["Yinv"], bs["degree"]
    red_coords = bs["red_coords"]

    F = rep_cert["f_sigma_word"]
    Fw, Fk = C.pbcoords(F)
    print(id2, "F=", F, "PBcoords(F)=", Fw, Fk, "(paper says f=y*x^-1)")

    w4_sigma = [1, 1, 2, 2, 2, 2, 2, 2, -1, -1, -1, -1, -1, -1, -1, -1]
    w4_w, w4_k = C.pbcoords(w4_sigma)
    print(id2, "PBcoords(w4_sigma)=", w4_w, w4_k, "(paper says w4 = x*y^3*x^-4)")

    w4_coord = red_coords(C.Phi_vec(w4_sigma, m0, X, Xinv, Y, Yinv, degree))
    a1w4 = matvec(A1, w4_coord, d)
    a2w4 = matvec(A2, w4_coord, d)

    return dict(id2=id2, F=F, PBcoords_F=[Fw, Fk], w4_sigma=w4_sigma,
                PBcoords_w4=[w4_w, w4_k], w4_coord_popcount=bin(w4_coord).count("1"),
                A1_w4=a1w4, A2_w4=a2w4, A1_w4_is_zero=(a1w4 == 0), A2_w4_is_zero=(a2w4 == 0))


if __name__ == "__main__":
    print("=== T-A ===")
    for id2 in (154161, 154163):
        for rep in ("order2", "order3"):
            r = T_A(id2, rep)
            print(id2, rep, "d=", r["d"], "n_tested=", r["n_tested"], "n_pass=", r["n_pass"], "n_fail=", r["n_fail"])
            if r["fail_examples"]:
                print("  fail examples:", r["fail_examples"])

    print("=== T-B ===")
    for id2 in (154161, 154163):
        r = T_B(id2)
        print(id2, "A1_w4_is_zero=", r["A1_w4_is_zero"], "A2_w4_is_zero=", r["A2_w4_is_zero"],
              "PBcoords_F=", r["PBcoords_F"], "PBcoords_w4=", r["PBcoords_w4"])
