Read("search/probe/wac_v1/gap_output_prelude.g");
Reset(GlobalMersenneTwister, 20260806);;
p := 691;;
F := GF(p);;
one := One(F);; zero := Zero(F);;
A := [[zero, -one],[one,-one]] * one;;   # order3 det1  ("s")
B := [[zero,one],[one,zero]] * one;;     # order2 det-1 ("r")
AA := [[A[1][1],A[1][2],zero],[A[2][1],A[2][2],zero],[zero,zero,one]];;
BB := [[B[1][1],B[1][2],zero],[B[2][1],B[2][2],zero],[zero,zero,one]];;
T1 := [[one,zero,one],[zero,one,zero],[zero,zero,one]];;
T2 := [[one,zero,zero],[zero,one,one],[zero,zero,one]];;
R0 := Group(AA,BB,T1,T2);;
sizeG := Size(R0);;
Print("R0 Size = ", sizeG, "\n");
Print("A (int) = ", List(A, row -> List(row, IntFFE)), " det=", IntFFE(DeterminantMat(A)), " order=", Order(A), "\n");
Print("B (int) = ", List(B, row -> List(row, IntFFE)), " det=", IntFFE(DeterminantMat(B)), " order=", Order(B), "\n");
Print("faithful <A,B> size = ", Size(Group(A,B)), "\n");

BuildElt := function(lin, v)
    return [[lin[1][1],lin[1][2],v[1]],[lin[2][1],lin[2][2],v[2]],[zero,zero,one]];
end;;
id3 := IdentityMat(3,F);;

found := false;;
witnessVx := fail;; witnessVy := fail;;
for trial in [1..20] do
    repeat
        vx := [Random(F), Random(F)];
        x := BuildElt(B, vx);
    until x^2 = id3;
    repeat
        vy := [Random(F), Random(F)];
        y := BuildElt(A, vy);
    until y^3 = id3;
    sz := Size(Group(x,y));
    Print("trial ", trial, ": vx_int=",List(vx,IntFFE)," vy_int=",List(vy,IntFFE)," Size=",sz,"\n");
    if sz = sizeG then
        found := true;
        witnessVx := List(vx,IntFFE); witnessVy := List(vy,IntFFE);
        break;
    fi;
od;
Print("FOUND=", found, "\n");
if found then
    Print("WITNESS vx_int=", witnessVx, " vy_int=", witnessVy, "\n");
fi;

Print("Center()/AbelianInvariants() machine reconfirmation WAIVED per coordinator ruling 710 (i)(ii) are paper-side LADDER-WIN candidate results, not GAP-recomputed here.\n");
