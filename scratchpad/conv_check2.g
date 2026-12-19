# conv_check2.g -- (1) closed form on a CONTROL toy window with c NONTRIVIAL (validates
# the c-terms, which the c->1 main window cannot); (2) free-group word lengths for the
# Lane V (repair A) cost bound.
PF := function(b) if b then return "PASS"; else return "FAIL"; fi; end;;

# ---- control toy: impose only the F2-side verbal relations; c^3 is then forced ----
FreeB := FreeGroup("s1","s2");;
s1 := FreeB.1;; s2 := FreeB.2;;
xw := s1^2;; yw := s2^2;;
Gfp := FreeB/[ s1*s2*s1*(s2*s1*s2)^-1,
               xw^3, yw^3, Comm(xw,yw)^3, Comm(Comm(xw,yw),xw), Comm(Comm(xw,yw),yw) ];;
Print("|B3/N0| = ", Size(Gfp), "\n");
iso := IsomorphismPermGroup(Gfp);;
S1 := Image(iso, Gfp.1);;  S2 := Image(iso, Gfp.2);;
GP := Group(S1,S2);;
Xg := S1^2;;  Yg := S2^2;;  Cg := (S1*S2)^3;;
Qg := Group(Xg,Yg,Cg);;
Print("|Q0| = ", Size(Qg), "   Order(c) = ", Order(Cg),
      "   c central in B3/N0: ", ForAll([S1,S2], g -> g*Cg = Cg*g), "\n");

A1 := GroupHomomorphismByImages(Qg, Qg, [Xg,Yg,Cg], [Xg, Yg^-1*Xg^-1*Cg, Cg]);;
A2 := GroupHomomorphismByImages(Qg, Qg, [Xg,Yg,Cg], [Xg^-1*Yg^-1*Cg, Yg, Cg]);;
qs := Elements(Qg);;
Print("[", PF(A1<>fail and ForAll(qs, q -> Image(A1,q) = S1*q*S1^-1)), "] A1 == conj by s1 on all ", Length(qs), " elts\n");
Print("[", PF(A2<>fail and ForAll(qs, q -> Image(A2,q) = S2*q*S2^-1)), "] A2 == conj by s2 on all ", Length(qs), " elts\n");
A12 := function(q) return Image(A1, Image(A2, q)); end;;
A21 := function(q) return Image(A2, Image(A1, q)); end;;
beta := Image(A1, Yg);;   alpha := Image(A2, Xg);;

EvalClosed := function(m, f)
  return rec(hex33 := (Xg^m * Image(A1,f^-1) * beta^m * A12(f) = f^-1 * A12(Xg^(-m)) * Cg^m),
             hex34 := (f^-1 * Yg^m * Image(A2,f) * alpha^m = A21(Yg^(-m)) * Cg^m * A21(f)));
end;;
EvalLiteral := function(m, f)
  local u;  u := 2*m+1;
  return rec(hex33 := (S1^u * f^-1 * S2^u * f = f^-1 * S1 * S2 * Xg^(-m) * Cg^m),
             hex34 := (f^-1 * S2^u * f * S1^u = S2 * S1 * Yg^(-m) * Cg^m * f));
end;;
bad := 0;; tot := 0;;
for m in [0..5] do
  for f in qs do
    tot := tot + 1;
    if EvalClosed(m,f) <> EvalLiteral(m,f) then bad := bad + 1; fi;
  od;
od;
Print("[", PF(bad=0), "] closed form vs literal on the c-NONTRIVIAL window: mismatches = ", bad, " / ", tot, "\n");

# ---- word lengths entering the Lane V repair-A cost bound ----
Print("\n--- free-group word lengths (x,y letters), freely reduced ---\n");
FXY := FreeGroup("x","y");;  xx := FXY.1;; yy := FXY.2;;
c2  := Comm(yy,xx);;
c31 := Comm(c2,xx);;  c32 := Comm(c2,yy);;
c41 := Comm(c31,xx);; c42 := Comm(c31,yy);; c43 := Comm(c32,yy);;
basics := [c2,c31,c32,c41,c42,c43];;
lens := List(basics, w -> Length(LetterRepAssocWord(w)));;
Print("basic commutators of gamma2, weights (2,3,3,4,4,4): ", lens, "   sum L_basic = ", Sum(lens), "\n");
Print("worst normal form g1^6...g6^6 in that basis: |f|_xy <= ", Sum(List(basics, w -> Length(LetterRepAssocWord(w^6)))),
      "   (naive bound 6*L_basic = ", 6*Sum(lens), ")\n");
h4 := Comm(Comm(Comm(xx,yy),xx),xx) * Comm(Comm(Comm(xx,yy),xx),yy)^4
      * Comm(Comm(Comm(xx,yy),yy),yy);;
h3 := Comm(Comm(xx,yy),xx) * Comm(Comm(xx,yy),yy);;
Print("calibration: |h3| = ", Length(LetterRepAssocWord(h3)),
      "   |h4^t|, t=0..6 = ", List([0..6], t -> Length(LetterRepAssocWord(h4^t))), "\n");
Print("[DONE]\n");
QUIT;
