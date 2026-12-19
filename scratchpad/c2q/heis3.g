# d for the relatively free windows  F2/(F2^p gamma_j(F2))  and Q8
F := FreeGroup("x","y");;
Rep := function(name, N)
  local P, g2, g3, d, X, Y, cbar, hom, dc;
  P := F/N;
  X := P.1;; Y := P.2;;
  g2 := DerivedSubgroup(P);
  g3 := CommutatorSubgroup(P, g2);
  d  := Size(g2)/Size(g3);
  cbar := Comm(Y, X);            # paper [x,y]
  hom := NaturalHomomorphismByNormalSubgroup(g2, g3);
  dc := Order(Image(hom, cbar));
  Print(name, "  |P|=", Size(P), "  |g2|=", Size(g2), " |g3|=", Size(g3),
        "  d=", d, "  ord([x,y] mod g3)=", dc, "  ord(x)=", Order(X), "\n");
end;;
x := F.1;; y := F.2;;
c := Comm(y,x);;                                   # paper [x,y]
# class-2 exponent-p windows:  F2^p * gamma_3
for p in [2,3,4,5,9] do
  Q := F / [x^p, y^p, Comm(x,c), Comm(y,c), Comm(x,Comm(x,y)), Comm(y,Comm(x,y))];
  Print("F2/(F2^",p," gamma3)   |P|=", Size(Q), "  |g2|=", Size(DerivedSubgroup(Q)),
        "  |g3|=", Size(CommutatorSubgroup(Q, DerivedSubgroup(Q))),
        "  d=", Size(DerivedSubgroup(Q))/Size(CommutatorSubgroup(Q,DerivedSubgroup(Q))), "\n");
od;
QUIT;
