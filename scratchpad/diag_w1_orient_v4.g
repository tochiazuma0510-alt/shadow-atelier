Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;

LetterToGenS4 := function(l)
  if l = 1 then return Xperm_S4;
  elif l = -1 then return Xperm_S4^-1;
  elif l = 2 then return Yperm_S4;
  elif l = -2 then return Yperm_S4^-1;
  else Error("bad letter"); fi;
end;;

## rows with NONTRIVIAL pi (from node dump): index -> [word, pi_list_stored]
rows := rec(
  r1  := rec(word:=[-2,1,-2,-2,-1,-2,-2,-1,-1,2,-1,-1,-2,-2,1,-2,-2,-1], pi:=[1,5,3,9,7,2,4,6,8]),
  r2  := rec(word:=[2,-1,-1,-2,-1,-1,2,1,2,2,-1,2], pi:=[2,3,4,7,5,6,8,9,1]),
  r10 := rec(word:=[1,1,-2,1,1,2,-1,2,-1,-1,-2,-1,2,2,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1], pi:=[1,5,3,9,7,2,4,6,8]),
  r11 := rec(word:=[1,-2,1,1,2,-1,-2,-2,1,1,2,-1,-1,2,-1,-1,2,2,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1], pi:=[2,3,4,7,5,6,8,9,1])
);;

for nm in RecNames(rows) do
  gens := List(rows.(nm).word, LetterToGenS4);;
  natElt := Product(gens);;
  paperElt := AbstractProd(gens);;
  storedPerm := PermList(rows.(nm).pi);;
  Print(nm, ": natElt=paperElt(as S4 perms)? ", natElt=paperElt, "\n");
  Print(nm, ":   natElt    = ", natElt, "\n");
  Print(nm, ":   paperElt  = ", paperElt, "\n");
  Print(nm, ":   stored pi = ", storedPerm, "\n");
  Print(nm, ":   natElt = storedPerm? ", natElt=storedPerm, "   paperElt = storedPerm? ", paperElt=storedPerm, "\n");
od;
QUIT;
