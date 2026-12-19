# conv_check.g -- (1) verify the CLOSED-FORM (word-free) full-hexagon test against the
# literal group on the TOY window; (2) measure free-group word lengths that enter the
# Lane V cost bound.
#
# Closed form (own derivation).  State (t,d) denotes g = d~ * t~.  With the CORRECT
# pure-Q rule newD = d * Ad(t~)(q), and  A1 := Ad(s1)|_Q,  A2 := Ad(s2)|_Q,
# A12 := A1 o A2 = Ad(s1 s2),  A21 := A2 o A1 = Ad(s2 s1),
# beta := A1(y) = y^-1 x^-1 c,  alpha := A2(x) = x^-1 y^-1 c :
#
#   (3.3)  <=>  x^m * A1(f^-1) * beta^m * A12(f)  =  f^-1 * A12(x^-m) * c^m     [both at t=4]
#   (3.4)  <=>  f^-1 * y^m * A2(f) * alpha^m      =  A21(y^-m) * c^m * A21(f)   [both at t=5]
#
# Everything m-dependent is precomputable once per m; per candidate only 4 automorphism
# images + ~12 multiplications, INDEPENDENT of the word length of f.

PF := function(b) if b then return "PASS"; else return "FAIL"; fi; end;;

# ---------- TOY window: Q = F2/(gamma3 F2^3) = 3^{1+2}, c -> 1, |B3/N| = 162 ----------
FreeB := FreeGroup("s1","s2");;
s1 := FreeB.1;; s2 := FreeB.2;;
xw := s1^2;; yw := s2^2;;
Gfp := FreeB/[ s1*s2*s1*(s2*s1*s2)^-1, (s1*s2)^3,
               xw^3, yw^3, Comm(xw,yw)^3, Comm(Comm(xw,yw),xw), Comm(Comm(xw,yw),yw) ];;
iso := IsomorphismPermGroup(Gfp);;
S1 := Image(iso, Gfp.1);;  S2 := Image(iso, Gfp.2);;
GP := Group(S1,S2);;
Xg := S1^2;;  Yg := S2^2;;  Cg := (S1*S2)^3;;
Qg := Group(Xg,Yg);;
Print("|B3/N| = ", Size(Gfp), "   |Q| = ", Size(Qg), "   c trivial: ", Cg = One(GP), "\n");

# ---------- A1, A2 as automorphisms of Q, built from (1.11)/(1.12) ----------
A1 := GroupHomomorphismByImages(Qg, Qg, [Xg,Yg], [Xg, Yg^-1*Xg^-1*Cg]);;
A2 := GroupHomomorphismByImages(Qg, Qg, [Xg,Yg], [Xg^-1*Yg^-1*Cg, Yg]);;
Print("A1 is a well-defined automorphism: ", A1 <> fail, "   A2: ", A2 <> fail, "\n");
# cross-check against literal conjugation in B3/N
qs := Elements(Qg);;
Print("[", PF(ForAll(qs, q -> Image(A1,q) = S1*q*S1^-1)), "] A1 == conjugation by s1 on all ", Length(qs), " elements of Q\n");
Print("[", PF(ForAll(qs, q -> Image(A2,q) = S2*q*S2^-1)), "] A2 == conjugation by s2 on all ", Length(qs), " elements of Q\n");

A12 := function(q) return Image(A1, Image(A2, q)); end;;
A21 := function(q) return Image(A2, Image(A1, q)); end;;
Print("[", PF(ForAll(qs, q -> A12(q) = (S1*S2)*q*(S1*S2)^-1)), "] A12 == conjugation by s1s2\n");
Print("[", PF(ForAll(qs, q -> A21(q) = (S2*S1)*q*(S2*S1)^-1)), "] A21 == conjugation by s2s1\n\n");

beta := Image(A1, Yg);;   alpha := Image(A2, Xg);;

# ---------- closed form ----------
EvalClosed := function(m, f)
  local l33, r33, l34, r34;
  l33 := Xg^m * Image(A1, f^-1) * beta^m * A12(f);
  r33 := f^-1 * A12(Xg^(-m)) * Cg^m;
  l34 := f^-1 * Yg^m * Image(A2, f) * alpha^m;
  r34 := A21(Yg^(-m)) * Cg^m * A21(f);
  return rec(hex33 := (l33 = r33), hex34 := (l34 = r34));
end;;
# ---------- literal ground truth ----------
EvalLiteral := function(m, f)
  local u;  u := 2*m+1;
  return rec(hex33 := (S1^u * f^-1 * S2^u * f = f^-1 * S1 * S2 * Xg^(-m) * Cg^m),
             hex34 := (f^-1 * S2^u * f * S1^u = S2 * S1 * Yg^(-m) * Cg^m * f));
end;;

Print("closed form vs literal, ALL ", Length(qs), " f in Q  x  m in 0..5  (not just charming):\n");
bad := 0;; tot := 0;;
for m in [0..5] do
  for f in qs do
    tot := tot + 1;
    if EvalClosed(m,f) <> EvalLiteral(m,f) then bad := bad + 1; fi;
  od;
od;
Print("[", PF(bad=0), "] mismatches = ", bad, " / ", tot, "\n\n");

Print("verdict table on the dummy family f = [x,y]^k (charming), m in {0,2} = X_N:\n");
aa := Comm(Xg,Yg);;
for m in [0,2] do
  for k in [0,1,2] do
    Print("   m=", m, " k=", k, "  literal=", PF(EvalLiteral(m,aa^k).hex33), "/", PF(EvalLiteral(m,aa^k).hex34),
          "   closed=", PF(EvalClosed(m,aa^k).hex33), "/", PF(EvalClosed(m,aa^k).hex34), "\n");
  od;
od;

# ---------- word lengths entering the Lane V (repair A) cost bound ----------
Print("\n--- free-group word lengths (x,y letters), reduced in F(x,y) ---\n");
FF := FreeGroup("x","y");;  xx := FF.1;; yy := FF.2;;
c2  := Comm(yy,xx);;
c31 := Comm(c2,xx);;  c32 := Comm(c2,yy);;
c41 := Comm(c31,xx);; c42 := Comm(c31,yy);; c43 := Comm(c32,yy);;
basics := [c2,c31,c32,c41,c42,c43];;
Print("basic commutators of gamma2 (weights 2,3,3,4,4,4): ",
      List(basics, w -> Length(LetterRepAssocWord(w))), "  sum L_basic = ",
      Sum(basics, w -> Length(LetterRepAssocWord(w))), "\n");
Print("worst normal form  g1^6...g6^6  (basic-commutator basis): length <= ",
      6*Sum(basics, w -> Length(LetterRepAssocWord(w))), " (x,y letters)\n");
h4 := Comm(Comm(Comm(xx,yy),xx),xx) * Comm(Comm(Comm(xx,yy),xx),yy)^4
      * Comm(Comm(Comm(xx,yy),yy),yy);;
h3 := Comm(Comm(xx,yy),xx) * Comm(Comm(xx,yy),yy);;
Print("calibration candidates: |h3| = ", Length(LetterRepAssocWord(h3)),
      ",  |h4^t| for t=0..6 = ", List([0..6], t -> Length(LetterRepAssocWord(h4^t))), "\n");
Print("[DONE]\n");
QUIT;
