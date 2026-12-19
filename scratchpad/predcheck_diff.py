from fractions import Fraction
import json

data = {
    19: (61732, 137181, 23457780),
    23: (133838, 267675, 73878024),
    29: (365836, 682893, 297058020),
    31: (446866, 953313, 443290080),
}
preds = {19: "722.016959", 23: "969.844196", 29: "1682.007057", 31: "1922.006317"}

out = []
for p, (i2, i3, Q) in data.items():
    U = Fraction(2 * i2 * i3, Q)
    Ufloat = float(U)
    measured_6dp = format(Ufloat, ".6f")
    pred = preds[p]
    exact_match_6dp = (measured_6dp == pred)
    diff = Ufloat - float(pred)
    out.append({
        "p": p,
        "i2_Qp": i2,
        "i3_Qp": i3,
        "Qp_order": Q,
        "U_exact_rational": f"{U.numerator}/{U.denominator}",
        "U_float": Ufloat,
        "U_measured_6dp": measured_6dp,
        "U_frozen_prediction_6dp": pred,
        "exact_match_6dp": exact_match_6dp,
        "diff_measured_minus_predicted": diff,
    })
    print(p, measured_6dp, pred, exact_match_6dp, diff)

with open(r"C:\Users\81905\Desktop\shadow-atelier\scratchpad\predcheck_diff_out.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
