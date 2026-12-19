p := 7;;
lambdaVal := PrimitiveRoot(GF(p));;
u1 := [[One(GF(p)),One(GF(p))],[Zero(GF(p)),One(GF(p))]];;
dL := [[lambdaVal,Zero(GF(p))],[Zero(GF(p)),lambdaVal^-1]];;

RepSym2 := function(g)
  local a,b,c,d, mat;
  a:=g[1][1];; b:=g[1][2];; c:=g[2][1];; d:=g[2][2];;
  mat := [ [a^2, a*b, b^2],
           [2*a*c, a*d+b*c, 2*b*d],
           [c^2, c*d, d^2] ];;
  return TransposedMat(mat);;
end;;

u1_S2 := RepSym2(u1);;
dL_S2 := RepSym2(dL);;
Print("u1_S2 = ", u1_S2, "\n");
Print("dL_S2 = ", dL_S2, "\n");

e1sq := [One(GF(p)),Zero(GF(p)),Zero(GF(p))];;
Print("u1_S2 * e1sq = ", u1_S2*e1sq, " (want fixed = ", e1sq, ")\n");
Print("dL_S2 * e1sq = ", dL_S2*e1sq, " (want lambda^2 * e1sq = ", lambdaVal^2*e1sq, ")\n");

# also try WITHOUT the extra TransposedMat (i.e. raw row-image matrix used directly with mat*v)
RepSym2raw := function(g)
  local a,b,c,d, mat;
  a:=g[1][1];; b:=g[1][2];; c:=g[2][1];; d:=g[2][2];;
  mat := [ [a^2, a*b, b^2],
           [2*a*c, a*d+b*c, 2*b*d],
           [c^2, c*d, d^2] ];;
  return mat;;
end;;
u1_S2raw := RepSym2raw(u1);;
dL_S2raw := RepSym2raw(dL);;
Print("raw: u1_S2raw * e1sq = ", u1_S2raw*e1sq, "\n");
Print("raw: dL_S2raw * e1sq = ", dL_S2raw*e1sq, " (want ", lambdaVal^2*e1sq, ")\n");
Print("raw: e1sq * u1_S2raw = ", e1sq*u1_S2raw, "\n");
Print("raw: e1sq * dL_S2raw = ", e1sq*dL_S2raw, " (want ", lambdaVal^2*e1sq, ")\n");
QUIT;
