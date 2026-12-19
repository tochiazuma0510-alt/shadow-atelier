#############################################################################
## d972_b4_idrel_logged_onepass_shard_v3.g
##
## Deterministic, bounded critical-pair shard for the frozen direct IdRel
## lane.  This is a repo-local replacement for the all-pairs
## LoggedOnePassKB call.  It never calls LoggedOnePassKB or
## LoggedRewriteReduce from the installed package.
##
## For each cursor pair (rule_i,rule_j), type-1 and every type-2 overlap are
## generated in source order.  Each candidate is immediately checked against
## the original presentation in F6:
##
##   lhs = product(rel_i^conjugator) * rhs.
##
## Only a rule oriented by IdRel's well-founded length/lex order is appended.
## Equal-length lexicographic rules are therefore retained.  Cursor state and
## reject/accept counters are written after every shard.  A hard resource cap
## is an Error, so the outer runner records UNKNOWN; a failed reduction of one
## critical pair is isolated and audited as a rejection, then later pairs can
## still be examined.  No terminal claim depends on such a skipped pair:
## terminality is the separate full F6 replay of every norm.
##
## Provenance: candidate formulas are copied from IdRel 2.49
## logrws.gi:805--970, except type-1 uses the F6-corrected equations from
## sol/luna_reply_152_b4_idrel_audit.md.  Installed source SHA:
## 2836dd6aca49ed7fe0e51d07abb5efb1b7f3ff6b70f17fd1070c6dd44d35ed5e
#############################################################################

if LoadPackage("json") <> true then
  Error("d972 shard IdRel: json package unavailable");
fi;
if LoadPackage("idrel") <> true then
  Error("d972 shard IdRel: idrel package unavailable");
fi;

D972B4SShardPairs := 8;;
D972B4SMaxRules := 20000;;
D972B4SMaxLogLength := 8192;;
D972B4SMaxConjugatorLength := 16384;;
D972B4SMaxLogLetters := 200000;;
D972B4SMaxReducedLength := 4096;;
D972B4SMaxReducePasses := 256;;
D972B4SMaxWallMs := 1800000;;
D972B4SGeneratorCount := 6;;
D972B4SCursorPath := Filename(DirectoryTemporary(),
  "d972_b4_idrel_shard_v3.cursor.json");;
if IsBound(D972_B4_IDREL_SHARD_PAIRS) then
  D972B4SShardPairs := D972_B4_IDREL_SHARD_PAIRS;
fi;
if IsBound(D972_B4_IDREL_MAX_RULES) then
  D972B4SMaxRules := D972_B4_IDREL_MAX_RULES;
fi;
if IsBound(D972_B4_IDREL_MAX_LOG_LENGTH) then
  D972B4SMaxLogLength := D972_B4_IDREL_MAX_LOG_LENGTH;
fi;
if IsBound(D972_B4_IDREL_MAX_CONJUGATOR_LENGTH) then
  D972B4SMaxConjugatorLength := D972_B4_IDREL_MAX_CONJUGATOR_LENGTH;
fi;
if IsBound(D972_B4_IDREL_MAX_LOG_LETTERS) then
  D972B4SMaxLogLetters := D972_B4_IDREL_MAX_LOG_LETTERS;
fi;
if IsBound(D972_B4_IDREL_MAX_REDUCED_LENGTH) then
  D972B4SMaxReducedLength := D972_B4_IDREL_MAX_REDUCED_LENGTH;
fi;
if IsBound(D972_B4_IDREL_MAX_REDUCE_PASSES) then
  D972B4SMaxReducePasses := D972_B4_IDREL_MAX_REDUCE_PASSES;
fi;
if IsBound(D972_B4_IDREL_MAX_WALL_MS) then
  D972B4SMaxWallMs := D972_B4_IDREL_MAX_WALL_MS;
fi;
if IsBound(D972_B4_IDREL_CURSOR) then
  D972B4SCursorPath := D972_B4_IDREL_CURSOR;
elif IsBound(D972_B4_IDREL_OUTPUT) then
  D972B4SCursorPath := Concatenation(D972_B4_IDREL_OUTPUT,".cursor.json");
fi;
if D972B4SShardPairs<=0 or D972B4SMaxRules<=0 or
   D972B4SMaxLogLength<=0 or D972B4SMaxConjugatorLength<=0 or
   D972B4SMaxLogLetters<=0 or D972B4SMaxReducedLength<=0 or
   D972B4SMaxReducePasses<=0 or D972B4SMaxWallMs<=0 then
  Error("d972 shard IdRel: invalid cap");
fi;

D972B4SJoin := function(xs,sep)
  local z,i;
  if Length(xs)=0 then return ""; fi;
  z:=xs[1];
  for i in [2..Length(xs)] do z:=Concatenation(z,sep,xs[i]); od;
  return z;
end;;

## Forward bindings keep GAP's syntax checker honest; both are replaced by
## their implementations below before any reducer is called.
D972B4SLocalReduceWord := fail;;
D972B4SLogBudgetOK := fail;;

D972B4SCheckedSubword := function(word,first,last)
  local ans;
  ans:=Subword(word,first,last);
  if ans=fail then
    Error("d972 shard IdRel: Subword returned fail");
  fi;
  return ans;
end;;
D972B4SCheckedReduceWordKB := function(word,rules)
  local ans;
  ans:=D972B4SLocalReduceWord(word,rules);
  if ans=fail then
    return fail;
  fi;
  return ans;
end;;
## The installed LoggedReduceWordKB is deliberately not used here.  Its
## nested LoggedOnePassReduceWord can multiply a fail returned by a malformed
## overlap and abort the whole pass (the observed `+`/fail crash).  These are
## bounded copies of the documented one-pass formulas with explicit fail
## returns.  A fail is handled by the current pair as an audited rejection;
## only the global wall/rule/serialization caps raise Error.
D972B4SLocalOnePassReduceWord := function(word,rules)
  local id,r,pos,lenw,lenr,posw,u,v,nw;
  if not IsList(rules) or Length(rules)=0 then return word; fi;
  id:=One(rules[1][1]);
  for r in rules do
    if not IsList(r) or Length(r)<2 then return fail; fi;
    pos:=PositionWord(word,r[1],1);
    if IsInt(pos) then
      lenw:=Length(word); lenr:=Length(r[1]); posw:=pos+lenr;
      if pos=1 then u:=id;
      else u:=Subword(word,1,pos-1); fi;
      if posw-1=lenw then v:=id;
      else v:=Subword(word,posw,lenw); fi;
      if u=fail or v=fail or r[2]=fail then return fail; fi;
      nw:=u*r[2]*v;
      if nw=fail or Length(nw)>D972B4SMaxReducedLength then
        return fail;
      fi;
      word:=nw;
    fi;
  od;
  return word;
end;;

D972B4SLocalReduceWord := function(word,rules)
  local w,rw,k;
  if Length(word)>D972B4SMaxReducedLength then return fail; fi;
  w:=word;
  for k in [1..D972B4SMaxReducePasses] do
    rw:=D972B4SLocalOnePassReduceWord(w,rules);
    if rw=fail then return fail; fi;
    if rw=w then return w; fi;
    w:=rw;
  od;
  return fail;
end;;

D972B4SLocalLoggedOnePassReduceWord := function(word,rules)
  local id,pair,r,posr,lenr,lenu,lenv,u,v,c,ci,cu,nw;
  if not IsList(rules) or Length(rules)=0 then
    return [[],word];
  fi;
  id:=One(rules[1][1]);
  pair:=[[],word];
  for r in rules do
    if not IsList(r) or Length(r)<>3 or not IsList(r[2]) then
      return fail;
    fi;
    posr:=PositionWord(pair[2],r[1],1);
    if IsInt(posr) then
      lenr:=Length(r[1]); lenu:=posr-1;
      lenv:=Length(pair[2])-lenu-lenr;
      if lenu=0 then u:=id;
      else u:=Subword(pair[2],1,lenu); fi;
      if lenv=0 then v:=id;
      else v:=Subword(pair[2],lenu+lenr+1,
        lenu+lenr+lenv); fi;
      if u=fail or v=fail or r[3]=fail then return fail; fi;
      c:=[];
      for ci in r[2] do
        if not IsList(ci) or Length(ci)<>2 or ci[2]=fail then
          return fail;
        fi;
        cu:=ci[2]*u^(-1);
        if cu=fail then return fail; fi;
        Add(c,[ci[1],cu]);
      od;
      nw:=u*r[3]*v;
      if nw=fail or Length(nw)>D972B4SMaxReducedLength then
        return fail;
      fi;
      pair:=[Concatenation(pair[1],c),nw];
      if not D972B4SLogBudgetOK(pair[1]) then return fail; fi;
    fi;
  od;
  return pair;
end;;

D972B4SLocalLoggedReduceWord := function(word,rules)
  local w,ans,rw,k;
  if Length(word)>D972B4SMaxReducedLength then return fail; fi;
  w:=word; ans:=[[],word];
  for k in [1..D972B4SMaxReducePasses] do
    rw:=D972B4SLocalLoggedOnePassReduceWord(w,rules);
    if rw=fail then return fail; fi;
    ans[1]:=Concatenation(ans[1],rw[1]);
    if not D972B4SLogBudgetOK(ans[1]) then return fail; fi;
    ans[2]:=rw[2];
    if ans[2]=w then return ans; fi;
    w:=ans[2];
  od;
  return fail;
end;;

D972B4SMonSigned := function(word)
  local ext,out,i,g,n,j,base,arr;
  arr:=Concatenation([1..D972B4SGeneratorCount],
    List([1..D972B4SGeneratorCount],x->-x));
  ext:=ExtRepOfObj(word); out:=[]; i:=1;
  while i<=Length(ext) do
    g:=ext[i]; n:=ext[i+1]; base:=arr[AbsInt(g)];
    if g<0 then base:=-base; fi;
    if n>0 then
      for j in [1..n] do Add(out,base); od;
    else
      for j in [1..-n] do Add(out,-base); od;
    fi;
    i:=i+2;
  od;
  return out;
end;;
D972B4SFreeWord := function(row,gens)
  local w,x;
  w:=One(gens[1]);
  for x in row do
    if x>0 then w:=w*gens[x]; else w:=w*gens[-x]^-1; fi;
  od;
  return w;
end;;
D972B4SLogBudgetOK := function(log)
  local e,total;
  if not IsList(log) or Length(log)>D972B4SMaxLogLength then
    return false;
  fi;
  total:=0;
  for e in log do
    if not IsList(e) or Length(e)<>2 or not IsInt(e[1]) or e[1]=0 or
       AbsInt(e[1])>158 or Length(e[2])>D972B4SMaxConjugatorLength then
      return false;
    fi;
    total:=total+Length(e[2]);
  od;
  return total<=D972B4SMaxLogLetters;
end;;
D972B4SLogToF6 := function(log)
  local out,e;
  out:=[];
  for e in log do
    Add(out,[e[1],D972B4SMonSigned(e[2])]);
  od;
  return out;
end;;

D972B4SRuleF6Valid := function(rule,relators,freegens)
  local lhs,rhs,log,e,idx,rel,conj,got;
  if not IsList(rule) or Length(rule)<>3 or not IsList(rule[2]) then
    return false;
  fi;
  if not D972B4SLogBudgetOK(rule[2]) then return false; fi;
  lhs:=D972B4SMonSigned(rule[1]);
  rhs:=D972B4SMonSigned(rule[3]);
  log:=D972B4SLogToF6(rule[2]);
  got:=One(freegens[1]);
  for e in log do
    idx:=e[1];
    rel:=D972B4SFreeWord(
      D972B4SMonSigned(relators[AbsInt(idx)]),freegens);
    if idx<0 then rel:=rel^-1; fi;
    conj:=D972B4SFreeWord(e[2],freegens);
    got:=got*(rel^conj);
  od;
  got:=got*D972B4SFreeWord(rhs,freegens);
  return got=D972B4SFreeWord(lhs,freegens);
end;;

D972B4SState := rec(active:=false,rule_count:=0,next_pair:=1,epoch:=0,
  frozen_rules:=[],accum_rules:=[],accepted_count:=0,rejected_count:=0,
  accepted_tokens:=[],rejected_tokens:=[]);;
D972B4SResetEpoch := function(base)
  local oldepoch;
  oldepoch:=0;
  if IsBound(D972B4SState.epoch) then oldepoch:=D972B4SState.epoch; fi;
  D972B4SState.active:=true;
  D972B4SState.rule_count:=Length(base);
  D972B4SState.next_pair:=1;
  D972B4SState.epoch:=oldepoch+1;
  D972B4SState.frozen_rules:=ShallowCopy(base);
  D972B4SState.accum_rules:=ShallowCopy(base);
  D972B4SState.accepted_count:=0;
  D972B4SState.rejected_count:=0;
  D972B4SState.accepted_tokens:=[];
  D972B4SState.rejected_tokens:=[];
end;;
D972B4SStartRuntime:=0;;
D972B4SCheckWall := function()
  if Runtime()-D972B4SStartRuntime>D972B4SMaxWallMs then
    Error("d972 shard IdRel: UNKNOWN wall cap");
  fi;
end;;
D972B4SDigestTokens := function(xs)
  return HexSHA256(D972B4SJoin(xs,"|"));
end;;
D972B4SWriteCursor := function(n,status)
  local text,out,s,accumcount;
  s:=D972B4SState;
  accumcount:=0;
  if IsBound(s.accum_rules) then accumcount:=Length(s.accum_rules); fi;
  text:=Concatenation(
    "{\"schema\":\"d972-b4-idrel-shard-cursor/v3\"",
    ",\"status\":\"",status,"\"",
    ",\"epoch\":",String(s.epoch),
    ",\"rule_count\":",String(s.rule_count),
    ",\"frozen_rule_count\":",String(s.rule_count),
    ",\"accum_rule_count\":",String(accumcount),
    ",\"next_pair\":",String(s.next_pair),
    ",\"total_pairs\":",String(n*n),
    ",\"resumable\":false",
    ",\"accepted_count\":",String(s.accepted_count),
    ",\"rejected_count\":",String(s.rejected_count),
    ",\"accepted_digest\":\"",D972B4SDigestTokens(s.accepted_tokens),"\"",
    ",\"rejected_digest\":\"",D972B4SDigestTokens(s.rejected_tokens),"\"}\n");
  out:=OutputTextFile(D972B4SCursorPath,false);
  SetPrintFormattingStatus(out,false); PrintTo(out,text); CloseStream(out);
end;;
D972B4SReject := function(kind,pairno,reason)
  local tok;
  tok:=Concatenation(kind,":",String(pairno),":",reason);
  D972B4SState.rejected_count:=D972B4SState.rejected_count+1;
  if Length(D972B4SState.rejected_tokens)>=100000 then
    Error("d972 shard IdRel: reject audit cap");
  fi;
  Add(D972B4SState.rejected_tokens,tok);
end;;
D972B4SAccept := function(kind,pairno,rule)
  local tok;
  tok:=Concatenation(kind,":",String(pairno),":",
    String(Length(rule[1])),":",String(Length(rule[2])),":",
    String(Length(rule[3])));
  D972B4SState.accepted_count:=D972B4SState.accepted_count+1;
  if Length(D972B4SState.accepted_tokens)>=100000 then
    Error("d972 shard IdRel: accept audit cap");
  fi;
  Add(D972B4SState.accepted_tokens,tok);
end;;

D972B4SMaybeAdd := function(candidate,kind,pairno,rules,relators,freegens)
  local lhs,rhs;
  D972B4SCheckWall();
  if not IsList(candidate) or Length(candidate)<>3 then
    D972B4SReject(kind,pairno,"shape"); return;
  fi;
  lhs:=candidate[1]; rhs:=candidate[3];
  if lhs=fail or rhs=fail or candidate[2]=fail then
    D972B4SReject(kind,pairno,"shape-fail"); return;
  fi;
  if Length(lhs)>D972B4SMaxReducedLength or
     Length(rhs)>D972B4SMaxReducedLength then
    Error("d972 shard IdRel: candidate word cap");
  fi;
  if lhs=rhs then
    D972B4SReject(kind,pairno,"equal"); return;
  fi;
  if not D972B4SRuleF6Valid(candidate,relators,freegens) then
    D972B4SReject(kind,pairno,"f6"); return;
  fi;
  if Position(rules,candidate)=fail then
    if Length(rules)>=D972B4SMaxRules then
      Error("d972 shard IdRel: rule cap");
    fi;
    Add(rules,candidate);
    D972B4SAccept(kind,pairno,candidate);
  fi;
end;;

D972B4SOrientAndAdd := function(red1,log1,red2,log2,c1,c2u,kind,
  pairno,rules,relators,freegens,gfmG)
  local ilog1,ilog2,ic1,ic2u,L,iL,candidate;
  if red1=fail or red2=fail then
    D972B4SReject(kind,pairno,"orientation-input-fail"); return;
  fi;
  if red1=red2 then return; fi;
  ilog1:=Reversed(List(log1,c->[ -c[1],c[2] ]));
  ilog2:=Reversed(List(log2,c->[ -c[1],c[2] ]));
  ic1:=Reversed(List(c1,c->[ -c[1],c[2] ]));
  ic2u:=Reversed(List(c2u,c->[ -c[1],c[2] ]));
  if kind="type1" then
    L:=Concatenation(ilog2,ic1,c2u,log1);
    iL:=Concatenation(ilog1,ic2u,c1,log2);
  else
    L:=Concatenation(ilog2,ic2u,c1,log1);
    iL:=Concatenation(ilog1,ic1,c2u,log2);
  fi;
  if (red1 in gfmG) and (red2 in gfmG) then
    if Position(gfmG,red1)>Position(gfmG,red2) then
      candidate:=[red1,iL,red2];
    else
      candidate:=[red2,L,red1];
    fi;
  elif red1<red2 then
    candidate:=[red2,L,red1];
  elif red2<red1 then
    candidate:=[red1,iL,red2];
  else
    D972B4SReject(kind,pairno,"orientation"); return;
  fi;
  D972B4SMaybeAdd(candidate,kind,pairno,rules,relators,freegens);
end;;

D972B4SNormaliseLog := function(log,invrules)
  local out,c,w;
  if not IsList(log) then return fail; fi;
  out:=[];
  for c in log do
    if not IsList(c) or Length(c)<>2 or not IsInt(c[1]) or
       c[1]=0 or c[2]=fail then
      return fail;
    fi;
    w:=D972B4SCheckedReduceWordKB(c[2],invrules);
    if w=fail then return fail; fi;
    Add(out,[c[1],w]);
  od;
  if not D972B4SLogBudgetOK(out) then return fail; fi;
  return out;
end;;

D972B4SShiftLog := function(log,iu,invrules)
  local out,c,w;
  if not IsList(log) or iu=fail then return fail; fi;
  out:=[];
  for c in log do
    if not IsList(c) or Length(c)<>2 or not IsInt(c[1]) or
       c[1]=0 or c[2]=fail then
      return fail;
    fi;
    w:=D972B4SCheckedReduceWordKB(c[2]*iu,invrules);
    if w=fail then return fail; fi;
    Add(out,[c[1],w]);
  od;
  if not D972B4SLogBudgetOK(out) then return fail; fi;
  return out;
end;;

D972B4SAttemptCriticalPair := function(crit1,crit2,c1,c2u,kind,
  pairno,base,rules,invrules,relators,freegens,gfmG)
  local red1,red2,log1,log2;
  red1:=D972B4SLocalLoggedReduceWord(crit1,base);
  if red1=fail then
    D972B4SReject(kind,pairno,"local-reduce-1"); return;
  fi;
  log1:=D972B4SNormaliseLog(red1[1],invrules);
  if log1=fail then
    D972B4SReject(kind,pairno,"local-log-1"); return;
  fi;
  red2:=D972B4SLocalLoggedReduceWord(crit2,base);
  if red2=fail then
    D972B4SReject(kind,pairno,"local-reduce-2"); return;
  fi;
  log2:=D972B4SNormaliseLog(red2[1],invrules);
  if log2=fail then
    D972B4SReject(kind,pairno,"local-log-2"); return;
  fi;
  D972B4SOrientAndAdd(red1[2],log1,red2[2],log2,c1,c2u,kind,
    pairno,rules,relators,freegens,gfmG);
end;;

D972B4SProcessPair := function(mG,fmG,gfmG,invrules,base,rule1,rule2,
  pairno,rules,relators,freegens)
  local l1,c1,r1,len1,l2,c2,r2,len2,pos1,pos2,u,v,iu,ur2v,
    crit1,crit2,c2u,i;
  l1:=rule1[1]; c1:=rule1[2]; r1:=rule1[3]; len1:=Length(l1);
  l2:=rule2[1]; c2:=rule2[2]; r2:=rule2[3]; len2:=Length(l2);
  if l1=fail or c1=fail or r1=fail or l2=fail or c2=fail or r2=fail then
    Error("d972 shard IdRel: input rule contains fail");
  fi;
  pos1:=PositionWord(l1,l2,1);
  if IsInt(pos1) then
    pos2:=pos1+len2;
    if pos1=1 then u:=One(fmG);
    else u:=D972B4SCheckedSubword(l1,1,pos1-1); fi;
    if pos2-1=len1 then v:=One(fmG);
    else v:=D972B4SCheckedSubword(l1,pos2,len1); fi;
    iu:=InverseWordInFreeGroupOfPresentation(fmG,u);
    if iu=fail then
      D972B4SReject("type1",pairno,"inverse");
    else
      ur2v:=u*r2*v;
      if not ur2v=r1 then
        crit1:=ur2v; crit2:=r1;
        c2u:=D972B4SShiftLog(c2,iu,invrules);
        if c2u=fail then
          D972B4SReject("type1",pairno,"conjugator-reduce");
        else
          D972B4SAttemptCriticalPair(crit1,crit2,c1,c2u,"type1",
            pairno,base,rules,invrules,relators,freegens,gfmG);
        fi;
      fi;
    fi;
  fi;
  i:=1;
  while not(i>len2 or i>len1) do
    if D972B4SCheckedSubword(l1,len1-i+1,len1)=
       D972B4SCheckedSubword(l2,1,i) then
      if len1=i then u:=One(fmG);
      else u:=D972B4SCheckedSubword(l1,1,len1-i); fi;
      if len2=i then v:=One(fmG);
      else v:=D972B4SCheckedSubword(l2,i+1,len2); fi;
      c1:=rule1[2];
      iu:=InverseWordInFreeGroupOfPresentation(fmG,u);
      if iu=fail then
        D972B4SReject("type2",pairno,"inverse");
      else
        c2u:=D972B4SShiftLog(rule2[2],iu,invrules);
        if c2u=fail then
          D972B4SReject("type2",pairno,"conjugator-reduce");
        elif not r1*v=u*r2 then
          crit1:=r1*v; crit2:=u*r2;
          D972B4SAttemptCriticalPair(crit1,crit2,c1,c2u,"type2",
            pairno,base,rules,invrules,relators,freegens,gfmG);
        fi;
      fi;
    fi;
    i:=i+1;
  od;
end;;

D972B4SLoggedOnePassShard := function(mG,r0)
  local fmG,gfmG,invrules,relators,base,rules,n,total,start,stop,pairno,
    ii,jj,status;
  D972B4SStartRuntime:=Runtime();
  if not IsBound(D972B4SState.active) then
    D972B4SState.active:=false;
  fi;
  if not IsBound(D972B4SState.epoch) then D972B4SState.epoch:=0; fi;
  if Length(r0)>D972B4SMaxRules then
    Error("d972 shard IdRel: input rule cap");
  fi;
  ## Freeze the epoch's base and retain the accumulated rules.  An accepted
  ## rule changes the caller's input length, but it must not renumber or reset
  ## the n^2 cursor in the middle of this epoch.
  if not D972B4SState.active or
     not IsBound(D972B4SState.frozen_rules) or
     not IsBound(D972B4SState.accum_rules) or
     r0<>D972B4SState.accum_rules then
    D972B4SResetEpoch(r0);
  fi;
  base:=D972B4SState.frozen_rules;
  rules:=D972B4SState.accum_rules;
  if Length(base)>D972B4SMaxRules then
    Error("d972 shard IdRel: frozen rule cap");
  fi;
  fmG:=FreeGroupOfPresentation(mG);
  gfmG:=GeneratorsOfGroup(fmG);
  D972B4SGeneratorCount:=QuoInt(Length(gfmG),2);
  invrules:=InverseRulesOfPresentation(mG);
  relators:=GroupRelatorsOfPresentation(mG);
  n:=D972B4SState.rule_count;
  if n=0 then Error("d972 shard IdRel: empty frozen rule base"); fi;
  total:=n*n;
  if D972B4SState.next_pair>total then
    Sort(rules,BetterLoggedRuleByReductionOrLength);
    D972B4SState.accum_rules:=rules;
    D972B4SState.active:=false;
    D972B4SWriteCursor(n,"COMPLETE");
    return rules;
  fi;
  start:=D972B4SState.next_pair;
  stop:=Minimum(total,start+D972B4SShardPairs-1);
  for pairno in [start..stop] do
    D972B4SCheckWall();
    ii:=QuoInt(pairno-1,n)+1; jj:=RemInt(pairno-1,n)+1;
    D972B4SProcessPair(mG,fmG,gfmG,invrules,base,
      base[ii],base[jj],pairno,rules,relators,gfmG);
    D972B4SState.next_pair:=pairno+1;
    D972B4SWriteCursor(n,"SHARD_PROGRESS");
  od;
  status:="SHARD_COMPLETE";
  if D972B4SState.next_pair<=total then
    status:="SHARD_PROGRESS";
  else
    Sort(rules,BetterLoggedRuleByReductionOrLength);
    D972B4SState.accum_rules:=rules;
    D972B4SState.active:=false;
    status:="COMPLETE";
  fi;
  D972B4SWriteCursor(n,status);
  return D972B4SState.accum_rules;
end;;

## v3 never invokes the installed all-pairs operations.  The logged word
## reducer is also locally bounded so the v1 norm stage cannot re-enter the
## crashing upstream nested reducer; a resource failure raises UNKNOWN.
if not IsBound(D972B4ShardMethodsInstalled) then
  InstallMethod(LoggedOnePassKB,
    "d972 B4 deterministic critical-pair shard v3",
    true,[IsMonoidPresentationFpGroup,IsHomogeneousList],10,
    D972B4SLoggedOnePassShard);
  InstallMethod(LoggedRewriteReduce,
    "d972 B4 no bulk rewrite after shard v3",
    true,[IsMonoidPresentationFpGroup,IsHomogeneousList],10,
    function(mG,rules) return ShallowCopy(rules); end);
  InstallMethod(LoggedReduceWordKB,
    "d972 B4 bounded local logged reducer shard v3",
    true,[IsWord,IsHomogeneousList],10,
    function(word,rules)
      local ans;
      ans:=D972B4SLocalLoggedReduceWord(word,rules);
      if ans=fail then
        Error("d972 shard IdRel: UNKNOWN local logged reduction cap");
      fi;
      return ans;
    end);
  D972B4ShardMethodsInstalled:=true;
fi;
