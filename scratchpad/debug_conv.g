p := 7;;
lambdaVal := PrimitiveRoot(GF(p));;
u1 := [[One(GF(p)),One(GF(p))],[Zero(GF(p)),One(GF(p))]];;
dL := [[lambdaVal,Zero(GF(p))],[Zero(GF(p)),lambdaVal^-1]];;

RepAd := function(g, p)
  local ginv, e, h, f, basis, images, mat, i, img, coordsOf, X;
  ginv := g^-1;
  e := [[0,1],[0,0]]*Z(p)^0;;  h := [[1,0],[0,-1]]*Z(p)^0;;  f := [[0,0],[1,0]]*Z(p)^0;;
  basis := [e,h,f];;
  coordsOf := function(X) return [X[1][2], X[1][1], X[2][1]]; end;;
  images := [];;
  for X in basis do
    img := g*X*ginv;;
    Add(images, coordsOf(img));
  od;
  mat := TransposedMat(images);;
  return mat;;
end;;

u1_Ad := RepAd(u1, p);;
dL_Ad := RepAd(dL, p);;
Print("u1_Ad = ", u1_Ad, "\n");
Print("dL_Ad = ", dL_Ad, "\n");
Print("expect: e should be P-fixed and have T-weight lambda^2\n");
# e has coords [1,0,0] (a=1,b=0,c=0 in basis e,h,f)
ecoord := [One(GF(p)),Zero(GF(p)),Zero(GF(p))];;
Print("u1_Ad * ecoord (col) = ", u1_Ad*ecoord, "\n");
Print("ecoord * u1_Ad (row) = ", ecoord*u1_Ad, "\n");
Print("u1_Ad's action check: does mat*v or v*mat fix e?\n");
Print("dL_Ad * ecoord = ", dL_Ad*ecoord, " (want lambda^2 * ecoord = ", lambdaVal^2*ecoord,")\n");
Print("ecoord * dL_Ad = ", ecoord*dL_Ad, "\n");
QUIT;
