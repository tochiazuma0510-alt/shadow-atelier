out := "C:/Users/81905/Desktop/shadow-atelier/scratchpad/pilot2_ben6_f2_subgroups_out.txt";;
PrintTo(out, "");
N := TransitiveGroup(9,32);;          # PGammaL(2,8) in its degree-9 action
G := TransitiveGroup(9,27);;
AppendTo(out, "N order ", Size(N), "  G order ", Size(G), "\n");
# realise G as the unique index-3 normal subgroup of N inside the SAME permutation action
S := First(NormalSubgroups(N), H -> Size(H) = 504);;
AppendTo(out, "unique normal 504 inside N: ", S <> fail, "  n normal subgroups: ",
         Length(NormalSubgroups(N)), "\n");
cc := ConjugacyClassesSubgroups(N);;
AppendTo(out, "n conjugacy classes of subgroups of N: ", Length(cc), "\n");
AppendTo(out, "--- transitive (on 9 points) subgroups H of N with H not contained in S ---\n");
for c in cc do
  H := Representative(c);
  if IsTransitive(H, [1..9]) and not IsSubgroup(S, H) then
    AppendTo(out, "  order ", Size(H), "  7 divides order: ", Size(H) mod 7 = 0,
             "  index in N: ", Size(N)/Size(H), "  class size ", Size(c), "\n");
  fi;
od;
AppendTo(out, "--- same, restricted to 7 | |H| ---\n");
for c in cc do
  H := Representative(c);
  if IsTransitive(H, [1..9]) and not IsSubgroup(S, H) and Size(H) mod 7 = 0 then
    AppendTo(out, "  order ", Size(H), "  equals N: ", Size(H) = Size(N), "\n");
  fi;
od;
AppendTo(out, "DONE\n");
QUIT;
