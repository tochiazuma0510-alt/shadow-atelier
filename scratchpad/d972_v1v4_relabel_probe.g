Read("search/probe/wac_v1/gap_output_prelude.g");
LoadPackage("json");;
S := PSL(2,8);;
G := PGammaL(2,8);;
artifactData := JsonStringToGap(StringFile("search/certs/d972_b4_word_key_artifact_v1_20260816.json"));;
rows := artifactData.rows;;
piList := [];;
for idx in [0..30] do
  key := rows[idx+1][2];;
  pi := key[3];;
  Add(piList, PermList(List(pi,Int)));;
od;
H := Group(piList);;
Print("|H| (from first 31 rows' pi) = ", Size(H), "\n");
Print("|S|=",Size(S),"\n");
## try to find conjugator tau with tau^-1 H tau = S (or G)
tau := RepresentativeAction(SymmetricGroup(9), H, S);;
Print("conjugator H->S found : ", tau <> fail, "\n");
if tau <> fail then Print("tau = ", tau, "\n"); fi;
tau2 := RepresentativeAction(SymmetricGroup(9), H, G);;
Print("conjugator H->G found : ", tau2 <> fail, "\n");
Print("DONE\n");
QUIT;
