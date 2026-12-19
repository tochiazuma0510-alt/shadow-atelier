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

nullMat := u1_S2 - IdentityMat(3, GF(p));;
Print("nullMat = ", nullMat, "\n");
invBasis := NullspaceMat(TransposedMat(nullMat));;
Print("invBasis (via TransposedMat convention) = ", invBasis, "\n");
invBasis2 := NullspaceMat(nullMat);;
Print("invBasis (direct, no transpose) = ", invBasis2, "\n");

# test v*mat vs mat*v conventions
for v in invBasis2 do
  Print("v=",v," v*dL_S2=", v*dL_S2, " dL_S2*v=", dL_S2*v, "\n");
od;
QUIT;
