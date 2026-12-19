#############################################################################
## d972_b4_158_a18_identity_v1.g
##
## Minimal semantic-identity lane for the marked B4 6/158 presentation.
##
## This script loads only the stage-2 K(0,5) presentation prefix and the
## canonical 158-row JSON. It does not load the finite worker, the 972 scan,
## or any calibration lane. It compares the five literal A.18 coface maps
## with the five current-rho tail blocks in the actual K05 quotient.
##
## The output is local K05 evidence only. It is never a B4 A/B, cofinality,
## Ihara, or free-F6 van-Kampen certificate. Exact equality in K05 is
## recorded separately from syntactic equality in F6.
##
## Environment variables (ordinary GAP globals are accepted too):
##   D972_A18_INPUT       canonical 6/158 JSON
##   D972_A18_STAGE2      stage2_k05.g
##   D972_A18_OUTPUT      receipt JSON
##   D972_A18_SELFTEST    1: no GAP construction, tiny word smoke only
#############################################################################

if not IsBound(GetEnv) then GetEnv := name -> fail; fi;

D972A18Get := function(name, fallback)
  local x;
  if IsBoundGlobal(name) then
    x:=ValueGlobal(name);;
  else
    x:=GetEnv(name);;
  fi;
  if x=fail or x="" then return fallback; fi;
  return x;
end;;

D972A18Input := D972A18Get("D972_A18_INPUT",
  "search/certs/d972_b4_p2_magnus_input_v2_20260816.json");;
D972A18Stage2 := D972A18Get("D972_A18_STAGE2",
  "search/probe/hsp7_gap_v1/stage2_k05.g");;
D972A18Output := D972A18Get("D972_A18_OUTPUT",
  "ci/out/d972_b4_158_a18_identity_v1.json");;
D972A18Self := D972A18Get("D972_A18_SELFTEST","");;

D972A18SourceSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972A18Stage2Sha :=
  "b2522f7d701525dc81c408d2b37b9fe693f017a11eeafb9333131de8c361daf5";;
D972A18RelatorSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972A18Rho := [ [-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1] ];;
D972A18LegacyRho := [ [-3,-5,-6],[3],[5],[-1,-2,-3],[-1,-4,-5],[1] ];;

D972A18Join := function(xs, sep)
  local out, i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  return out;
end;;

## Deterministic JSON is used only for receipt bytes and digest fields.
D972A18Json := function(x)
  local names, parts, i, key, t;
  if x=fail then return "null"; fi;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsString(x) then
    t:=ReplacedString(x,"\\","\\\\");;
    t:=ReplacedString(t,"\"","\\\"");;
    t:=ReplacedString(t,"\n","\\n");;
    t:=ReplacedString(t,"\r","\\r");;
    return Concatenation("\"",t,"\"");
  fi;
  if IsList(x) then
    parts:=List([1..Length(x)],i->D972A18Json(x[i]));;
    return Concatenation("[",D972A18Join(parts,","),"]");
  fi;
  if IsRecord(x) then
    names:=SortedList(RecNames(x)); parts:=[];
    for key in names do
      Add(parts,Concatenation(D972A18Json(key),":",D972A18Json(x.(key))));
    od;
    return Concatenation("{",D972A18Join(parts,","),"}");
  fi;
  Error("A18 JSON type drift");
end;;

D972A18Write := function(path, text)
  WriteFile(path,Concatenation(text,"\n"));
end;;

D972A18Reduce := function(w)
  local out, x;
  out:=[];
  for x in w do
    if x=0 then Error("A18 zero in signed word"); fi;
    if Length(out)>0 and out[Length(out)]=-x then
      Remove(out,Length(out));
    else
      Add(out,x);
    fi;
  od;
  return out;
end;;

D972A18Inverse := function(w)
  return List(Reversed(w),x->-x);
end;;

D972A18RhoWord := function(w)
  local out, x, image;
  out:=[];
  for x in w do
    if x=0 or AbsInt(x)>6 then Error("A18 rho alphabet drift"); fi;
    image:=D972A18Rho[AbsInt(x)];
    if x<0 then Append(out,D972A18Inverse(image));
    else Append(out,image); fi;
  od;
  return D972A18Reduce(out);
end;;

D972A18Eval := function(w, images)
  local out, x;
  out:=One(images[1]);
  for x in w do
    if x=0 or AbsInt(x)>Length(images) then
      Error("A18 evaluation alphabet drift");
    fi;
    if x>0 then out:=out*images[x];
    else out:=out*images[-x]^-1; fi;
  od;
  return out;
end;;

D972A18Substitute := function(w, a, b)
  local out, x, image;
  out:=[];
  for x in w do
    if AbsInt(x)=1 then image:=a;
    elif AbsInt(x)=4 then image:=b;
    else Error("A18 F2 seed alphabet drift"); fi;
    if x<0 then Append(out,D972A18Inverse(image));
    else Append(out,image); fi;
  od;
  return D972A18Reduce(out);
end;;

D972A18LoadPrefix := function(path)
  local src, at, tmp, marker;
  src:=StringFile(path);
  if src=fail then Error("A18 missing stage2 source ",path); fi;
  marker:=Concatenation("QU","IT;");
  at:=PositionSublist(src,marker);
  if at=fail then Error("A18 stage2 end-marker drift"); fi;
  tmp:=Filename(DirectoryTemporary(),"d972_a18_stage2_prefix.g");;
  FileString(tmp,src{[1..at-1]});
  Read(tmp);
  return src;
end;;

if D972A18Self="1" or D972A18Self=true or D972A18Self=1 then
  if D972A18RhoWord([1])<>[-6,-5,-3] or
     D972A18RhoWord([-1])<>[3,5,6] or
     D972A18Substitute([1,-1],[1],[4])<>[] then
    Error("A18 tiny word selftest failed");
  fi;
  Print("D972_B4_158_A18_IDENTITY_GAP_SELFTEST_PASS\n");
else

if LoadPackage("json")<>true then Error("A18 JSON package unavailable"); fi;
D972A18Source := StringFile(D972A18Input);
D972A18StageSource := StringFile(D972A18Stage2);
if D972A18Source=fail or HexSHA256(D972A18Source)<>D972A18SourceSha then
  Error("A18 canonical source SHA drift");
fi;
if D972A18StageSource=fail or HexSHA256(D972A18StageSource)<>D972A18Stage2Sha then
  Error("A18 stage2 source SHA drift");
fi;
D972A18InputObj:=JsonStringToGap(D972A18Source);
if D972A18InputObj=fail or D972A18InputObj.schema<>"d972-b4-p2-magnus-input/v2" or
   D972A18InputObj.relator_count<>158 or Length(D972A18InputObj.all_relators)<>158 then
  Error("A18 canonical schema/count drift");
fi;
if D972A18InputObj.rho_words<>D972A18Rho or
   D972A18InputObj.rho_words_source<>"universal_v2_canonical" then
  Error("A18 current rho metadata drift or legacy rho accepted");
fi;
D972A18Relators:=List(D972A18InputObj.all_relators,ShallowCopy);
if HexSHA256(D972A18Json(D972A18Relators))<>D972A18RelatorSha or
   D972A18InputObj.all_relators_sha256<>D972A18RelatorSha then
  Error("A18 relator digest drift");
fi;

## This is the only GAP source loaded: stage2 before its final end marker.
D972A18LoadPrefix(D972A18Stage2);
if not IsBound(K05fp) or not IsBound(kX12) or not IsBound(rhoImages) or
   not IsBound(relsK) then
  Error("A18 stage2 prefix did not expose K05 objects");
fi;
D972A18KImages:=[kX12,kX13,kX14,kX23,kX24,kX34];

## Check the stage2 marked rho against the source-derived current rho.
D972A18RhoSourceOK:=true;
for D972A18I in [1..6] do
  if rhoImages[D972A18I]<>D972A18Eval(D972A18Rho[D972A18I],D972A18KImages) then
    D972A18RhoSourceOK:=false;
  fi;
od;
D972A18Rho5Rows:=[]; D972A18Rho5:=true;
for D972A18I in [1..6] do
  D972A18V:=[D972A18I];
  for D972A18J in [1..5] do D972A18V:=D972A18RhoWord(D972A18V); od;
  D972A18OK:=D972A18Eval(D972A18V,D972A18KImages)=D972A18KImages[D972A18I];
  if not D972A18OK then D972A18Rho5:=false; fi;
  Add(D972A18Rho5Rows,rec(generator_index:=D972A18I,
    word_after_five:=D972A18V,identity_after_five:=D972A18OK));
od;
D972A18RhoNonidentity:=false;
for D972A18I in [1..6] do
  if rhoImages[D972A18I]<>D972A18KImages[D972A18I] then
    D972A18RhoNonidentity:=true;
  fi;
od;

## Prefix rows are the K05 18-row presentation anchor.
D972A18PrefixRows:=D972A18Relators{[1..18]};
D972A18PrefixBad:=[];
for D972A18I in [1..18] do
  if not IsOne(D972A18Eval(D972A18PrefixRows[D972A18I],D972A18KImages)) then
    Add(D972A18PrefixBad,D972A18I);
  fi;
od;

## Current 28x5 tail, checked as literal free F6 words.
D972A18Blocks:=[]; D972A18TailMatches:=[];
for D972A18P in [0..4] do
  D972A18Block:=D972A18Relators{[19+28*D972A18P..46+28*D972A18P]};
  Add(D972A18Blocks,D972A18Block);
  if D972A18P=0 then Add(D972A18TailMatches,true);
  else
    D972A18Expected:=List(D972A18Blocks[D972A18P],D972A18RhoWord);
    Add(D972A18TailMatches,D972A18Block=D972A18Expected);
  fi;
od;
D972A18TailOK:=ForAll(D972A18TailMatches,x->x=true);

## Literal A.18 maps from the paper's five raw coface substitutions.
D972A18Maps:=[
  rec(name:="123", f6_substitution:=[[1],[4]]),
  rec(name:="234", f6_substitution:=[[4],[6]]),
  rec(name:="12,3,4", f6_substitution:=[[2,4],[6]]),
  rec(name:="1,23,4", f6_substitution:=[[1,2],[5,6]]),
  rec(name:="1,2,34", f6_substitution:=[[1],[4,5]]) ];
D972A18Replay:=[]; D972A18Exact:=true;
for D972A18Map in D972A18Maps do
  D972A18Rows:=List(D972A18Relators{[19..46]},
    w->D972A18Substitute(w,D972A18Map.f6_substitution[1],
      D972A18Map.f6_substitution[2]));
  D972A18Matrix:=[]; D972A18Hits:=[];
  for D972A18P in [1..5] do
    D972A18SameRows:=[];
    for D972A18I in [1..28] do
      Add(D972A18SameRows,
        D972A18Eval(D972A18Rows[D972A18I],D972A18KImages)=
        D972A18Eval(D972A18Blocks[D972A18P][D972A18I],D972A18KImages));
    od;
    Add(D972A18Matrix,D972A18SameRows);
    if ForAll(D972A18SameRows,x->x=true) then Add(D972A18Hits,D972A18P-1); fi;
  od;
  if Length(D972A18Hits)<>1 then D972A18Exact:=false; fi;
  Add(D972A18Replay,rec(name:=D972A18Map.name,
    f6_substitution:=D972A18Map.f6_substitution,
    candidate_rows:=D972A18Rows,block_indices:=D972A18Hits,
    equal_matrix:=D972A18Matrix,
    group_equal_rows:=List([1..28],i->Length(D972A18Hits)=1),
    raw_free_equal_block:=List([1..5],p->D972A18Rows=D972A18Blocks[p])));
od;
D972A18HitList:=List(D972A18Replay,x->x.block_indices);
D972A18Bijection:=D972A18Exact and
  Set(Concatenation(D972A18HitList))=[0,1,2,3,4];
D972A18GroupConclusion:="UNKNOWN_UNTIL_EXACT_K05_REPLAY";
if D972A18Exact and D972A18Bijection then
  D972A18GroupConclusion:="EQUAL_IN_K05_BY_EXACT_GROUP_REPLAY";
fi;
D972A18Status:="UNKNOWN_A18_K05_GROUP_REPLAY";
if D972A18RhoSourceOK and D972A18Rho5 and D972A18RhoNonidentity and
   Length(D972A18PrefixBad)=0 and D972A18TailOK and
   D972A18Exact and D972A18Bijection then
  D972A18Status:="LOCAL_K05_A18_GROUP_REPLAY_CROSSCHECKED";
fi;

D972A18Receipt:=rec(
  schema:="d972-b4-158-a18-identity/v1",
  status:=D972A18Status, terminal_claim:=false,
  scope:="K05_quotient_only",
  source:=rec(path:=D972A18Input,sha256:=HexSHA256(D972A18Source),
    relator_count:=158,relator_sha256:=D972A18RelatorSha,
    labels:=["X12","X13","X14","X23","X24","X34"],
    current_rho:=D972A18Rho,legacy_rho_rejected:=true,
    prefix_rows:=D972A18PrefixRows,tail_blocks:=D972A18Blocks,
    tail_block_match:=D972A18TailMatches),
  stage2:=rec(path:=D972A18Stage2,sha256:=HexSHA256(D972A18StageSource),
    marked_generator_order:=["X12","X13","X14","X23","X24","X34"],
    rho_source_replay:=D972A18RhoSourceOK,rho5:=D972A18Rho5,
    rho_nonidentity:=D972A18RhoNonidentity,rho5_rows:=D972A18Rho5Rows),
  k05:=rec(prefix_rows:=D972A18PrefixRows,
    prefix_bad:=D972A18PrefixBad,group_internal_replay:=true),
  a18:=rec(maps:=D972A18Replay,block_order:=[0,1,2,3,4],
    block_indices:=D972A18HitList,block_bijection:=D972A18Bijection,
    exact_group_replay:=D972A18Exact),
  normal_closure:=rec(
    conclusion:=D972A18GroupConclusion,
    quotient:="F6_mod_normal_closure_of_K05_prefix",
    raw_presentation:="prefix_18_plus_five_literal_A18_28_blocks",
    mutual_inclusion_in_F6_certificate:="MISSING",
    note:="K05 equality is not a free-F6 van-Kampen certificate"),
  b4_core:=rec(status:="NOT_ESTABLISHED",
    note:="A18 K05 equality does not prove PB4/B4/S4 core normality"));
D972A18Text:=D972A18Json(D972A18Receipt);
D972A18Write(D972A18Output,D972A18Text);
Print("D972_B4_158_A18_IDENTITY_RECEIPT status=",D972A18Status,
  " output=",D972A18Output,"\n");
fi;
