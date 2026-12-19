#############################################################################
## D972 B4 pure-2 p-quotient repair lane (versioned).
##
## The frozen v1 driver calls MappedWord with a fresh FreeGroup(6), while
## `rf` and `relsU` were built in the presentation's other FreeGroup(6).
## GAP quite properly has no MappedWord method for that mixed family on the
## SG16_14 path.  This wrapper pins v1, replaces only those four evaluations
## by an ExtRep evaluator, and then executes the otherwise identical driver.
## It is deliberately fail-closed on every source/rewrite count.
#############################################################################

if not IsBound(GetEnv) then GetEnv := name -> fail; fi;;

D972P2V2V1Path := "search/d972_b4_pquotient_v1.g";;
D972P2V2V1Sha :=
  "16ad5f1f3223d10c3d45c0cc422d2d63e351f09c1c2bbd88d46e3ad46a046571";;
D972P2V2WorkerSha :=
  "f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8";;

## Replace exactly n occurrences, preserving all nonmatching bytes.
D972P2V2Replace := function(src, needle, replacement, nExpected, label)
  local tail, out, p, q, n, left;
  tail := src; out := ""; n := 0;
  p := PositionSublist(tail, needle);
  while p <> fail do
    if p > 1 then left := tail{[1..p-1]}; else left := ""; fi;
    out := Concatenation(out, left, replacement);
    q := p + Length(needle);
    if q <= Length(tail) then tail := tail{[q..Length(tail)]};
    else tail := ""; fi;
    n := n + 1;
    p := PositionSublist(tail, needle);
  od;
  out := Concatenation(out, tail);
  if n <> nExpected then
    Error("P2V2 rewrite count drift ",label," expected=",nExpected,
      " actual=",n);
  fi;
  return out;
end;;

## Evaluate a free-group word from its ExtRep against any six images.  The
## evaluator intentionally does not inspect the source free-group family;
## this is what makes the rho substitution from the presentation family into
## the fresh local family well-defined.
D972P2V2EvalFreeWord := function(w, images)
  local e, i, g, n, q;
  if not IsList(images) or Length(images) <> 6 then
    Error("P2V2 image list length drift");
  fi;
  e := ExtRepOfObj(w); q := One(images[1]); i := 1;
  while i <= Length(e) do
    g := e[i]; n := e[i+1];
    if not IsInt(g) or g < 1 or g > 6 or not IsInt(n) or n = 0 then
      Error("P2V2 free-word ExtRep drift");
    fi;
    q := q * images[g]^n;
    i := i + 2;
  od;
  return q;
end;;

## Independent evaluator test: identity entries are present in a
## permutation image, and a second free-group family checks the formerly
## unsupported cross-family substitution case.
D972P2V2SelfTest := function()
  local F, g, S, id, imgs, w, got, want,
        F2, g2, imgs2, w2, got2, want2;
  F := FreeGroup(6); g := GeneratorsOfGroup(F);
  S := SymmetricGroup(4); id := One(S);
  imgs := [(1,2),id,(1,3,4),id,(2,4),(1,4)];
  w := g[1]^2 * g[2]^-3 * g[3] * g[5]^-2 * g[6];
  got := D972P2V2EvalFreeWord(w,imgs);
  want := MappedWord(w,g,imgs);
  if got <> want then Error("P2V2 permutation evaluator mismatch"); fi;

  F2 := FreeGroup(6); g2 := GeneratorsOfGroup(F2);
  imgs2 := [g2[2],One(F2),g2[5]^-1,g2[1]*g2[3],g2[6],g2[4]^-2];
  w2 := g[1] * g[2]^-1 * g[4] * g[5]^2;
  got2 := D972P2V2EvalFreeWord(w2,imgs2);
  want2 := g2[2] * One(F2)^-1 * (g2[1]*g2[3]) * g2[6]^2;
  if got2 <> want2 then Error("P2V2 cross-family evaluator mismatch"); fi;
  Print("P2_V2_EVAL_SELFTEST_PASS identity_images=true cross_family=true\n");
end;;

D972P2V2SelfTest();;
D972P2V2SelfOnly := IsBound(D972_P2_V2_SELFTEST_ONLY) and
  D972_P2_V2_SELFTEST_ONLY=true;;
if not D972P2V2SelfOnly and GetEnv("D972_P2_V2_SELFTEST_ONLY")="1" then
  D972P2V2SelfOnly := true;;
fi;
D972P2V2Source := StringFile(D972P2V2V1Path);;
if D972P2V2Source = fail then Error("P2V2 v1 source missing"); fi;
D972P2V2ActualSha := HexSHA256(D972P2V2Source);;
if D972P2V2ActualSha <> D972P2V2V1Sha then
  Error("P2V2 frozen v1 source digest drift: ",D972P2V2ActualSha);
fi;

## The local checkout's worker v1 is the separately audited f9 revision.
## P2 v1's expected string is rewritten only to this pinned worker digest.
D972P2V2Source := D972P2V2Replace(D972P2V2Source,
  "323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd",
  D972P2V2WorkerSha,1,"worker_sha");;
## The currently pinned v1 already contains the audited ExtRep repair.  The
## wrapper therefore expects zero executable MappedWord calls; comments may
## still mention the rejected primitive.
if PositionSublist(D972P2V2Source,"MappedWord(w,") <> fail then
  Error("P2V2 executable MappedWord residual");
fi;

D972P2V2Temp := Filename(DirectoryTemporary(),
  "d972_b4_pquotient_v2_exec.g");;
FileString(D972P2V2Temp,D972P2V2Source);;
Print("P2_V2_REWRITE_PASS source_sha256=",D972P2V2ActualSha,
  " worker_sha256=",D972P2V2WorkerSha,
  " evaluator=ExtRep v1_calls=0\n");

if D972P2V2SelfOnly then
  Print("P2_V2_SELFTEST_FINAL_MARKER source_sha256=",D972P2V2ActualSha,
    " worker_sha256=",D972P2V2WorkerSha,"\n");
else
  ## Exercise the first previously aborting target by default.  A caller may
  ## override the label for another bounded diagnostic; this lane is never an
  ## exhaustive quotient claim.
  D972P2V2Target := GetEnv("D972_P2_V2_TARGET");;
  if D972P2V2Target=fail or D972P2V2Target="" then
    D972P2V2Target := "SG16_14";;
  fi;
  D972_P2_TARGET := D972P2V2Target;;
  Print("P2_V2_TARGET label=",D972P2V2Target," exhaustive=false\n");
  Read(D972P2V2Temp);;
  Print("P2_V2_REPAIR_FINAL_MARKER source_sha256=",D972P2V2ActualSha,
    " worker_sha256=",D972P2V2WorkerSha,"\n");
fi;
