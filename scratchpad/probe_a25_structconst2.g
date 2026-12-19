ct := CharacterTable("Symmetric",25);;
ords := OrdersClassRepresentatives(ct);;
sizes := SizesConjugacyClasses(ct);;
# find class indices matching our partitions via CycleStructurePerm-style check
# use ClassParameters if available
cp := ClassParameters(ct);;
Print("sample cp[1]=", cp[1], "\n");
FindClassByPartition := function(ct, part)
  local cp, i, n;
  cp := ClassParameters(ct);
  n := Sum(part);
  for i in [1..Length(cp)] do
    if SortedList(cp[i][2]) = SortedList(part) then
      return i;
    fi;
  od;
  return fail;
end;;

idxA := FindClassByPartition(ct, [1,2,2,2,2,2,2,2,2,2,2,2,2]);;   # 2^12 1
idxB := FindClassByPartition(ct, [1,3,3,3,3,3,3,3,3]);;           # 3^8 1
idxU := FindClassByPartition(ct, [2,2,2,2,17]);;                  # (17,2,2,2,2)
Print("idxA=", idxA, " idxB=", idxB, " idxU=", idxU, "\n");
Print("sizeA=", sizes[idxA], " sizeB=", sizes[idxB], " sizeU=", sizes[idxU], "\n");

# a_{B,U,A}: pairs (b,u0) with b in B, u0 in U, b*u0 = fixed elt of A
c_BUA := ClassMultiplicationCoefficient(ct, idxB, idxU, idxA);;
Print("ClassMultiplicationCoefficient(B,U,A)=", c_BUA, "\n");

M := c_BUA * sizes[idxA] / sizes[idxU];;
Print("M (= #{b in B : b*u0 in A} for FIXED u0) = ", M, "\n");
QUIT;
