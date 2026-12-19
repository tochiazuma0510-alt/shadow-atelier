Read("search/probe/wac_v1/gap_output_prelude.g");;
if LoadPackage("json") <> true then Error("probe: json unavailable"); fi;

q3 := JsonStringToGap(StringFile("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json"));;
q4model := q3.coarse_models.Q4;;
q4perms := List(q4model.marked_permutations, row -> PermList(List(row,Int)));;
Q4 := Group(q4perms);;
Print("PROBE size_Q4=", Size(Q4), "\n");
Print("PROBE degree=", q4model.degree, "\n");

orbs := Orbits(Q4, [1..144]);;
Print("PROBE num_orbits=", Length(orbs), "\n");
for o in orbs do
  Print("PROBE orbit size=", Length(o), " sample=", o{[1..Minimum(5,Length(o))]}, "\n");
od;

for o in orbs do
  st := Stabilizer(Q4, o[1]);;
  ac := Action(Q4, o);;
  Print("PROBE orbit_len=", Length(o), " action_image_size=", Size(ac), "\n");
od;
QUIT;
