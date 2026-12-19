#############################################################################
## d972_b4_a18_semantic_v1.g
##
## Minimal A.18 semantic-identification producer.
## Scope is only:
##   * canonical K(0,5) 18-row prefix and current rho;
##   * canonical 28 seeds and five rho blocks;
##   * the five literal A.18 F6 substitutions;
##   * rowwise replay in the K(0,5) fp presentation.
##
## This file deliberately does not load the worker, finite base, or scan.
## Normal-closure inclusion is reported NOT_RUN_BOUNDED because K(0,5) is an
## infinite fp group.
##
## Controls:
##   D972_B4_A18_INPUT
##   D972_B4_A18_STAGE2
##   D972_B4_A18_OUTPUT
##   D972_B4_A18_SELFTEST (1 = source/word selftest only)
#############################################################################

if LoadPackage("json") <> true then
  Error("A18 semantic: JSON package unavailable");
fi;;

D972A18InputPath := "search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
D972A18Stage2Path := "search/probe/hsp7_gap_v1/stage2_k05.g";;
D972A18OutputPath := "ci/out/d972_b4_a18_semantic_v1.json";;
if IsBound(D972_B4_A18_INPUT) then D972A18InputPath:=D972_B4_A18_INPUT; fi;;
if IsBound(D972_B4_A18_STAGE2) then D972A18Stage2Path:=D972_B4_A18_STAGE2; fi;;
if IsBound(D972_B4_A18_OUTPUT) then D972A18OutputPath:=D972_B4_A18_OUTPUT; fi;;

D972A18ExpectedInputSha :=
  "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
D972A18ExpectedStage2Sha :=
  "b2522f7d701525dc81c408d2b37b9fe693f017a11eeafb9333131de8c361daf5";;
D972A18ExpectedRelatorSha :=
  "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
D972A18Rho := [ [-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1] ];;

D972A18Join := function(xs, sep)
  local out, i;
  if Length(xs)=0 then return ""; fi;
  out:=xs[1];;
  if Length(xs)>1 then
    for i in [2..Length(xs)] do out:=Concatenation(out,sep,xs[i]); od;
  fi;
  return out;
end;;

## JSON is intentionally assembled here rather than trusted from a GAP
## record printer.  Empty lists are checked before strings.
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
    names:=SortedList(RecNames(x));;
    parts:=[];;
    for key in names do
      Add(parts,Concatenation(D972A18Json(key),":",
        D972A18Json(x.(key))));
    od;
    return Concatenation("{",D972A18Join(parts,","),"}");
  fi;
  Error("A18 semantic: JSON type drift");
end;;

D972A18Write := function(path, value)
  WriteFile(path,Concatenation(value,"\n"));
end;;

D972A18Reduce := function(w)
  local out, x;
  out:=[];;
  for x in w do
    if not IsInt(x) or x=0 then Error("A18 semantic: signed word drift"); fi;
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
  out:=[];;
  for x in w do
    if not IsInt(x) or x=0 or AbsInt(x)>6 then
      Error("A18 semantic: rho alphabet drift");
    fi;
    image:=D972A18Rho[AbsInt(x)];;
    if x<0 then Append(out,D972A18Inverse(image));
    else Append(out,image); fi;
  od;
  return D972A18Reduce(out);
end;;

D972A18Eval := function(w, images)
  local out, x;
  if Length(images)<>6 then Error("A18 semantic: K05 image count drift"); fi;
  out:=One(images[1]);;
  for x in w do
    if not IsInt(x) or x=0 or AbsInt(x)>6 then
      Error("A18 semantic: K05 word alphabet drift");
    fi;
    if x>0 then out:=out*images[x];
    else out:=out*images[-x]^-1; fi;
  od;
  return out;
end;;

D972A18SubstituteMarked := function(w, a, b)
  local out, x, image;
  out:=[];;
  for x in w do
    if not IsInt(x) or x=0 or (AbsInt(x)<>1 and AbsInt(x)<>4) then
      Error("A18 semantic: marked F2 word alphabet drift");
    fi;
    if AbsInt(x)=1 then image:=a; else image:=b; fi;
    if x<0 then Append(out,D972A18Inverse(image));
    else Append(out,image); fi;
  od;
  return D972A18Reduce(out);
end;;

D972A18LoadInput := function(path)
  local src, inp, rels, seeds, blocks, p, i, expected, ok;
  src:=StringFile(path);;
  if src=fail then Error("A18 semantic: missing input ",path); fi;
  if HexSHA256(src)<>D972A18ExpectedInputSha then
    Error("A18 semantic: canonical input SHA drift");
  fi;
  inp:=JsonStringToGap(src);;
  if inp=fail or inp.schema<>"d972-b4-p2-magnus-input/v2" then
    Error("A18 semantic: input schema drift");
  fi;
  if inp.relator_count<>158 or Length(inp.all_relators)<>158 or
     Length(inp.rho_words)<>6 then
    Error("A18 semantic: 158/rho count drift");
  fi;
  if inp.rho_words<>D972A18Rho or
     inp.rho_words_source<>"universal_v2_canonical" then
    Error("A18 semantic: current rho drift");
  fi;
  rels:=List(inp.all_relators,ShallowCopy);;
  if HexSHA256(D972A18Json(rels))<>D972A18ExpectedRelatorSha or
     inp.all_relators_sha256<>D972A18ExpectedRelatorSha then
    Error("A18 semantic: relator digest drift");
  fi;
  seeds:=List(rels{[19..46]},ShallowCopy);;
  blocks:=[];;
  for p in [1..5] do
    Add(blocks,List(rels{[19+28*(p-1)..46+28*(p-1)]},ShallowCopy));
  od;
  ok:=true;;
  for p in [1..5] do
    expected:=List(seeds, x->ShallowCopy(x));;
    for i in [1..p-1] do expected:=List(expected,D972A18RhoWord); od;
    if blocks[p]<>expected then ok:=false; fi;
  od;
  if not ok then Error("A18 semantic: 28x5 rho block drift"); fi;
  return rec(source_sha256:=HexSHA256(src),source:=src,input:=inp,
    relators:=rels,seeds:=seeds,blocks:=blocks,rho_words:=D972A18Rho,
    relator_sha256:=D972A18ExpectedRelatorSha,block_match:=true);
end;;

D972A18Maps := [
  rec(name:="123",substitution:=[[1],[4]]),
  rec(name:="234",substitution:=[[4],[6]]),
  rec(name:="12,3,4",substitution:=[[2,4],[6]]),
  rec(name:="1,23,4",substitution:=[[1,2],[5,6]]),
  rec(name:="1,2,34",substitution:=[[1],[4,5]]) ];;

D972A18Self := false;;
if IsBound(D972_B4_A18_SELFTEST) then
  if D972_B4_A18_SELFTEST=true or D972_B4_A18_SELFTEST=1 then
    D972A18Self:=true;
  fi;
fi;;

D972A18Canonical:=D972A18LoadInput(D972A18InputPath);;

if D972A18Self then
  if D972A18RhoWord([1])<>[-6,-5,-3] or
     D972A18RhoWord([-1])<>[3,5,6] or
     D972A18SubstituteMarked([1,-4],[1],[4])<>[1,-4] then
    Error("A18 semantic: word selftest failed");
  fi;
  D972A18SelfReceipt:=rec(
    schema:="d972-b4-a18-semantic/v1",
    status:="A18_SEMANTIC_SELFTEST_PASS",
    terminal_claim:=false,
    final_marker:="D972_B4_A18_SEMANTIC_V1_FINAL",
    input_sha256:=D972A18Canonical.source_sha256,
    relator_sha256:=D972A18Canonical.relator_sha256,
    rho_words:=D972A18Rho,
    seed_count:=28,block_count:=5,k05_relator_count:=18,
    a18_map_count:=Length(D972A18Maps),
    normal_closure_status:="NOT_RUN_BOUNDED");;
  D972A18Write(D972A18OutputPath,D972A18Json(D972A18SelfReceipt));;
  Print("D972_B4_A18_SEMANTIC_V1_FINAL status=A18_SEMANTIC_SELFTEST_PASS output=",
    D972A18OutputPath,"\n");
else
  D972A18Stage2Source:=StringFile(D972A18Stage2Path);;
  if D972A18Stage2Source=fail or
     HexSHA256(D972A18Stage2Source)<>D972A18ExpectedStage2Sha then
    Error("A18 semantic: stage2 source SHA drift");
  fi;
  ## Stop before the stage2 partial-run print.  This avoids importing its
  ## terminal command.
  D972A18Marker:="Print(\"STAGE2_PARTIAL_DONE";;
  D972A18At:=PositionSublist(D972A18Stage2Source,D972A18Marker);;
  if D972A18At=fail or D972A18At<2 then
    Error("A18 semantic: stage2 prefix marker drift");
  fi;
  D972A18Tmp:=Filename(DirectoryTemporary(),"d972_a18_stage2_prefix.g");;
  FileString(D972A18Tmp,D972A18Stage2Source{[1..D972A18At-1]});;
  Read(D972A18Tmp);;
  if not IsBound(K05fp) or not IsBound(kX12) or not IsBound(kX34) then
    Error("A18 semantic: K05 stage2 definitions missing");
  fi;
  D972A18KImages:=[kX12,kX13,kX14,kX23,kX24,kX34];;

  D972A18K05Replay:=[];; D972A18K05Bad:=0;;
  for D972A18I in [1..18] do
    D972A18V:=D972A18Canonical.relators[D972A18I];;
    D972A18Powers:=[];; D972A18All:=true;;
    for D972A18P in [0..4] do
      D972A18OK:=IsOne(D972A18Eval(D972A18V,D972A18KImages));;
      if not D972A18OK then
        D972A18K05Bad:=D972A18K05Bad+1;; D972A18All:=false;
      fi;
      Add(D972A18Powers,rec(power:=D972A18P,identity:=D972A18OK));;
      D972A18V:=D972A18RhoWord(D972A18V);;
    od;
    Add(D972A18K05Replay,rec(relator:=D972A18Canonical.relators[D972A18I],
      power_count:=5,identity_at_all_powers:=D972A18All,
      powers:=D972A18Powers));
  od;;

  D972A18Rho5Rows:=[];; D972A18Rho5:=true;;
  for D972A18I in [1..6] do
    D972A18V:=[D972A18I];;
    for D972A18P in [1..5] do D972A18V:=D972A18RhoWord(D972A18V); od;
    D972A18OK:=D972A18Eval(D972A18V,D972A18KImages)=
      D972A18KImages[D972A18I];;
    if not D972A18OK then D972A18Rho5:=false; fi;
    Add(D972A18Rho5Rows,rec(generator_index:=D972A18I,
      word_after_five:=D972A18V,identity_after_five:=D972A18OK));
  od;;
  if D972A18K05Bad<>0 or not D972A18Rho5 then
    Error("A18 semantic: K05 rho replay gate failed");
  fi;;

  D972A18MapReplay:=[];; D972A18AnyMismatch:=false;;
  for D972A18Map in D972A18Maps do
    D972A18Candidates:=List(D972A18Canonical.seeds,
      x->D972A18SubstituteMarked(x,D972A18Map.substitution[1],
        D972A18Map.substitution[2]));;
    D972A18Comparisons:=[];; D972A18Hits:=[];;
    for D972A18P in [1..5] do
      D972A18FreeRows:=List([1..28],i->
        D972A18Candidates[i]=D972A18Canonical.blocks[D972A18P][i]);;
      D972A18CandidateValues:=List(D972A18Candidates,
        x->D972A18Eval(x,D972A18KImages));;
      D972A18BlockValues:=List(D972A18Canonical.blocks[D972A18P],
        x->D972A18Eval(x,D972A18KImages));;
      D972A18GroupRows:=List([1..28],i->
        D972A18CandidateValues[i]=D972A18BlockValues[i]);;
      D972A18FreeAll:=ForAll(D972A18FreeRows,x->x=true);;
      D972A18GroupAll:=ForAll(D972A18GroupRows,x->x=true);;
      if D972A18GroupAll then Add(D972A18Hits,D972A18P-1); fi;
      if not D972A18GroupAll then D972A18AnyMismatch:=true; fi;
      Add(D972A18Comparisons,rec(power:=D972A18P-1,
        free_equal_rows:=D972A18FreeRows,free_equal:=D972A18FreeAll,
        group_equal_rows:=D972A18GroupRows,group_equal:=D972A18GroupAll,
        group_replay:=true));
    od;
    Add(D972A18MapReplay,rec(name:=D972A18Map.name,
      substitution:=D972A18Map.substitution,candidate_rows:=D972A18Candidates,
      comparisons:=D972A18Comparisons,matched_blocks:=D972A18Hits,
      raw_a18_replay:=true,
      normal_closure:=rec(status:="NOT_RUN_BOUNDED",
        mutual_inclusion:=fail,
        reason:="NormalClosure on infinite fp K05 is outside this minimal lane")));
  od;;

  D972A18Receipt:=rec(
    schema:="d972-b4-a18-semantic/v1",
    status:="A18_SEMANTIC_K05_ROW_REPLAY",
    terminal_claim:=false,
    final_marker:="D972_B4_A18_SEMANTIC_V1_FINAL",
    input_sha256:=D972A18Canonical.source_sha256,
    stage2_sha256:=HexSHA256(D972A18Stage2Source),
    relator_sha256:=D972A18Canonical.relator_sha256,
    rho_words:=D972A18Rho,
    k05:=rec(relator_count:=18,
      relator_rows:=D972A18Canonical.relators{[1..18]},
      rho_relator_replay:=D972A18K05Replay,
      rho_relator_bad:=D972A18K05Bad,
      rho5_generator_replay:=D972A18Rho5Rows,rho5:=D972A18Rho5,
      group_replay:=true),
    tail:=rec(seed_count:=28,block_count:=5,
      seed_rows:=D972A18Canonical.seeds,blocks:=D972A18Canonical.blocks,
      block_match:=D972A18Canonical.block_match),
    a18:=rec(map_count:=5,maps:=D972A18MapReplay,
      any_group_mismatch:=D972A18AnyMismatch,
      rowwise_group_replay:=true,
      normal_closure_status:="NOT_RUN_BOUNDED"),
    blockers:=["NO_NORMAL_CLOSURE_REPLAY",
      "NO_B4_OR_GLOBAL_CLAIM",
      "USE_U_A18_FINITE_SEPARATOR_LANE_FOR_AGGREGATE_CLOSURE"]);;
  D972A18Write(D972A18OutputPath,D972A18Json(D972A18Receipt));;
  Print("D972_B4_A18_SEMANTIC_V1_FINAL status=A18_SEMANTIC_K05_ROW_REPLAY output=",
    D972A18OutputPath," any_group_mismatch=",D972A18AnyMismatch,"\n");
fi;
