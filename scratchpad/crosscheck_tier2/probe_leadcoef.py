import sys, json
from pathlib import Path
sys.path.insert(0, str(Path("scratchpad/crosscheck_tier2")))
import my_tier2_v2 as mine
import sympy as sp

w, a, b, P_generic, gamma, c = mine.build_P_and_gamma()
P_on_curve = sum(c[j] * w**j for j in range(0, 9)) + 2 * w**9
R1 = sp.expand(P_on_curve - 2 * w**9)
R1poly = sp.Poly(R1, w)
lead = R1poly.LC()  # leading coeff as poly in a,b
lead_poly = sp.Poly(lead, a, b)
print("leading coeff of R1 (as poly in w) total degree(s):", set(sum(m) for m,_ in lead_poly.terms()))
r = sp.symbols("r")
leadr = sp.expand(lead.subs(b, r*a))
lead_a_deg = sp.Poly(leadr, a).degree() if leadr.free_symbols & {a} else 0
print("lead(a, r*a) =", leadr, " a-power:", lead_a_deg)

# ratio previously found at r=3/2 and r=7/5:
ratios = {
 sp.Rational(3,2): sp.Rational(2305151641704739865550162210776736814888014714040791093319468327117620480780256993693638163881809296487340790163086877037849355908884365060126648092642067884128382854253290497089,93586257131620552048215007609616697956380891537858160661058788843296934298226909345536761937540069956142177886860583269501006343181790656572684870919355033522337572430065911158412558809004335443982069194803113416817063239539492656704413398643536598276928597236121600000000000000),
}
lead32 = lead.subs(b, sp.Rational(3,2)*a).subs(a,1)
lead75 = lead.subs(b, sp.Rational(7,5)*a).subs(a,1)
print("lead@r=3/2:", lead32, "  lead@r=7/5:", lead75)

# ratios recomputed from the crosscheck result file
import json
res = json.loads(Path("scratchpad/crosscheck_tier2/independent_discR1_crosscheck_result.json").read_text(encoding="utf-8"))
rats = [sp.sympify(x) for x in res["ratios_f_over_g"]]
pts = [sp.sympify(x) for x in res["test_points"]]
leads = [lead.subs(b, rv*a).subs(a,1) for rv in pts]
print("points:", pts)
print("ratios f/g:", [sp.nsimplify(x) for x in rats])
print("leads:", leads)
for k in [-3,-2,-1,1,2,3]:
    vals = [sp.simplify(rats[i] / leads[i]**k) for i in range(len(pts))]
    same = len(set(vals)) == 1
    print(f"k={k}: ratio/lead^k constant = {same}", vals if same else vals[:2])
