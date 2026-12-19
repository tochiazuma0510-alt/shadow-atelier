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

## sanity: x*y vs y*x (should differ if G9 nonabelian on this pair)
xy := x9*y9;;  yx := y9*x9;;
Print("x9*y9 = y9*x9 ? ", xy=yx, "\n");
Print("delta(x9*y9) = ", DeltaOf(xy), "\n");
Print("delta(y9*x9) = ", DeltaOf(yx), "\n");

## test AbstractProd([x9,y9]) (should = y9*x9 per reversal convention) vs literal x9*y9
Print("AbstractProd([x9,y9]) = y9*x9 ? ", AbstractProd([x9,y9]) = yx, "\n");
Print("AbstractProd([x9,y9]) = x9*y9 ? ", AbstractProd([x9,y9]) = xy, "\n");

## now the actual row63 word: compare full elements (not just delta) between the two orders
row63_word := [1,-2,1,1,2,-1,-2,-2,1,1,2,2,1,1,1,-2,1,1,2,-1,2,2,-1,-1];;
LetterToGen9 := function(l)
  if l = 1 then return x9;
  elif l = -1 then return x9^-1;
  elif l = 2 then return y9;
  elif l = -2 then return y9^-1;
  else Error("bad letter"); fi;
end;;
gens63 := List(row63_word, LetterToGen9);;
natElt := Product(gens63);;
paperElt := AbstractProd(gens63);;
Print("row63: natElt = paperElt (as full G9 elements) ? ", natElt = paperElt, "\n");
Print("row63: natElt = ", natElt, "\n");
Print("row63: paperElt = ", paperElt, "\n");
Print("row63: natElt^-1 = paperElt ? ", natElt^-1 = paperElt, "\n");
QUIT;
