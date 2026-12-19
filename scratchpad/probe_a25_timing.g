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

t0 := Runtime();;
for i in [1..200000] do
  a1 := a0 ^ Random(S25);
  b1 := a1 * uinv;
  ok := (b1*b1*b1 = id);
od;
t1 := Runtime();;
Print("200000 iters took ", t1-t0, " ms\n");
QUIT;
