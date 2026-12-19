# independent verification of Q3-M1 witness (does not import q3_m1_v1.g's code, just
# re-derives sigma1 fresh and checks the reported witness values directly).
p := 691;;
p2 := p^2;;
Zp2 := Integers mod p2;;

ahat := [[483,28],[59,208]] * One(Zp2);;
bhat := [[245,158],[69,445]] * One(Zp2);;
DetMod2 := function(M) return M[1][1]*M[2][2] - M[1][2]*M[2][1];; end;;
detA := DetMod2(ahat);;  detB := DetMod2(bhat);;
lamA := -(detA^-1);;  lamB := detB^-1;;
a0 := [[lamA,Zero(Zp2)],[Zero(Zp2),One(Zp2)]] * ahat;;
b0 := [[lamB,Zero(Zp2)],[Zero(Zp2),One(Zp2)]] * bhat;;
atilde := a0^p;;
btilde := b0^p;;
sigma1 := btilde^-1 * atilde;;

Mu := sigma1^3407;;
Print("sigma1^3407 = ", List(Mu, r -> List(r, Int)), "\n");

vprime := [[121362,169410],[0,356118]] * One(Zp2);;
uprime := [[441037,6442],[350246,36444]] * One(Zp2);;

# check vprime has order exactly 3
vprimeOrder3 := (vprime^3 = IdentityMat(2,Zp2)) and (vprime <> IdentityMat(2,Zp2));;
Print("v' has order exactly 3: ", vprimeOrder3, "\n");
Print("det(v') = ", Int(DetMod2(vprime)), " (expect 1)\n");

# check uprime = vprime * Mu
recomputedUprime := vprime * Mu;;
matchCheck := (recomputedUprime = uprime);;
Print("recomputed v'*sigma1^3407 == reported u': ", matchCheck, "\n");

# check uprime has order exactly 2
uprimeOrder2 := (uprime^2 = IdentityMat(2,Zp2)) and (uprime <> IdentityMat(2,Zp2));;
Print("u' has order exactly 2: ", uprimeOrder2, "\n");
Print("det(u') = ", Int(DetMod2(uprime)), "\n");

allOk := vprimeOrder3 and matchCheck and uprimeOrder2;;
Print("\n=== INDEPENDENT VERIFICATION: ", allOk, " ===\n");
QUIT;
