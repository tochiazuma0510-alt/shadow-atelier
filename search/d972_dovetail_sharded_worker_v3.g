#############################################################################
## d972_dovetail_sharded_worker_v3.g
##
## Versioned single-cell wrapper for the reviewed v2 exact worker.  The
## Python v3 producer owns the disjoint mixed-radix interval; this wrapper
## rejects a malformed/out-of-range v3 task before delegating one cell to the
## pinned v2 worker.  It never treats a heartbeat, cap, or partial process as
## terminal.  The v2 worker's own DMTCP receipt and task digest remain intact.
#############################################################################

D972V3V2WorkerPath := "search/d972_dovetail_worker_v2.g";;
D972V3ExpectedV2WorkerSHA256 :=
  "93d54d70a42ad283d95fed981eb2732ed8c8dd7fb37da5772fd6d486038f69f2";;
D972V3ExpectedUniverse :=
  "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2";;
D972V3ExpectedInputDigest :=
  "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969";;
D972V3V2DmtcpContract :=
  "7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df";;

## GAP 4.13 compatibility accessor; the pinned v2 worker repeats the same
## guard and therefore sees exactly one stable GetEnv implementation.
if not IsBound(GetEnv) then
  GetEnv := function(name)
    if IsBound(GAPInfo.SystemEnvironment) and
       IsBound(GAPInfo.SystemEnvironment.(name)) then
      return GAPInfo.SystemEnvironment.(name);
    fi;
    return fail;
  end;
fi;;

D972V3GetEnv := function(name, fallback)
  local value;
  value := GetEnv(name);
  if value=fail then return fallback; fi;
  return value;
end;;

D972V3RequireHex64 := function(value, label)
  if not IsString(value) or Length(value)<>64 or
     not ForAll([1..Length(value)], i ->
       value[i] in "0123456789abcdef") then
    Error("D972 v3 malformed SHA-256 field: ",label);
  fi;
end;;

D972V3TaskPath := D972V3GetEnv("D972_TASK_G","");;
if D972V3TaskPath="" then Error("D972 v3 task path missing"); fi;
if D972V3GetEnv("D972_DMTCP_ENABLED","0")<>"1" then
  Error("D972 v3 task is not running under DMTCP");
fi;
if D972V3GetEnv("D972_DMTCP_CONTRACT_SHA256","")<>D972V3V2DmtcpContract then
  Error("D972 v3 underlying v2 DMTCP contract mismatch");
fi;
D972V3Contract := D972V3GetEnv("D972_V3_CONTRACT_SHA256","");;
D972V3RequireHex64(D972V3Contract,"D972_V3_CONTRACT_SHA256");

Read(D972V3TaskPath);;
if not IsBound(D972_TASK) then Error("D972 v3 task did not bind D972_TASK"); fi;
D972V3T := D972_TASK;;
if not IsBound(D972V3T.schema) or D972V3T.schema<>"d972-dovetail-shard-task/v3" then
  Error("D972 v3 task schema mismatch");
fi;
if not IsBound(D972V3T.universe_id) or
   D972V3T.universe_id<>D972V3ExpectedUniverse then
  Error("D972 v3 task universe mismatch");
fi;
if not IsBound(D972V3T.input_digest) or
   D972V3T.input_digest<>D972V3ExpectedInputDigest then
  Error("D972 v3 task input digest mismatch");
fi;
for D972V3Name in ["source_state_sha256","handoff_sha256","plan_sha256",
                   "manifest_sha256","table_identity","cursor_sha256"] do
  if not IsBound(D972V3T.(D972V3Name)) then
    Error("D972 v3 task binding absent: ",D972V3Name);
  fi;
od;;
for D972V3Name in ["source_state_sha256","handoff_sha256","plan_sha256",
                   "manifest_sha256","table_identity"] do
  if D972V3Name<>"table_identity" then
    D972V3RequireHex64(D972V3T.(D972V3Name),D972V3Name);
  fi;
od;;

for D972V3Name in ["k","h_index","aut_count","aut_pair_index","defect_index",
                   "lift_pair_index","shard_index","shard_count",
                   "flat_index","flat_start","flat_stop"] do
  if not IsBound(D972V3T.(D972V3Name)) or
     not IsInt(D972V3T.(D972V3Name)) then
    Error("D972 v3 task integer field absent: ",D972V3Name);
  fi;
od;;
if D972V3T.k<1 or D972V3T.h_index<0 or D972V3T.shard_count<1 or
   D972V3T.shard_index<0 or D972V3T.shard_index>=D972V3T.shard_count or
   D972V3T.flat_start<0 or D972V3T.flat_start>=D972V3T.flat_stop or
   D972V3T.flat_index<D972V3T.flat_start or
   D972V3T.flat_index>=D972V3T.flat_stop then
  Error("D972 v3 task interval/index out of range");
fi;
if not IsBound(D972V3T.task_radix) then Error("D972 v3 task radix missing"); fi;
D972V3R := D972V3T.task_radix;;
for D972V3Name in ["automorphism_count","automorphism_pair_count",
                   "defect_count","extension_class_count","lift_pair_count",
                   "cell_count","k","h_index","relator_count"] do
  if not IsBound(D972V3R.(D972V3Name)) or not IsInt(D972V3R.(D972V3Name)) then
    Error("D972 v3 task radix field absent: ",D972V3Name);
  fi;
od;;
if D972V3T.aut_count<>D972V3R.automorphism_count or
   D972V3R.k<>D972V3T.k or D972V3R.h_index<>D972V3T.h_index or
   D972V3R.automorphism_pair_count<>D972V3R.automorphism_count^2 or
   D972V3R.defect_count<>D972V3T.k^D972V3R.relator_count or
   D972V3R.lift_pair_count<>D972V3T.k^2 or
   D972V3R.marked_orbit_count<>D972V3R.lift_pair_count or
   D972V3R.extension_class_count<>
     D972V3R.automorphism_pair_count*D972V3R.defect_count or
   D972V3R.cell_count<>
     D972V3R.extension_class_count*D972V3R.lift_pair_count then
  Error("D972 v3 task radix formula mismatch");
fi;
D972V3A := D972V3T.aut_pair_index;;
D972V3D := D972V3T.defect_index;;
D972V3L := D972V3T.lift_pair_index;;
if D972V3A<0 or D972V3A>=D972V3R.automorphism_pair_count or
   D972V3D<0 or D972V3D>=D972V3R.defect_count or
   D972V3L<0 or D972V3L>=D972V3R.lift_pair_count then
  Error("D972 v3 cursor outside task radix");
fi;
if D972V3T.flat_index<>
   (D972V3A*D972V3R.defect_count+D972V3D)*D972V3R.lift_pair_count+D972V3L then
  Error("D972 v3 flat/cursor mismatch");
fi;
if not IsBound(D972V3T.q_relators) or Length(D972V3T.q_relators)<1 or
   not IsBound(D972V3T.target_keys) or Length(D972V3T.target_keys)<>972 or
   Length(Set(D972V3T.target_keys))<>972 then
  Error("D972 v3 exact q/target task material missing");
fi;
if HexSHA256(StringFile(D972V3V2WorkerPath))<>D972V3ExpectedV2WorkerSHA256 then
  Error("D972 v3 pinned v2 worker source digest drift");
fi;

## The v2 worker reads the same already-digested task and emits its complete
## v2 envelope.  It terminates the GAP process; no wrapper code follows.
Read(D972V3V2WorkerPath);;
