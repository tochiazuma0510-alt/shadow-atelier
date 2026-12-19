Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
F := GF(p);;
one := One(F);; zero := Zero(F);;
A := [[zero, -one],[one,-one]] * one;;   # order 3, det 1  (candidate "s")
B := [[zero,one],[one,zero]] * one;;      # order 2, det -1 (candidate "r")

Print("det A = ", DeterminantMat(A), " (expect one=Z(691)^0)\n");
Print("det B = ", DeterminantMat(B), " (expect Z(691)^345 = -1)\n");
Print("Order A = ", Order(A), " Order B = ", Order(B), "\n");

# faithfulness of S3 -> GL2(F_p): check A,B generate a group of size 6
S3mat := Group(A,B);;
Print("Size(<A,B>) = ", Size(S3mat), " (faithful iff =6)\n");

# R0 := F_p^2 semidirect S3, realized as affine 3x3 matrices over F_p (embed in AGL(2,p))
AA := [[A[1][1],A[1][2],zero],[A[2][1],A[2][2],zero],[zero,zero,one]];;
BB := [[B[1][1],B[1][2],zero],[B[2][1],B[2][2],zero],[zero,zero,one]];;
T1 := [[one,zero,one],[zero,one,zero],[zero,zero,one]];;
T2 := [[one,zero,zero],[zero,one,one],[zero,zero,one]];;

t0 := Runtime();;
R0 := Group(AA,BB,T1,T2);;
Print("R0 built. Size(R0) = ", Size(R0), "\n");
Print("expected 6*p^2 = ", 6*p^2, "\n");
t1 := Runtime();;
Print("time ms: ", t1-t0, "\n");

# (i) center
Z := Center(R0);;
Print("Center(R0) trivial: ", IsTrivial(Z), "  |Z|=", Size(Z), "\n");

# (ii) abelianization
D := DerivedSubgroup(R0);;
Gab := R0/D;;
Print("AbelianInvariants(R0) = ", AbelianInvariants(R0), "\n");
Print("StructureDescription(Gab) = ", StructureDescription(Gab), "\n");

# (iii) (2,3)-generation: random search
# x = BB * (translation by (vx,vy)), must have x^2=1
# y = AA * (translation by (wx,wy)), must have y^3=1
RandVec := function()
    return [Random(F), Random(F)];
end;;

BuildElt := function(lin, v)
    return [[lin[1][1],lin[1][2],v[1]],[lin[2][1],lin[2][2],v[2]],[zero,zero,one]];
end;;

found := false;;
attempts := 0;;
witnessX := fail;; witnessY := fail;; witnessVx := fail;; witnessVy := fail;;
sizeG := Size(R0);;
for trial in [1..20] do
    attempts := attempts + 1;
    repeat
        vx := RandVec();
        x := BuildElt(B, vx);
    until x^2 = x^0;
    repeat
        vy := RandVec();
        y := BuildElt(A, vy);
    until y^3 = y^0;
    sz := Size(Group(x,y));
    Print("trial ", trial, ": vx=",vx," vy=",vy," Size(<x,y>)=",sz,"\n");
    if sz = sizeG then
        found := true;
        witnessX := vx; witnessY := vy;
        break;
    fi;
od;
Print("FOUND: ", found, "  attempts used: ", attempts, "\n");
if found then
    Print("witness vx = ", witnessX, "  vy = ", witnessY, "\n");
fi;
