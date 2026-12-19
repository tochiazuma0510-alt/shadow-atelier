from fractions import Fraction
data = {
    19: (61732, 137181, 23457780),
    23: (133838, 267675, 73878024),
    29: (365836, 682893, 297058020),
    31: (446866, 953313, 443290080),
}
preds = {19: "722.016959", 23: "969.844196", 29: "1682.007057", 31: "1922.006317"}
for p, (i2, i3, Q) in data.items():
    U = Fraction(2 * i2 * i3, Q)
    Ufloat = float(U)
    print(p, "U exact=", U, "as float=", repr(Ufloat), "decimal6=", format(Ufloat, ".6f"), "pred=", preds[p])
