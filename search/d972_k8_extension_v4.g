#############################################################################
## d972_k8_extension_v4.g
##
## GHA-only producer for the exact marked two-generator presentation of
## Q=B3/M.  It is deliberately not a candidate dispatcher.  The frozen
## D972 worker constructs the actual full Q from the K9 and PSL(2,8) marked
## factors and runs IsomorphismFpGroupByGenerators(Q,[s1,s2]); this adapter
## publishes that relator receipt for the independent v4 Python planner.
##
## Do not run this on a local GAP process: the presentation stage is the
## expensive GHA lane and must remain tied to its worker receipt.
#############################################################################

if not IsBound(GetEnv) then
  GetEnv := function(name) return fail; end;
fi;;

K8V4RealGetEnv := GetEnv;;
GetEnv := function(name)
  if name="D972_MODE" or name="D972_WORKER_MODE" then
    return "base-presentation";
  fi;
  if name="D972_DMTCP_ENABLED" then return "0"; fi;
  if name="D972_UNIVERSE_ID" then
    return "B3-stable-marked-extensions-over-full-Q-k8/v4";
  fi;
  if name="D972_INPUT_DIGEST" then
    return "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9";
  fi;
  if K8V4RealGetEnv<>fail then return K8V4RealGetEnv(name); fi;
  return fail;
end;;

K8V4Json := function(x)
  local out,i;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then
    return Concatenation("\"",ReplacedString(
      ReplacedString(x,"\\","\\\\"),"\"","\\\""),"\"");
  fi;
  if IsList(x) then
    out:=List([1..Length(x)],i->K8V4Json(x[i]));
    return Concatenation("[",JoinC(out,","),"]");
  fi;
  Error("k8 v4 JSON value unsupported");
end;;

K8V4Write := function(path, text)
  if path=fail or path="" then
    Error("k8 v4 output path missing (set D972_K8_V4_OUT)");
  fi;
  WriteFile(path,Concatenation(text,"\n"));
end;;

K8V4LoadWorkerPrefix := function()
  local source,marker,pos,dir,path,prefix;
  source:=StringFile("search/d972_dovetail_worker_v2.g");
  if source=fail then Error("k8 v4 worker source missing"); fi;
  marker:=Concatenation("\nD972V2Dispatch();\nQUIT;");
  pos:=PositionSublist(source,marker);
  if pos=fail then Error("k8 v4 worker dispatch boundary drift"); fi;
  prefix:=source{[1..pos-1]};
  dir:=DirectoryTemporary();
  if dir=fail then Error("k8 v4 temporary directory unavailable"); fi;
  path:=Filename(dir,"d972_k8_extension_worker_v4_library.g");
  FileString(path,prefix);
  if StringFile(path)<>prefix then Error("k8 v4 prefix write drift"); fi;
  Read(path);
end;;

K8V4Run := function()
  local out,B,rels,worker,material;
  out:=GetEnv("D972_K8_V4_OUT");
  if out=fail or out="" then out:="ci/out/d972_k8_full_q_relators_v4.json"; fi;
  K8V4LoadWorkerPrefix();
  B:=D972BuildBase(true);
  if B.q_size<>8817984 or Length(B.relator_lists)<>158 then
    Error("k8 v4 full-Q order/relator-count gate failed");
  fi;
  rels:=B.relator_lists;
  if ForAny(rels,w->Length(w)=0 or
      ForAny(w,z->not IsInt(z) or z=0 or AbsInt(z)>2)) then
    Error("k8 v4 worker emitted a non-two-generator relator");
  fi;
  worker:=HexSHA256(StringFile("search/d972_dovetail_worker_v2.g"));
  material:=Concatenation(
    "{\"schema\":\"d972-k8-full-q-relators/v4\"",
    ",\"source_worker\":\"search/d972_dovetail_worker_v2.g\"",
    ",\"worker_sha256\":",K8V4Json(worker),
    ",\"input_digest\":\"c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9\"",
    ",\"q_order\":8817984,\"pure_kernel_order\":1469664",
    ",\"marked_generators\":[1,2],\"q_relator_count\":158",
    ",\"q_relators\":",K8V4Json(rels),
    ",\"fp_relators\":",K8V4Json(rels),
    ",\"q_relators_sha256\":",K8V4Json(HexSHA256(K8V4Json(rels))),
    ",\"presentation_gate\":\"IsomorphismFpGroupByGenerators-marked\"}");
  K8V4Write(out,material);
  Print("D972_K8_EXTENSION_V4_RELATOR_RECEIPT_PASS q_order=8817984 relators=158\n");
end;;

K8V4Run();
QUIT;
