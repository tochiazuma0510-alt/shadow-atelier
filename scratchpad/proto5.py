import importlib.util, json, os
import sympy as sp

HERE = "C:/Users/81905/Desktop/shadow-atelier/search"
spec = importlib.util.spec_from_file_location("nn", os.path.join(HERE, "ninfty-checker-native.py"))
nn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nn)

x = sp.symbols('x')
# triple root degenerate: a = (x+1)^3(x+2)(x+3)
a_expr = sp.expand((x+1)**3 * (x+2) * (x+3))
a_coeffs = [str(sp.Rational(c)) for c in sp.Poly(a_expr, x).all_coeffs()[::-1]]
print("a_coeffs:", a_coeffs)
# arbitrary p,f6 (won't matter, degree mismatch of gcd status expected first via Pell most likely fail earlier)
p_coeffs = ["1","0","1"]
f6_coeffs = ["1","0","0","0","0","0","1"]
res = nn.construct_checker_native(a_coeffs, p_coeffs, f6_coeffs)
print("triple-root case:", res["status"], res.get("diagnostics"))

# curve-consistency-failure: reuse checker_pos_01 a,p but wrong f6
def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)
cand = load(os.path.join(HERE, "fixtures/ninfty", "checker_pos_01.json"))
wrong_f6 = list(cand["f6"])
wrong_f6[0] = str(sp.Rational(wrong_f6[0]) + 1)  # perturb constant term, breaks Pell too probably
res2 = nn.construct_checker_native(cand["a"], cand["p"], wrong_f6)
print("wrong-f6 case:", res2["status"], res2.get("diagnostics"))
