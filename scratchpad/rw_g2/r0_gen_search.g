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
sizeG := Size(R0);;
Print("R0 built. Size = ", sizeG, "\n");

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
    t0 := Runtime();;
    sz := Size(Group(x,y));
    t1 := Runtime();;
    Print("trial ", trial, ": vx=",vx," vy=",vy," Size(<x,y>)=",sz," time_ms=",t1-t0,"\n");
    if sz = sizeG then
        found := true;
        witnessVx := vx; witnessVy := vy;
        break;
    fi;
od;
Print("FOUND: ", found, "\n");
if found then
    Print("witness vx=", witnessVx, " vy=", witnessVy, "\n");
fi;
