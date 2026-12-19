q := 7;;
F := GF(q);;
slOrder := q*(q^2-1);;
h2Order := 2*slOrder;;
h6Order := 6*slOrder;;
Print("q=7: |SL|=", slOrder, " |H2|=", h2Order, " |H6|=", h6Order, "\n");

# find omega (primitive cube root, 3|6)
omega := fail;;
for cand in Elements(F) do
  if cand<>Zero(F) and cand^3=One(F) and cand<>One(F) then omega:=cand; break; fi;
od;
Print("omega=", omega, "\n");

Dmat := [[One(F),Zero(F)],[Zero(F),-One(F)]];;
Bmat := [[omega,Zero(F)],[Zero(F),omega^-1]];;

t0 := Runtime();;
g := [[One(F),One(F)],[Zero(F),One(F)]] * [[One(F),Zero(F)],[One(F),One(F)]];;  # simple invertible
a := g*Dmat*g^-1;;
h := [[One(F)+One(F),One(F)],[One(F),One(F)]];;
b := h*Bmat*h^-1;;
Print("Size(Group(a,b)) = ", Size(Group(a,b)), " (expect ", h2Order, " if positive)\n");
t1 := Runtime();;
Print("elapsed ms = ", t1-t0, "\n");
QUIT;
