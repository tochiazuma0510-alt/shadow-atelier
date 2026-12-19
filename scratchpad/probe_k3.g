BuildPn3 := function(n)
  local r, s, tr, a1, a2, a3, q1, q2, X, Y, Gfull;
  r := PermList(Concatenation([2..n], [1]));;
  s := PermList(List([1..n], j -> ((n - (j-1)) mod n) + 1));;
  tr := function(p, i)
    local l, j;
    l := [1..3*n];;
    for j in [1..n] do l[j + (i-1)*n] := (j^p) + (i-1)*n; od;
    return PermList(l);
  end;;
  a1 := tr(r,1);;  a2 := tr(r,2);;  a3 := tr(r,3);;
  q1 := tr(s,2)*tr(s,3);;  q2 := tr(s,1)*tr(s,3);;
  Gfull := Group(a1,a2,a3,q1,q2);;
  return Gfull;
end;;
G := BuildPn3(3);;
Print("order=", Size(G), "\n");
id := IdGroup(G);;
Print("idgroup=", id, "\n");
QUIT;
