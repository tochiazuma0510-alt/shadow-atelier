WacCyc := function(l)
  local i, img, m;
  m := Maximum(l); img := [1..m];
  for i in [1..Length(l)-1] do img[l[i]] := l[i+1]; od;
  img[l[Length(l)]] := l[1];
  return PermList(img);
end;;
WacBlock := function(blocks, len)
  local p, i, base;
  p := (); base := 0;
  for i in [1..blocks] do
    p := p * WacCyc(List([1..len], j -> base+j)); base := base + len;
  od;
  return p;
end;;
N := 25;;
S25 := SymmetricGroup(N);;
uu := (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17)*(18,19)*(20,21)*(22,23)*(24,25);;
uinv := uu^-1;;
a0 := WacBlock(12,2);;
id := ();;

fpcounts := [];;
cube_ok_count := 0;;
for i in [1..2000] do
  a1 := a0 ^ Random(S25);
  b1 := a1 * uinv;
  nfp := Length(Filtered([1..N], z -> z^b1 = z));
  Add(fpcounts, nfp);
  if b1*b1*b1 = id then cube_ok_count := cube_ok_count + 1; fi;
od;
Print("fp histogram: ", Collected(fpcounts), "\n");
Print("cube_ok_count (out of 2000): ", cube_ok_count, "\n");
QUIT;
