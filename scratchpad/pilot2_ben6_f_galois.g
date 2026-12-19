x := Indeterminate(Rationals,"x");;
psl := PSL(2,8);;
pgl := PGammaL(2,8);;
Print("--- degree-9 transitive groups with 7 dividing the order ---\n");
for i in [1..NrTransitiveGroups(9)] do
  g := TransitiveGroup(9,i);
  if Size(g) mod 7 = 0 then
    Print("  9T",i," order ",Size(g),
          "  isoPSL28=", Size(g)=504 and IsomorphismGroups(g,psl)<>fail,
          "  isoPGammaL28=", Size(g)=1512 and IsomorphismGroups(g,pgl)<>fail, "\n");
  fi;
od;
x2 := PermList([2,9,5,8,4,7,1,6,3]);;
y2 := PermList([3,4,8,9,2,1,5,7,6]);;
G := Group(x2,y2);;
Print("target G  order ",Size(G),"  9T id ",TransitiveIdentification(G),"\n");
NN := Normalizer(SymmetricGroup(9),G);;
Print("N_S9(G)   order ",Size(NN),"  9T id ",TransitiveIdentification(NN),"\n");
Print("N is PGammaL(2,8): ", IsomorphismGroups(NN,pgl)<>fail, "\n");
Print("--- GaloisType of the fibre polynomials ---\n");
polys := [
 [ "3",   (262144)*x^9+(-44236800)*x^8+(-79626240)*x^7+(-338411520)*x^6+(-323979264)*x^5+(-661768704)*x^4+(-279749376)*x^3+(-427882176)*x^2+(-68628060)*x^1+(-77635179) ],
 [ "5",   (6553600)*x^9+(-280166400)*x^8+(-339148800)*x^7+(-2060697600)*x^6+(-1596672000)*x^5+(-3828902400)*x^4+(-1477958400)*x^3+(-2401617600)*x^2+(-376674300)*x^1+(-299568699) ],
 [ "7",   (321126400)*x^9+(-8410300416)*x^8+(-5982584832)*x^7+(-59760820224)*x^6+(-36358834176)*x^5+(-105729587712)*x^4+(-36898364160)*x^3+(-64256649408)*x^2+(-9833705532)*x^1+(-5827902291) ],
 [ "1/5", (262144)*x^9+(3473408)*x^8+(15794176)*x^7+(31342592)*x^6+(51738624)*x^5+(72893952)*x^4+(38939904)*x^3+(51409728)*x^2+(8737956)*x^1+(-944641683) ] ];;
for pr in polys do
  Print("t0 = ", pr[1], " : irreducible = ", IsIrreducible(pr[2]));
  t := GaloisType(pr[2]);
  Print("  GaloisType = 9T", t, "  order = ", Size(TransitiveGroup(9,t)),
        "  isoPGammaL28 = ", Size(TransitiveGroup(9,t))=1512 and IsomorphismGroups(TransitiveGroup(9,t),pgl)<>fail, "\n");
od;
QUIT;
