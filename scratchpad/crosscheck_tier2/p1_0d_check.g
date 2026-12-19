SizeScreen([4096, 0]);;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;

BuildPnFull := function(n)
  local r, s, tr, a1, a2, a3, q1, q2, X, Y, Gfull;
  r := PermList(Concatenation([2..n], [1]));
  s := PermList(List([1..n], j -> ((n - (j-1)) mod n) + 1));
  tr := function(p, i)
    local l, j;
    l := List([1..3*n], k -> k);
    for j in [1..n] do l[j + (i-1)*n] := (j^p) + (i-1)*n; od;
    return PermList(l);
  end;
  a1 := tr(r,1);;  a2 := tr(r,2);;  a3 := tr(r,3);;
  q1 := tr(s,2)*tr(s,3);;  q2 := tr(s,1)*tr(s,3);;
  X := AbstractProd([a1,q1]);;  Y := AbstractProd([a1,a2,a3,q2]);;
  Gfull := Group(a1,a2,a3,q1,q2);;
  return rec(n:=n, a1:=a1, a2:=a2, a3:=a3, q1:=q1, q2:=q2, X:=X, Y:=Y, G:=Gfull);;
end;;

P9 := BuildPnFull(9);;
H9fun := Group(P9.a2, P9.a1*P9.a3, P9.q2);;
D := Size(P9.G)/Size(H9fun);;
phiAction9 := FactorCosetAction(P9.G, H9fun);;
Ximg9 := Image(phiAction9, P9.X);;
Yimg9 := Image(phiAction9, P9.Y);;
Zimg9 := (Ximg9*Yimg9)^-1;;
monG := Group(Ximg9, Yimg9);;

blocks := AllBlocks(monG);;
rep3 := First(blocks, b -> Length(b) = 3);;

InducedPerm := function(perm, blockSystem)
  local nBlocks, blockOfPoint, pt, idx, images, i, imgPt, imgBlockIdx;
  nBlocks := Length(blockSystem);;
  blockOfPoint := [];;
  for idx in [1..nBlocks] do
    for pt in blockSystem[idx] do blockOfPoint[pt] := idx; od;
  od;
  images := [];;
  for i in [1..nBlocks] do
    imgPt := blockSystem[i][1]^perm;;
    imgBlockIdx := blockOfPoint[imgPt];;
    images[i] := imgBlockIdx;;
  od;
  return PermList(images);;
end;;

blockSystem3 := Orbit(monG, rep3, OnSets);;
qX := InducedPerm(Ximg9, blockSystem3);;
qY := InducedPerm(Yimg9, blockSystem3);;
qZ := InducedPerm(Zimg9, blockSystem3);;

quotG := Group(qX, qY);;
Print("degree-6 quotient monodromy group order = ", Size(quotG), " (expect 36)\n");

qblocks := AllBlocks(quotG);;
Print("AllBlocks(quotG) = ", qblocks, "\n");
qBlockSizes := List(qblocks, b -> Length(b));;
Print("block sizes on quotient = ", qBlockSizes, " (expect a size-3 or size-2 nontrivial system, i.e. (3,2) meaning blocks of size 3 forming 2 blocks, or of size 2 forming 3 blocks)\n");

S6 := SymmetricGroup(6);;
cent := Centralizer(S6, quotG);;
Print("centralizer of quotG in S6, order = ", Size(cent), " (expect 1, i.e. trivial deck group)\n");

isTrans := IsTransitive(quotG, [1..6]);;
Print("quotG transitive on 6 points: ", isTrans, "\n");
QUIT;
