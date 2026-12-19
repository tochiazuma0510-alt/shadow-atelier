Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
F := GF(p);;
one := One(F);; zero := Zero(F);;
A := [[zero, -one],[one,-one]] * one;;
B := [[zero,one],[one,zero]] * one;;
AA := [[A[1][1],A[1][2],zero],[A[2][1],A[2][2],zero],[zero,zero,one]];;
BB := [[B[1][1],B[1][2],zero],[B[2][1],B[2][2],zero],[zero,zero,one]];;
T1 := [[one,zero,one],[zero,one,zero],[zero,zero,one]];;
T2 := [[one,zero,zero],[zero,one,one],[zero,zero,one]];;
R0 := Group(AA,BB,T1,T2);;
Print("R0 built. Size = ", Size(R0), "\n");

Print("Converting to permutation group via natural affine action...\n");
V := F^2;;
pts := AsList(V);;
Print("Num points = ", Length(pts), "\n");

ActFun := function(pt, g)
    local v;
    v := pt * g{[1,2]}{[1,2]} + g{[3]}{[1,2]}[1];
    return v;
end;;

# simpler: use OnAffineSubspaces or manual action via matrix-vector; test on one point
Print("Test action of AA on pts[2]: ", pts[2], " -> ");
testv := pts[2]{[1,2]};;
Print(testv * AA{[1,2]}{[1,2]}, "\n");
