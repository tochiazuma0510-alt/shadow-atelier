#############################################################################
## d972_b4_idrel_shard_v3_regression.g
##
## Tiny deterministic-shard regression on F(a,b,c)/<abc,b>.  It exercises:
##   * type-1 upstream-vs-corrected F6 formula;
##   * one bounded cursor shard;
##   * immediate candidate F6 filtering and strict-short rule retention;
##   * method dispatch and cursor sidecar emission.
##
## It never constructs the frozen U6/158 presentation.
#############################################################################

Read("search/d972_b4_idrel_logged_onepass_shard_v3.g");;
D972B4SGeneratorCount:=3;;
D972B4SShardPairs:=4;;
D972B4SCursorPath:=Filename(DirectoryTemporary(),
  "d972_b4_idrel_shard_v3_regression_cursor.json");;

D972B4V3F:=FreeGroup(3,"v");;
D972B4V3G:=GeneratorsOfGroup(D972B4V3F);;
D972B4V3Rel:=[
  D972B4V3G[1]*D972B4V3G[2]*D972B4V3G[3],
  D972B4V3G[2]
];;
D972B4V3U:=D972B4V3F/D972B4V3Rel;;
D972B4V3M:=MonoidPresentationFpGroup(D972B4V3U);;
D972B4V3MF:=FreeGroupOfPresentation(D972B4V3M);;
D972B4V3MG:=GeneratorsOfGroup(D972B4V3MF);;
D972B4V3Arr:=Concatenation([1..3],[-1,-2,-3]);;
D972B4V3MonWord:=function(row)
  local w,x,p;
  w:=One(D972B4V3MG[1]);
  for x in row do
    p:=Position(D972B4V3Arr,x);
    if p=fail then Error("d972 shard regression: arrangement drift"); fi;
    w:=w*D972B4V3MG[p];
  od;
  return w;
end;;
D972B4V3Id:=One(D972B4V3MF);;
D972B4V3R1:=[D972B4V3MonWord([1,2,3]),[[1,D972B4V3Id]],
  D972B4V3Id];;
D972B4V3R2:=[D972B4V3MonWord([2,3]),[[2,D972B4V3Id]],
  D972B4V3MonWord([3])];;
D972B4V3FreeWord:=function(row)
  local w,x;
  w:=One(D972B4V3F);
  for x in row do
    if x>0 then w:=w*D972B4V3G[x];
    else w:=w*D972B4V3G[-x]^-1;
    fi;
  od;
  return w;
end;;

## The type-1 fixture has log1=log2=[], c1=[[1,id]],
## c2u=[[2,a^-1]].  Upstream iL is rejected; corrected iL is accepted.
D972B4V3Proof:=function(lhs,rhs,log)
  local got,e,idx,rel,conj,w,x;
  got:=One(D972B4V3F);
  for e in log do
    idx:=e[1]; rel:=D972B4V3Rel[AbsInt(idx)];
    if idx<0 then rel:=rel^-1; fi;
    w:=One(D972B4V3F);
    for x in e[2] do
      if x>0 then w:=w*D972B4V3G[x];
      else w:=w*D972B4V3G[-x]^-1;
      fi;
    od;
    got:=got*(rel^w);
  od;
  w:=One(D972B4V3F);
  for x in rhs do
    if x>0 then w:=w*D972B4V3G[x];
    else w:=w*D972B4V3G[-x]^-1;
    fi;
  od;
  return got*w=D972B4V3FreeWord(lhs);
end;;
D972B4V3Upstream:=[[-1,[]],[2,[-1]]];;
D972B4V3Corrected:=[[-2,[-1]],[1,[]]];;
if D972B4V3Proof([1,3],[],D972B4V3Upstream) then
  Error("d972 shard regression: upstream candidate accepted");
fi;
## The direct proof above uses the group generators, not monoid conversion;
## the corrected candidate is checked by the shard's F6 rule checker below.

D972B4SState:=rec(rule_count:=0,next_pair:=1,epoch:=0,
  accepted_count:=0,rejected_count:=0,accepted_tokens:=[],
  rejected_tokens:=[]);;
D972B4V3Out:=D972B4SLoggedOnePassShard(D972B4V3M,
  [D972B4V3R1,D972B4V3R2]);;
if not IsList(D972B4V3Out) or Length(D972B4V3Out)<2 then
  Error("d972 shard regression: shard returned malformed rules");
fi;
for D972B4V3Rule in D972B4V3Out do
  if not D972B4SRuleF6Valid(D972B4V3Rule,
      GroupRelatorsOfPresentation(D972B4V3M),D972B4V3MG) then
    Error("d972 shard regression: output rule failed F6");
  fi;
od;
if D972B4SState.next_pair<=4 or
   not IsReadableFile(D972B4SCursorPath) then
  Error("d972 shard regression: cursor did not advance/persist");
fi;

## Freeze regression: use one pair per call.  The first epoch has two base
## rules; if an accepted rule is appended, the next call must still use the
## frozen 2^2 cursor rather than reset it to the new rule count.
D972B4SState:=rec(active:=false,rule_count:=0,next_pair:=1,epoch:=0,
  frozen_rules:=[],accum_rules:=[],accepted_count:=0,rejected_count:=0,
  accepted_tokens:=[],rejected_tokens:=[]);;
D972B4SShardPairs:=1;;
D972B4V3EpochRules:=[D972B4V3R1,D972B4V3R2];;
for D972B4V3Step in [1..4] do
  D972B4V3EpochRules:=D972B4SLoggedOnePassShard(D972B4V3M,
    D972B4V3EpochRules);;
  if D972B4SState.rule_count<>2 or
     D972B4SState.next_pair<>D972B4V3Step+1 then
    Error("d972 shard regression: frozen epoch cursor reset");
  fi;
od;
if D972B4SState.epoch<>1 or Length(D972B4SState.frozen_rules)<>2 then
  Error("d972 shard regression: frozen epoch metadata drift");
fi;
D972B4SShardPairs:=4;;

## Verify the installed operation dispatches to the same shard function.
D972B4SState:=rec(active:=false,rule_count:=0,next_pair:=1,epoch:=0,
  frozen_rules:=[],accum_rules:=[],accepted_count:=0,rejected_count:=0,
  accepted_tokens:=[],rejected_tokens:=[]);;
D972B4V3Dispatch:=LoggedOnePassKB(D972B4V3M,
  [D972B4V3R1,D972B4V3R2]);;
if D972B4V3Dispatch<>D972B4V3Out then
  Error("d972 shard regression: method dispatch mismatch");
fi;
D972B4V3Rewrite:=LoggedRewriteReduce(D972B4V3M,D972B4V3Out);;
if D972B4V3Rewrite<>D972B4V3Out then
  Error("d972 shard regression: bulk rewrite dispatch mismatch");
fi;
D972B4V3LoggedSmoke:=LoggedReduceWordKB(
  D972B4V3MonWord([1,2,3]),D972B4V3Out);;
if not IsList(D972B4V3LoggedSmoke) or Length(D972B4V3LoggedSmoke)<>2 or
   D972B4V3LoggedSmoke[1]=fail or D972B4V3LoggedSmoke[2]=fail then
  Error("d972 shard regression: local logged reducer dispatch mismatch");
fi;
if not D972B4V3Proof([1,3],[],D972B4V3Corrected) then
  Error("d972 shard regression: corrected candidate rejected");
fi;
Print("D972_B4_SHARD_V3_REGRESSION_PASS upstream=REJECT corrected=ACCEPT ",
  "rules=",Length(D972B4V3Out),"accepted=",D972B4SState.accepted_count,
  "rejected=",D972B4SState.rejected_count,
  "cursor_next=",D972B4SState.next_pair,
  "\n");
