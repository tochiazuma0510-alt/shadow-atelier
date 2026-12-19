import json, os
from datetime import datetime, timezone

REPO_ROOT = r"C:\Users\81905\Desktop\shadow-atelier"

A_CONSTRUCTION_METHOD = (
    "(a) boxed formula (S-matrix composition): A1 = S1 + S(f)^-1.S1.S2 + I, "
    "A2 = I + S2.S1.S(f).S1^-1 + S2.S1.S(f), built by composing the conjugation-action "
    "matrices S1, S2 (and S(f):=S_of_word(F), S(f)^-1:=S_of_word(inv(F)), each itself a "
    "product of S1/S2/S1inv/S2inv per the word's own letters) -- NOT via the finite-"
    "difference definition (b) (column j = Phi(R_i(f.n_j)) + Phi(R_i(f))), which was never "
    "used anywhere in this crosscheck's implementation."
)

MAT_1 = {
    "matrix_action_direction": (
        "S1 := rho(sigma1), S2 := rho(sigma2), where rho(g) is the linear action on V induced "
        "by conjugation n |-> g.n.g^-1 (S_of_letter(g) conjugates each basis word n_i by "
        "[g]++n_i++[-g], i.e. literally g n_i g^-1, NOT g^-1 n_i g). So this crosscheck uses "
        "rho(gamma), not rho(gamma^-1)."
    ),
    "vector_convention": (
        "Column vectors: a matrix M acts on a vector v (a column vector, GF(2)^d) via v -> M.v. "
        "In this crosscheck's own storage, S1/S2/A1/A2 are represented as lists of d column-"
        "bitmask ints (M[i] = column i = M's action on basis vector e_i). This is confirmed to "
        "be the mathematically correct convention: S1/S2 matched the producer cert's "
        "S1_matrix_bits/S2_matrix_bits bit-for-bit up to a TRANSPOSE (row-vs-column storage "
        "difference only), per check_koubou83_survival_v3.py's S1_match_transpose/S2_match_"
        "transpose fields -- confirmed root cause per this ruling: producer's stored-S "
        "coordinate convention, not this crosscheck's formula."
    ),
    "word_product_order_convention": (
        "Paper convention: for a sigma-word g = l1 l2 ... ln (letters read left to right as "
        "the group product g = l1*l2*...*ln), this crosscheck computes S(g) := S(l1).S(l2)...."
        "S(ln) (ordinary matrix product, leftmost letter leftmost factor), matching the standard "
        "homomorphism property rho(gh) = rho(g).rho(h) under paper/left-action word semantics "
        "(same 'paper' convention documented in crosscheck/check_koubou83_tref_v1.py's module "
        "docstring for this campaign; NOT GAP's own internal permutation-multiplication "
        "convention, which this crosscheck's PBcoords/Fox2/Todd-Coxeter engine does not use at "
        "all -- it is pure-Python throughout, built directly from the paper-convention math spec)."
    ),
}


def append(path, extra_top_level_keys):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for k in extra_top_level_keys:
        assert k not in data, "%s: field %r already present -- refusing to overwrite" % (path, k)
    data.update(extra_top_level_keys)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("updated", path, "-> added keys:", list(extra_top_level_keys.keys()))


extra = {
    "A_construction_method": A_CONSTRUCTION_METHOD,
    "MAT_1_convention_declaration": MAT_1,
    "OP_GAP_2_disclosure_appended_at_utc": datetime.now(timezone.utc).isoformat(),
}

TA_TB_PATH = os.path.join(REPO_ROOT, "crosscheck", "koubou83_survival_v3_TA_TB_v1_20260822.json")
VERDICT_PATH = os.path.join(REPO_ROOT, "crosscheck", "verdicts",
                             "koubou83_survival_v3_crosscheck_v1_20260822.json")

append(TA_TB_PATH, extra)
append(VERDICT_PATH, extra)
