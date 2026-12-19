MakeXY := function(n)
  local r, s, rs, mk;
  r := PermList(Concatenation(List([1..n-1], i -> i+1), [1]));
  s := PermList(List([1..n], i -> ((n - (i-1)) mod n) + 1));
  rs := s*r;
  mk := function(p0,p1,p2)
    local l,i; l := [];
    for i in [1..n] do l[i] := i^p0; od;
    for i in [1..n] do l[n+i] := n + i^p1; od;
    for i in [1..n] do l[2*n+i] := 2*n + i^p2; od;
    return PermList(l); end;
  return [mk(r,s,s), mk(rs,r,rs)];
end;;
Rep := function(name, X, Y)
  local P,g2,g3,d,hom,dc;
  P := Group(X,Y); g2 := DerivedSubgroup(P); g3 := CommutatorSubgroup(P,g2);
  d := Size(g2)/Size(g3);
  hom := NaturalHomomorphismByNormalSubgroup(g2,g3);
  dc := Order(Image(hom, Comm(Y,X)));
  Print(name, " |P|=",Size(P)," |g2|=",Size(g2)," |g3|=",Size(g3)," d=",d,
        " ord([x,y] mod g3)=",dc," ord(x)=",Order(X)," ord(y)=",Order(Y),"\n");
end;;
# 1a = N_Q : Q8 with x->i, y->j
Q := QuaternionGroup(IsPermGroup,8);; qg := GeneratorsOfGroup(Q);;
Rep("1a N_Q (Q8)", qg[1], qg[2]);
# 2a = N_2 : F2/F2^4 gamma3  (order 32) ; 2b = N_3 : F2/F2^4 gamma4 (order 128)
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
G2a := F/[x^4, y^4, (x*y)^4, (x*y^-1)^4, Comm(x,Comm(y,x)), Comm(y,Comm(y,x))];;
Print("2a candidate |P|=", Size(G2a), "\n");
Rep("2a N_2", G2a.1, G2a.2);
# fibre products with G3
xy3 := MakeXY(3);; X3 := xy3[1];; Y3 := xy3[2];;
G3 := Group(X3,Y3);;
D := DirectProduct(G3, Q);;
e1 := Embedding(D,1);; e2 := Embedding(D,2);;
XX := Image(e1,X3)*Image(e2,qg[1]);; YY := Image(e1,Y3)*Image(e2,qg[2]);;
Rep("1b M_Q = G3 x_{C2^2} Q8", XX, YY);
QUIT;
