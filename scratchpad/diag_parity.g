Read("search/probe/wac_v1/gap_output_prelude.g");
JUDGE_LIBRARY_ONLY := true;;
Read("search/kerchi-judge.g");

n := 24;;
a1 := ( 1,13)( 2, 9)( 3, 5)( 4,24)( 6, 8)( 7,21)(10,12)(11,20)(14,16)(15,22)(17,19)(18,23);;
b1 := ( 1,12, 9)( 2, 8, 5)( 3, 4,24)( 6, 7,21)(10,11,20)(13,19,16)(14,15,22)(17,18,23);;
Snn := SymmetricGroup(n);;  Ann := AlternatingGroup(n);;
aE := a1 * (n+1, n+3);;  bE := b1 * (n+1, n+3, n+2);;
s1 := bE^-1 * aE;;  s2 := aE * bE^2;;
W := MakeWindow(s1, s2);;

CyFullS := Centralizer(Snn, W.y);;
CyFullA := Centralizer(Ann, W.y);;
Print("|C_S24(y)| = ", Size(CyFullS), "   |C_A24(y)| = ", Size(CyFullA),
      "   ratio = ", Size(CyFullS)/Size(CyFullA), "\n");
Print("C_S24(y) subset A24 ? ", IsSubset(Ann, CyFullS), "\n");

CxFullS := Centralizer(Snn, W.x);;
CxFullA := Centralizer(Ann, W.x);;
Print("|C_S24(x)| = ", Size(CxFullS), "   |C_A24(x)| = ", Size(CxFullA),
      "   ratio = ", Size(CxFullS)/Size(CxFullA), "\n");

Print("DIAG_PARITY_DONE\n");
QUIT;
