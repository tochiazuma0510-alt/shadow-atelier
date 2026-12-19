out := "C:/Users/81905/Desktop/shadow-atelier/scratchpad/pilot2_ben6_f3_galois_out.txt";;
PrintTo(out, "");
x := Indeterminate(Rationals,"x");;
pgl := PGammaL(2,8);;
f3 := x^9-2997*x^8+2052*x^7+15228*x^6+67230*x^5-373734*x^4+398196*x^3-411156*x^2+478953*x-648909;;
f4 := x^9-783*x^8+972*x^7+972*x^6+31590*x^5-131706*x^4+187596*x^3-201204*x^2+216513*x-183951;;
for pr in [ ["t0=4", f4], ["t0=3", f3] ] do
  AppendTo(out, pr[1], " irreducible = ", IsIrreducible(pr[2]), "\n");
  t := GaloisType(pr[2]);
  AppendTo(out, pr[1], " GaloisType = 9T", t,
           "   order = ", Size(TransitiveGroup(9,t)),
           "   isoPGammaL28 = ",
           Size(TransitiveGroup(9,t))=1512 and IsomorphismGroups(TransitiveGroup(9,t),pgl)<>fail,
           "\n");
od;
AppendTo(out, "DONE\n");
QUIT;
