"""Convention-correct Lochak--Schneps replay for the N_S4 window.

Version 1 deliberately exposed a convention bug: it used native GAP products for
paper equations and also encoded paper tau(y)=y^-1*x^-1 in the wrong native order.
This version keeps the from-scratch GF(8)/marked quotient construction from v1,
adds the explicit paper product paper_mul(a,b)=native_mul(b,a), and reports the
correct paper replay beside two negative controls.  It never imports GAP or a GAP
helper; importing v1 only reuses that file's standalone algebra kernel.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ls_ns4_independent_v1 as alg  # noqa: E402


ROOT = alg.ROOT
CERT = alg.CERT
BASE_CERT = alg.BASE_CERT
PDF = alg.PDF
IDENT = alg.IDENT


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paper_mul(a, b):
    """Paper left product AB, represented in GAP right-action permutations."""
    return alg.pmul(b, a)


def paper_prod(*factors):
    out = IDENT
    for factor in factors:
        out = paper_mul(out, factor)
    return out


def build_marking():
    S = alg.mat_perm(((1, 0), (1, 1)))
    T = alg.mat_perm(((4, 3), (1, 5)))
    w = alg.pmul(S, alg.pinv(T))
    X = alg.ppow(w, 2)
    Y = alg.pmul(alg.pinv(S), alg.pmul(X, S))
    return X, Y


def scan(rows, G, words, X, Y, tau_y, convention):
    # convention = paper (correct), native_correct_tau, or v1_legacy.
    eq1 = eq2 = both = 0
    hist = {}
    pass_indices = []
    fail_indices = []
    for idx, entry in enumerate(rows):
        m = int(entry["m"])
        f_word = [(str(letter), int(exp)) for letter, exp in entry["f_word"]]
        f = alg.eval_word(f_word, X, Y)
        u = 2 * m + 1
        branch = (u % 3) == 1
        theta = lambda g: alg.eval_word(words[g], Y, X)
        tau = lambda h: alg.eval_word(words[h], Y, tau_y)

        if convention == "paper":
            first_rhs = lambda g: paper_prod(alg.pinv(theta(g)), g)
            lhs = paper_prod(f, alg.ppow(X, m))
            second_rhs = lambda h: (paper_prod(alg.pinv(tau(h)), h) if branch else
                                     paper_prod(alg.pinv(tau(h)), X, Y, h))
        else:
            first_rhs = lambda g: alg.pmul(alg.pinv(theta(g)), g)
            lhs = alg.pmul(f, alg.ppow(X, m))
            second_rhs = lambda h: (alg.pmul(alg.pinv(tau(h)), h) if branch else
                                    alg.pmul(alg.pmul(alg.pinv(tau(h)), alg.pmul(X, Y)), h))

        n1 = sum(f == first_rhs(g) for g in G)
        n2 = sum(lhs == second_rhs(h) for h in G)
        eq1 += n1 > 0
        eq2 += n2 > 0
        both += n1 > 0 and n2 > 0
        hist[n2] = hist.get(n2, 0) + 1
        (pass_indices if n1 > 0 and n2 > 0 else fail_indices).append(idx)

    return {
        "rows": len(rows), "first_equation_pass": eq1,
        "second_equation_pass": eq2, "both_equations_pass": both,
        "both_equations_fail": len(rows) - both,
        "second_solution_histogram": {str(k): v for k, v in sorted(hist.items())},
        "pass_indices": pass_indices, "fail_indices": fail_indices,
    }


def main() -> int:
    X, Y = build_marking()
    G = alg.closure([X, Y])
    words = alg.bfs_words(X, Y)
    assert len(G) == 504 and len(words) == 504
    # W-2 word evaluation and the paper/GAP product reversal canary.
    assert alg.pmul(X, Y) != alg.pmul(Y, X)
    assert paper_mul(X, Y) == alg.pmul(Y, X)
    theta_x = alg.eval_word(words[X], Y, X)
    theta_y = alg.eval_word(words[Y], Y, X)
    tau_x = Y
    # Paper tau(y)=y^-1*x^-1 evaluates natively as X^-1*Y^-1 (W-2 prepend).
    tau_y_paper = alg.pmul(alg.pinv(X), alg.pinv(Y))
    assert theta_x == Y and theta_y == X
    assert alg.eval_word(words[X], Y, tau_y_paper) == tau_x
    assert alg.eval_word(words[Y], Y, tau_y_paper) == tau_y_paper

    cert = json.loads(CERT.read_text(encoding="utf-8"))
    base = json.loads(BASE_CERT.read_text(encoding="utf-8"))
    rows = cert["b_kernel_equality"]["detail"]
    assert len(rows) == 54 and base["universe"]["n_ord"] == 9

    paper = scan(rows, G, words, X, Y, tau_y_paper, "paper")
    native_correct_tau = scan(rows, G, words, X, Y, tau_y_paper, "native_correct_tau")
    # Exact v1 negative control: wrong tau encoding plus native equation products.
    tau_y_v1 = alg.pmul(alg.pinv(Y), alg.pinv(X))
    legacy = scan(rows, G, words, X, Y, tau_y_v1, "v1_legacy")

    canonical_rows = json.dumps(rows, separators=(",", ":"), ensure_ascii=True)
    result = {
        "schema": "ls-ns4-independent/v2",
        "convention": {
            "paper_product": "paper AB = native GAP B*A",
            "paper_mul_definition": "paper_mul(a,b)=native_mul(b,a)",
            "tau_y_paper_word_native": "X^-1*Y^-1",
            "noncommutative_reversal_canary": True,
        },
        "correct_paper_replay": paper,
        "negative_controls": {
            "native_products_correct_tau_generator": native_correct_tau,
            "v1_legacy_native_products_and_reversed_tau": legacy,
        },
        "input": {
            "base_cert": str(BASE_CERT.relative_to(ROOT)).replace("\\", "/"),
            "base_cert_sha256": sha256(BASE_CERT),
            "settled_cert": str(CERT.relative_to(ROOT)).replace("\\", "/"),
            "settled_cert_sha256": sha256(CERT),
            "rows_canonical_sha256": hashlib.sha256(canonical_rows.encode()).hexdigest(),
            "pdf_sha256": sha256(PDF),
            "G_order": len(G), "X_order": next(n for n in range(1, 20) if alg.ppow(X, n) == IDENT),
        },
        "interpretation": "Only correct_paper_replay is the Cor.1.8 result; controls are convention canaries.",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
