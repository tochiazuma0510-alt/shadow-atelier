Read("search/probe/wac_v1/gap_output_prelude.g");
LoadPackage("kbmag");;

F := FreeGroup("s1","s2","s3");;
s1 := F.1;; s2 := F.2;; s3 := F.3;;
B := F / [ s1*s2*s1*(s2*s1*s2)^-1, s2*s3*s2*(s3*s2*s3)^-1, s1*s3*(s3*s1)^-1 ];;

Print("Attempting KBMAGRewritingSystem...\n");
rws := KBMAGRewritingSystem(B);;
Print("rws built\n");
result := KnuthBendix(rws);;
Print("KNUTHBENDIX_RESULT=", result, "\n");
Print("IsConfluent=", IsConfluent(rws), "\n");

# Test a specific word known to be trivial in B4: the commutator [s1,s3]
# (s1 s3 = s3 s1, i.e. relation 3 itself) should reduce to identity.
w := s1*s3*s1^-1*s3^-1;;
img := ElementOfFpGroup(FamilyObj(One(B)), w);;
Print("Word [s1,s3] equals identity in B: ", img = One(B), "\n");
