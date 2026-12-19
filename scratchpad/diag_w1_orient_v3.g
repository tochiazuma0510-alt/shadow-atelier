Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
g9rec := MakeGn(9);;
G9 := g9rec.G;;  x9 := g9rec.x;;  y9 := g9rec.y;;  r9 := g9rec.r;;  s9 := g9rec.s;;

DeltaOf := function(elt)
  local i, out, blk, ae;
  out := [];;
  for i in [1,2,3] do
    blk := compOfFix(elt, i, 9);;
    ae := DnElemToAE(blk, r9, s9, 9);;
    Add(out, ae);;
  od;
  return out;;
end;;
LetterToGen9 := function(l)
  if l = 1 then return x9;
  elif l = -1 then return x9^-1;
  elif l = 2 then return y9;
  elif l = -2 then return y9^-1;
  else Error("bad letter"); fi;
end;;

rows := rec(
  r10 := rec(word:=[1,1,-2,1,1,2,-1,2,-1,-1,-2,-1,2,2,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1], delta:=[[1,0],[8,0],[0,0]]),
  r11 := rec(word:=[1,-2,1,1,2,-1,-2,-2,1,1,2,-1,-1,2,-1,-1,2,2,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1], delta:=[[1,0],[8,0],[0,0]]),
  r19 := rec(word:=[-2,1,-2,-2,-1,-2,1,-2,-2,-1,-2,-2,-2,-2,1,1], delta:=[[2,0],[7,0],[0,0]]),
  r20 := rec(word:=[-2,-1,-1,2,-1,2,2,1], delta:=[[2,0],[7,0],[0,0]]),
  r28 := rec(word:=[1,1,1,-2,1,1,2,-1,2,-1,-1,-2,-1,-1,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1], delta:=[[3,0],[6,0],[0,0]]),
  r46 := rec(word:=[1,1,2,1,-2,-1,-1,2,-1,-2,1,1,-2,1,1,2,-1,2,-1,-1,-2,-1,2,2,2,2,-1,-1,-1,-1], delta:=[[5,0],[4,0],[0,0]])
);;

for nm in RecNames(rows) do
  gens := List(rows.(nm).word, LetterToGen9);;
  natElt := Product(gens);;
  paperElt := AbstractProd(gens);;
  same := (natElt = paperElt);;
  dN := DeltaOf(natElt);;  dP := DeltaOf(paperElt);;
  mN := (dN = rows.(nm).delta);;  mP := (dP = rows.(nm).delta);;
  Print(nm, ": natElt=paperElt? ", same, "  deltaMatch(natural)=", mN, "  deltaMatch(paper)=", mP,
        "  dN=", dN, " dP=", dP, "\n");
od;
QUIT;
