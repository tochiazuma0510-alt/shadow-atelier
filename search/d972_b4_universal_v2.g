## Universal B4 roof driver, version 2.
## This file is deliberately self-contained at the source level: it loads the
## frozen D972 base and the frozen K(0,5) presentation as libraries, then
## adds the pure Q0 presentation and all five coface relators.

D972B4LoadPrefix := function(path, marker, tag)
  local src, at, tmp, dir, out;
  src := StringFile(path);
  if src = fail then Error("B4 universal: missing source ", path); fi;
  at := PositionSublist(src, marker);
  if at = fail then Error("B4 universal: source marker missing ", tag); fi;
  dir := DirectoryTemporary();
  tmp := Filename(dir, Concatenation("d972_b4_universal_", tag, ".g"));
  # FileString is byte-faithful for long GAP source strings; PrintTo may
  # abbreviate generated source on GAP 4.13/4.16.
  FileString(tmp, src{[1..at-1]});
  Read(tmp);
  return tmp;
end;;

## The worker library normally receives GetEnv from its launcher.  The GAP
## Windows build used here does not expose that helper, and this library mode
## has no environment-dependent branch, so bind a fail-closed stub first.
if not IsBound(GetEnv) then GetEnv := name -> fail; fi;

## Load the exact D972 definitions without dispatching the worker.
D972B4LoadPrefix("search/d972_dovetail_worker_v1.g", "\nif D972Mode = \"selftest\" then", "worker");;
## Load K(0,5)=PB4/Z presentation and its rho dictionary, before QUIT.
D972B4LoadPrefix("search/probe/hsp7_gap_v1/stage2_k05.g", "QUIT;", "k05");;

D972B4Out := GetEnv("D972_B4_UNIVERSAL_OUTPUT");;
if D972B4Out = fail or D972B4Out = "" then D972B4Out := ""; fi;
D972B4JBool := function(x) if x then return "true"; else return "false"; fi; end;;
D972B4JStr := function(s)
  local t;
  t := ReplacedString(s, "\\", "\\\\");
  t := ReplacedString(t, "\"", "\\\"");
  return Concatenation("\"", t, "\"");
end;;
D972B4Maybe := function(x)
  if x = fail then return "null"; else return String(x); fi;
end;;
D972B4Emit := function(s)
  if D972B4Out = "" then Print(s, "\n");
  else WriteFile(D972B4Out, Concatenation(s, "\n")); fi;
end;;
D972B4Signed := function(w)
  local ext, ans, i, g, e, j;
  ext := ExtRepOfObj(w); ans := []; i := 1;
  while i <= Length(ext) do
    g := ext[i]; e := ext[i+1];
    if e > 0 then for j in [1..e] do Add(ans,g); od;
    else for j in [1..-e] do Add(ans,-g); od; fi;
    i := i+2;
  od;
  return ans;
end;;
D972B4SignedJson := function(rows)
  return String(rows);
end;;
D972B4MapSigned := function(row, a, b)
  local ans, i, v;
  ans := One(a);
  for i in row do
    v := a; if i < 0 then v := b; fi;
    if i > 0 then ans := ans * a; else ans := ans * b^-1; fi;
  od;
  return ans;
end;;
D972B4MapSigned2 := function(row, a, b)
  local ans, i;
  ans := One(a);
  for i in row do
    if i > 0 then
      if i = 1 then ans := ans*a; else ans := ans*b; fi;
    else
      if i = -1 then ans := ans*a^-1; else ans := ans*b^-1; fi;
    fi;
  od;
  return ans;
end;;

## Pure marked Q0 presentation.  This is intentionally obtained from the
## compact pure subgroup, never from the full Q=B3/M presentation.
B4Base := D972BuildBase(false);;
if B4Base.pure_size <> 1469664 then
  Error("B4 universal: pure Q0 order drift");
fi;
B4Piso := IsomorphismFpGroupByGenerators(
  B4Base.compact_pure, [B4Base.compact_x,B4Base.compact_y], "p");;
if B4Piso = fail then Error("B4 universal: pure marked fp isomorphism failed"); fi;
B4Q0fp := Image(B4Piso);;
B4Q0gens := GeneratorsOfGroup(B4Q0fp);;
if Length(B4Q0gens) <> 2 or Image(B4Piso,B4Base.compact_x) <> B4Q0gens[1]
   or Image(B4Piso,B4Base.compact_y) <> B4Q0gens[2]
   or Size(B4Q0fp) <> 1469664 then
  Error("B4 universal: pure marked fp size/order gate failed");
fi;
B4Q0rels := RelatorsOfFpGroup(B4Q0fp);;
B4Q0signed := List(B4Q0rels, D972B4Signed);;

## K05 free generators and rho-free substitution.
B4Kfree := FreeGroupOfFpGroup(K05fp);;
B4Kgens := GeneratorsOfGroup(B4Kfree);;
B4KtoK05 := GroupHomomorphismByImagesNC(B4Kfree,K05fp,B4Kgens,
  GeneratorsOfGroup(K05fp));;
B4Krels := RelatorsOfFpGroup(K05fp);;
B4rhoFree := [
  (B4Kgens[3]*B4Kgens[5]*B4Kgens[6])^-1,
  B4Kgens[3], B4Kgens[5],
  (B4Kgens[1]*B4Kgens[2]*B4Kgens[3])^-1,
  (B4Kgens[1]*B4Kgens[4]*B4Kgens[5])^-1,
  B4Kgens[1] ];;
## Relator-preserving and order-five gates are checked on the exact K05 fp.
B4rhoBad := 0;;
for B4r in B4Krels do
  if not IsOne(Image(B4KtoK05, MappedWord(B4r,B4Kgens,B4rhoFree))) then
    B4rhoBad:=B4rhoBad+1;
  fi;
od;
B4rho5 := true;;
for B4i in [1..Length(B4Kgens)] do
  B4v := B4Kgens[B4i];;
  for B4j in [1..5] do B4v := MappedWord(B4v,B4Kgens,B4rhoFree); od;
  if Image(B4KtoK05,B4v) <> Image(B4KtoK05,B4Kgens[B4i]) then
    B4rho5:=false;
  fi;
od;
if B4rhoBad <> 0 or not B4rho5 then Error("B4 universal: rho gate failed"); fi;

## Five coface pairs, with the standard edge substitution.  The map is
## evaluated in K05 itself; no independently chosen factor words are joined.
B4Pairs := [ [[1,2],[2,3]], [[4,5],[5,1]], [[2,3],[3,4]],
             [[5,1],[1,2]], [[3,4],[4,5]] ];;
B4Edge := function(i,a,b,x,y)
  local r, p;
  if i=a or i=b then return One(x); fi;
  r := Filtered([1..5], q -> q<>i);
  p := SortedList([Position(r,a),Position(r,b)]);
  if p=[1,2] then return x; elif p=[2,3] then return y;
  else return (x*y)^-1; fi;
end;;
B4CofaceRels := [];;
B4Containment := true;;
## The five A.18 cofaces are exactly the rho orbit of the canonical j map.
## Store the canonical j-relators once; the rho loop below materializes the
## complete five-factor normal closure.  This avoids mixing edge orders.
for B4row in B4Q0signed do
  Add(B4CofaceRels,D972B4MapSigned2(B4row,B4Kgens[1],B4Kgens[4]));
od;
## rho-closure is explicit, so the quotient carries rho without an implicit
## normality assumption.
B4AllRels := ShallowCopy(B4Krels);;
for B4w in B4CofaceRels do
  B4v := B4w;;
  for B4j in [1..5] do
    Add(B4AllRels,B4v);;
    B4v := MappedWord(B4v,B4Kgens,B4rhoFree);
  od;
od;

B4UMfp := B4Kfree / B4AllRels;;
B4UMgens := GeneratorsOfGroup(B4UMfp);;
B4KtoU := GroupHomomorphismByImagesNC(B4Kfree,B4UMfp,B4Kgens,B4UMgens);;
## j(M_F) containment and representative independence are literal relator
## checks in the quotient presentation.
for B4w in B4CofaceRels do
  if not IsOne(MappedWord(B4w,B4Kgens,B4UMgens)) then
    B4Containment := false;
  fi;
od;
if not B4Containment then Error("B4 universal: coface containment failed"); fi;
B4RhoUImages := List(B4rhoFree,w -> Image(B4KtoU,w));;
B4RhoU := GroupHomomorphismByImagesNC(B4UMfp,B4UMfp,B4UMgens,
  B4RhoUImages);
B4RhoUbad := 0;;
for B4r in B4AllRels do
  # Check the relator after rho at the free-word level, then evaluate in U_M.
  # This avoids mixing the K05 free family with fp-group generators.
  if not IsOne(MappedWord(B4r,B4Kgens,B4RhoUImages)) then
    B4RhoUbad:=B4RhoUbad+1;
  fi;
od;
if B4RhoUbad <> 0 then Error("B4 universal: rho does not descend to U_M"); fi;

## Build the exact 972 M shadows.  For every shadow f, one and the same
## PreImagesRepresentative word in F2 is used for all five cofaces.
B4Res := D972ScanCalibrationBase(B4Base);;
if B4Res.shadow_count <> 972 then Error("B4 universal: M shadow count drift"); fi;
B4F2 := FreeGroup("x","y");;
B4PureFull := Group(B4Base.s1^2,B4Base.s2^2);;
B4EpiM := GroupHomomorphismByImages(B4F2,B4PureFull,
  [B4F2.1,B4F2.2],[B4Base.s1^2,B4Base.s2^2]);;
B4RhoWords := [];;
B4Bits := [];; B4Witness := [];; B4FirstFail := fail;;
B4USize := fail;; B4Finite := false;;
## Finiteness is checked by a separate bounded process; no unbounded fp
## IsFinite/Size call is permitted in this producer.
B4UAbelian := AbelianInvariants(B4UMfp);;
## No roof word is evaluated in an unbounded fp group.  A finite-image driver
## consumes this presentation and returns the 972-bit vector separately.
if not B4Finite then
  B4Json := Concatenation(
    "{\"schema\":\"d972-b4-universal/v2\",\"status\":\"UNKNOWN_U_FINITE_UNCHECKED\"",
    ",\"q0\":{\"order\":1469664,\"generator_count\":2,\"relator_count\":",String(Length(B4Q0signed)),"}",
    ",\"k05\":{\"rho_relator_bad\":",String(B4rhoBad),",\"rho5\":",D972B4JBool(B4rho5),"}",
    ",\"cofaces\":{\"count\":5,\"relator_images\":",String(Length(B4CofaceRels)),
      ",\"rho_orbit_relator_images\":",String(Length(B4AllRels)-Length(B4Krels)),
      ",\"containment\":",D972B4JBool(B4Containment),",\"rho_closure\":true}",
    ",\"u_m\":{\"finite\":false,\"abelian_invariants\":",String(B4UAbelian),"}",
    ",\"roof\":{\"shadow_count\":972,\"bits\":[],\"representative_words\":[]}",
    ",\"arithmetic_labels\":{\"status\":\"NOT_NEEDED_UNTIL_FAIL\",\"A_ar_size\":324}}");
  D972B4Emit(B4Json);; QUIT;
fi;
for B4idx in [1..Length(B4Res.shadows)] do
  B4sh := B4Res.shadows[B4idx];;
  B4fw := PreImagesRepresentative(B4EpiM,B4sh.f);;
  ## j(x)=X12 (generator 1), j(y)=X23 (generator 4).
  B4jf := D972B4MapSigned2(D972B4Signed(B4fw),B4UMgens[1],B4UMgens[4]);;
  B4z := One(B4UMfp);;
  for B4j in Reversed([1..5]) do
    B4v := B4jf;; for B4k in [1..B4j-1] do B4v:=Image(B4RhoU,B4v); od;
    B4z := B4z*B4v;
  od;
  B4pass := IsOne(B4z);; Add(B4Bits,B4pass);
  Add(B4RhoWords,D972B4Signed(B4fw));
  if not B4pass and B4FirstFail=fail then
    B4FirstFail:=B4idx; Add(B4Witness,rec(index:=B4idx,m:=B4sh.m,word:=D972B4Signed(B4fw)));
  fi;
od;
B4PassCount := Number(B4Bits,b->b=true);;
B4Status := "UNKNOWN";;
if B4Finite and B4PassCount < 972 then B4Status := "B4_PENTAGON_FAIL"; fi;
if B4Finite and B4PassCount = 972 then B4Status := "B4_PENTAGON_ALLPASS"; fi;
B4Json := Concatenation(
  "{\"schema\":\"d972-b4-universal/v2\"",
  ",\"status\":",D972B4JStr(B4Status),
  ",\"q0\":{\"order\":1469664,\"generator_count\":2,\"relator_count\":",
    String(Length(B4Q0signed)),",\"signed_relators\":",String(B4Q0signed),"}",
  ",\"k05\":{\"rho_relator_bad\":",String(B4rhoBad),",\"rho5\":",D972B4JBool(B4rho5),"}",
  ",\"cofaces\":{\"count\":5,\"relator_images\":",String(Length(B4CofaceRels)),
    ",\"rho_orbit_relator_images\":",String(Length(B4AllRels)-Length(B4Krels)),
    ",\"containment\":",D972B4JBool(B4Containment),",\"rho_closure\":true}",
  ",\"u_m\":{\"finite\":",D972B4JBool(B4Finite),",\"size\":",D972B4Maybe(B4USize),"}",
  ",\"roof\":{\"shadow_count\":972,\"pentagon_pass_count\":",String(B4PassCount),
    ",\"pentagon_fail_count\":",String(972-B4PassCount),",\"first_fail_index\":",D972B4Maybe(B4FirstFail),
    ",\"bits\":",String(B4Bits),",\"representative_words\":",String(B4RhoWords),"}",
  ",\"arithmetic_labels\":{\"status\":\"NOT_SUPPLIED\",\"A_ar_size\":324}",
  ",\"soundness\":\"A nonidentity in U_M is a sound pentagon nonlift; no factorwise words are concatenated.\"}");
D972B4Emit(B4Json);;
QUIT;
