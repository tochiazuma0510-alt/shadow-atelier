#############################################################################
## D972 k=8 relative-extension campaign adapter, version 1.
##
## This is a GHA-only adapter for gap-run.yml.  It fixes k=8 before loading
## the frozen D972 worker, reconstructs the five SmallGroups(8) tables, and
## executes only the requested mixed-radix suffix.  k<=7 is rejected.
##
## The worker is loaded without its final dispatcher so one GAP process can
## process a bounded interval.  Candidate cells are delegated to the frozen
## worker; accepted cells are immediately sent through its exact shadow-fiber
## stage.  A timeout or partial interval is never A or B.
#############################################################################

if LoadPackage("json") <> true then Error("k8 adapter: json package required"); fi;;
if LoadPackage("smallgrp") <> true then Error("k8 adapter: smallgrp package required"); fi;;
Read("search/gaplib_common.g");;

K8Schema := "d972-k8-relative-hunt/v1";;
K8Universe := "B3-stable-marked-extensions-over-Q0-k8-complete/v1";;
K8Campaign := "d972-roof-A-semidecision-k8-v1";;
K8InputPath := "search/certs/d972_b4_p2_magnus_input_v2_20260816.json";;
K8InputSHA := "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";;
K8RelatorSHA := "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e";;
K8TargetSHA := "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62";;
K8QOrder := 8817984;;
K8RelatorCount := 158;;
K8TargetCount := 972;;
K8Labels := ["C8","C4xC2","C2^3","D8","Q8"];;
K8ExpectedAut := [4,8,168,8,24];;

K8String := function(s)
  return Concatenation("\"",ReplacedString(ReplacedString(s,"\\","\\\\"),"\"","\\\""),"\"");
end;;
K8Json := function(x)
  local xs,i;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then return K8String(x); fi;
  if IsList(x) then
    xs:=List([1..Length(x)],i->K8Json(x[i]));
    return Concatenation("[",JoinC(xs,","),"]");
  fi;
  Error("k8 adapter: unsupported JSON value");
end;;

K8TableFromGroup := function(G)
  local e,rest,labels,tbl,a,b;
  e:=Identity(G); rest:=Filtered(Elements(G),x->x<>e); SortBy(rest,String);
  labels:=Concatenation([e],rest);
  tbl:=[];
  for a in labels do Add(tbl,List(labels,b->Position(labels,a*b)-1)); od;
  return tbl;
end;;

K8Relabel := function(tbl,p)
  local n,pinv,out,a,b;
  n:=Length(tbl); pinv:=List([1..n],i->Position(p,i-1)-1);
  out:=List([1..n],i->List([1..n],j->0));
  for a in [0..n-1] do for b in [0..n-1] do
    out[p[a+1]+1][p[b+1]+1]:=p[tbl[a+1][b+1]+1];
  od; od;
  return out;
end;;

K8Canonical := function(tbl)
  local best,p,moved;
  best:=fail;
  for p in PermutationsList([1..7]) do
    p:=Concatenation([0],List(p,x->x));
    moved:=K8Relabel(tbl,p);
    if best=fail or Concatenation(moved)<Concatenation(best) then best:=moved; fi;
  od;
  return best;
end;;

K8AutCount := function(tbl)
  local count,p,a,b;
  count:=0;
  for p in PermutationsList([1..7]) do
    p:=Concatenation([0],List(p,x->x));
    if ForAll([0..7],a->ForAll([0..7],b->
      p[tbl[a+1][b+1]+1]=tbl[p[a+1]+1][p[b+1]+1])) then count:=count+1; fi;
  od;
  return count;
end;;

K8LoadInput := function()
  local raw,obj,rels,targets;
  raw:=StringFile(K8InputPath);
  if raw=fail or HexSHA256(raw)<>K8InputSHA then Error("k8 adapter: input SHA drift"); fi;
  obj:=JsonStringToGap(raw);
  rels:=obj.all_relators; targets:=obj.target_keys;
  if Length(rels)<>K8RelatorCount or Length(targets)<>K8TargetCount or
     Length(Set(targets))<>K8TargetCount then Error("k8 adapter: input counts drift"); fi;
  Sort(targets);
  return rec(relators:=rels,targets:=targets);
end;;

K8Group := function(label)
  local groups,G,i,id,tbl,ct,ac;
  groups:=AllSmallGroups(8);
  for i in [1..Length(groups)] do
    G:=groups[i]; id:=IdGroup(G);
    if id[2]=Position(K8Labels,label) then
      tbl:=K8Canonical(K8TableFromGroup(G)); ac:=K8AutCount(tbl);
      if ac<>K8ExpectedAut[Position(K8Labels,label)] then
        Error("k8 adapter: Aut(H) count drift for ",label);
      fi;
      return rec(group:=G,table:=tbl,aut_count:=ac,label:=label,h_index:=Position(K8Labels,label)-1);
    fi;
  od;
  Error("k8 adapter: SmallGroups(8) label missing ",label);
end;;

K8Radix := function(ac)
  local d;
  d:=8^K8RelatorCount;
  return rec(k:=8,relator_count:=K8RelatorCount,automorphism_count:=ac,
    automorphism_pair_count:=ac^2,defect_count:=d,lift_pair_count:=64,
    cell_count:=ac^2*d*64);
end;;

K8Cursor := function(flat,R)
  local q,l,d;
  l:=R.lift_pair_count; d:=R.defect_count; q:=QuoInt(flat,l);
  return rec(aut_pair_index:=QuoInt(q,d),defect_index:=q mod d,lift_pair_index:=flat mod l);
end;;

K8Balanced := function(R,count,index)
  local q,r,start,stop;
  if count<1 or index<0 or index>=count then Error("k8 adapter: shard coordinate"); fi;
  q:=QuoInt(R.cell_count,count); r:=R.cell_count mod count;
  start:=index*q+Minimum(index,r); stop:=start+q;
  if index<r then stop:=stop+1; fi;
  if start>=stop then Error("k8 adapter: empty shard"); fi;
  return [start,stop];
end;;

K8GapTask := function(path,cell,flat,source,R,data)
  local cur,parts,task;
  cur:=K8Cursor(flat,R);
  task:=Concatenation("D972_TASK:=rec(",
    "schema:=",K8String(K8Schema),",campaign_id:=",K8String(K8Campaign),
    ",universe_id:=",K8String(K8Universe),",input_digest:=",K8String(K8InputSHA),
    ",k:=8,h_index:=",String(cell.h_index),",aut_count:=",String(cell.aut_count),
    ",aut_pair_index:=",String(cur.aut_pair_index),",defect_index:=",String(cur.defect_index),
    ",lift_pair_index:=",String(cur.lift_pair_index),",candidate_index:=",String(flat),
    ",flat_index:=",String(flat),",q_order:=",String(K8QOrder),
    ",kernel_table:=",K8Json(cell.table),",q_relators:=",K8Json(data.relators),
    ",target_keys:=",K8Json(data.targets),",smallgroups_complete:=true,
    ",calibration_only:=false);;");
  WriteFile(path,task);;
end;;

## Override the process-environment accessor while loading the worker.  The
## generic gap-run preamble remains quote-safe GAP assignments only.
K8RealGetEnv:=GetEnv;; K8CurrentTask:="";; K8WorkerMode:="candidate";;
GetEnv:=function(name)
  if name="D972_MODE" or name="D972_WORKER_MODE" then return K8WorkerMode; fi;
  if name="D972_TASK_G" or name="D972_TASK" then return K8CurrentTask; fi;
  if name="D972_OUT" or name="D972_WORKER_OUTPUT" then return K8CurrentOutput; fi;
  if name="D972_UNIVERSE_ID" then return K8Universe; fi;
  if name="D972_INPUT_DIGEST" then return K8InputSHA; fi;
  if name="D972_TASK_DIGEST" then return ""; fi;
  return K8RealGetEnv(name);
end;;

K8LoadWorkerNoDispatch:=function()
  local source,marker,pos,dir,path,prefix;
  source:=StringFile("search/d972_dovetail_worker_v2.g");
  marker:="D972V2Dispatch();\nQUIT;"; pos:=PositionSublist(source,marker);
  if pos=fail then Error("k8 adapter: worker dispatch boundary drift"); fi;
  prefix:=source{[1..pos-1]}; dir:=DirectoryTemporary();
  path:=Filename(dir,"d972_k8_worker_library.g"); FileString(path,prefix); Read(path);
end;;

K8Run:=function()
  local label,count,index,cell,R,span,data,dir,task,raw,flat,out,shadow,accepted,
        rows,rowJson,zeroFound,complete,summary;
  if not IsBound(K8_GROUP) or not IsString(K8_GROUP) then Error("k8 adapter: K8_GROUP required"); fi;
  label:=K8_GROUP; cell:=K8Group(label); R:=K8Radix(cell.aut_count);
  count:=K8_SHARD_COUNT; index:=K8_SHARD_INDEX; span:=K8Balanced(R,count,index);
  data:=K8LoadInput(); dir:=DirectoryTemporary(); rows:=[]; zeroFound:=false; complete:=true;
  task:=Filename(dir,"d972_k8_current_task.g");
  ## The first task is written before loading the worker, which binds the
  ## worker's task metadata.  Later cells replace that metadata explicitly.
  K8GapTask(task,cell,span[1],data,R,data); K8CurrentTask:=task;
  K8CurrentOutput:=Filename(dir,"d972_k8_bootstrap.json");; K8LoadWorkerNoDispatch();
  for flat in [span[1]..span[2]-1] do
    K8GapTask(task,cell,flat,data,R,data); K8CurrentTask:=task;
    Read(task); D972V2TaskMeta:=D972_TASK; D972V2TaskDigest:=HexSHA256(StringFile(task));
    D972Mode:="candidate"; K8WorkerMode:="candidate";
    out:=Concatenation("ci/out/d972_k8_",label,"_",String(flat),"_candidate.json");
    K8CurrentOutput:=out; D972Output:=out; D972V1CandidateMode();
    raw:=StringFile(out); if raw=fail then Error("k8 adapter: candidate output missing"); fi;
    accepted:=PositionSublist(raw,"\"accepted_count\":1")<>fail; shadow:="null";
    if accepted then
      D972Mode:="shadow-fiber"; K8WorkerMode:="shadow-fiber";
      shadow:=Concatenation("ci/out/d972_k8_",label,"_",String(flat),"_shadow.json");
      K8CurrentOutput:=shadow; D972Output:=shadow; D972V1ShadowFiberMode();
      raw:=StringFile(shadow);
      if PositionSublist(raw,"\"campaign_stop_first_empty_fiber\":true")<>fail then zeroFound:=true; fi;
    fi;
    rowJson:=Concatenation("{\"flat_index\":",String(flat),",\"candidate\":",
      K8String(out),",\"accepted\":",K8Json(accepted),",\"shadow\":",K8Json(shadow),"}");
    Add(rows,rowJson);
  od;
  summary:=Concatenation("{\"schema\":",K8String(K8Schema),",\"status\":\"PASS\"",
    ",\"campaign_id\":",K8String(K8Campaign),",\"universe_id\":",K8String(K8Universe),
    ",\"group\":",K8String(label),",\"k\":8,\"shard_count\":",String(count),
    ",\"shard_index\":",String(index),",\"flat_start\":",String(span[1]),
    ",\"flat_stop\":",String(span[2]),",\"row_count\":",String(Length(rows)),
    ",\"complete\":",K8Json(complete),",\"cap_hit\":false,\"zero_fibre\":",
    K8Json(zeroFound),",\"global_b_status\":\"UNKNOWN_NOT_GLOBAL_B\",\"rows\":[",
    JoinC(rows,","),"]}");
  if IsBound(K8_OUTPUT) then WriteFile(K8_OUTPUT,summary);
  else WriteFile("ci/out/d972_k8_relative_hunt.json",summary); fi;
  Print("D972_K8_RELATIVE_HUNT_WRITTEN group=",label," shard=",index,
    " rows=",Length(rows)," zero_fibre=",zeroFound," global_B=UNKNOWN_NOT_GLOBAL_B\n");
end;;

if IsBound(D972_K8_SELFTEST) and D972_K8_SELFTEST=true then
  for K8I in [1..5] do K8C:=K8Group(K8Labels[K8I]);; if K8C.aut_count<>K8ExpectedAut[K8I] then Error("k8 selftest Aut"); fi; od;
  Print("D972_K8_RELATIVE_HUNT_GAP_SELFTEST_PASS groups=5 k=8 relators=158 targets=972\n");
else
  if not IsBound(K8_GROUP) or not IsBound(K8_SHARD_COUNT) or not IsBound(K8_SHARD_INDEX) then
    Error("k8 adapter: set K8_GROUP, K8_SHARD_COUNT, K8_SHARD_INDEX in preamble");
  fi;
  K8Run();
fi;
