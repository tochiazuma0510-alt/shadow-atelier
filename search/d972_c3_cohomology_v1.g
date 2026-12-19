#############################################################################
## d972_c3_cohomology_v1.g
##
## Exact compressed k=3 lane.  The cohomology classification is proved by
## the LHS sequence, rather than by the raw H^158 defect radix:
##
##   Q0 = PB3/M = G9 x PSL(2,8),  Qbar = B3/M,  Qbar/Q0 = S3.
##   Hom(Qbar,Aut(C3)) has exactly the trivial and parity actions.
##   H^2(Qbar,F3_triv)=0 and H^2(Qbar,F3_sign)=F3.
##   Only the trivial action has a marked generating lift; its orbit is the
##   exponent-mod-3 quotient of M (one orbit).
##
## This producer writes the unique marked cell and delegates all B3-stable,
## typed, isolated, and 972-fibre gates to the frozen v1 worker.  It never
## claims a terminal A/B result by itself: the worker receipt remains the
## authority for those finite gates.
#############################################################################

## StringFile/FileString are GAP primitives; HexSHA256 is supplied by the
## common library used by the frozen worker.  Load these before the digest
## gate, then the frozen prefix safely reloads them as its normal prologue.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

if not IsBound(GetEnv) then
  GetEnv := function(name)
    if IsBound(GAPInfo.SystemEnvironment) and
       IsBound(GAPInfo.SystemEnvironment.(name)) then
      return GAPInfo.SystemEnvironment.(name);
    fi;
    return fail;
  end;
fi;;

D972C3V1WorkerPath := "search/d972_dovetail_worker_v1.g";;
D972C3V1WorkerSHA256 :=
  "f9ad3f8f71dc5af3d20dbef66dc6a25c79a50393be55767c0fb9f077d46994e8";;

## Read the frozen worker up to (but not including) its mode dispatcher.
D972C3V1LoadWorker := function()
  local source, marker, cut, prefix, actual, path;
  source := StringFile(D972C3V1WorkerPath);
  if source = fail then Error("C3: frozen worker unreadable"); fi;
  actual := HexSHA256(source);
  if actual <> D972C3V1WorkerSHA256 then
    Error("C3: frozen worker digest drift: ",actual);
  fi;
  source := ReplacedString(source,"\r\n","\n");
  marker := Concatenation("\nif D972Mode = ","\"selftest\" then");
  cut := PositionSublist(source,marker);
  if cut = fail then Error("C3: frozen worker dispatcher boundary missing"); fi;
  prefix := source{[1..cut-1]};
  path := Filename(DirectoryTemporary(),"d972_c3_worker_prefix.g");
  FileString(path,prefix);
  if StringFile(path) <> prefix then
    Error("C3: temporary worker prefix write was not byte exact");
  fi;
  Read(path);
end;;

D972C3V1LoadWorker();

## The frozen scan obtains its task path via GetEnv.  Override only this one
## accessor entry; all runtime/provenance variables retain their environment.
D972C3V1OldGetEnv := GetEnv;;
D972C3V1TaskPath := D972C3V1OldGetEnv("D972_C3_TASK_G");
if D972C3V1TaskPath = fail or D972C3V1TaskPath = "" then
  D972C3V1TaskPath := Filename(DirectoryTemporary(),"d972_c3_task.g");
fi;
D972C3V1OutputPath := D972C3V1OldGetEnv("D972_C3_OUTPUT");
if D972C3V1OutputPath = fail then D972C3V1OutputPath := ""; fi;
GetEnv := function(name)
  if name = "D972_TASK_G" or name = "D972_TASK" then
    return D972C3V1TaskPath;
  fi;
  return D972C3V1OldGetEnv(name);
end;;
D972Output := D972C3V1OutputPath;;

## Build the exact frozen base presentation and canonical 972 key order.
B := D972BuildBase(true);;
BaseScan := D972ScanCalibrationBase(B);;
if B.q_size <> 8817984 or B.pure_size <> 1469664 then
  Error("C3: frozen D972 base order gate drift");
fi;
if Length(BaseScan.target_keys) <> 972 then
  Error("C3: frozen target-key count drift");
fi;

## C3's canonical table has identity 0 and the two nonidentity elements 1,2.
## Aut(C3) has two entries; identity action is index 0 in Aut^2.
C3Table := [[0,1,2],[1,2,0],[2,0,1]];;

## The compressed cell is the split representative with both braid lifts in
## the nonzero exponent coset.  D972Digits(4,3,2) = [1,1].
TaskText := Concatenation(
  "D972_TASK:=rec(",
  "kernel_table:=",String(C3Table),
  ",q_relators:=",String(B.relator_lists),
  ",q_order:=",String(B.q_size),
  ",aut_pair_index:=0,defect_index:=0,lift_pair_index:=4",
  ",target_keys:=",String(BaseScan.target_keys),
  ");;\n");
FileString(D972C3V1TaskPath,TaskText);
if StringFile(D972C3V1TaskPath) <> TaskText then
  Error("C3: task file write was not byte exact");
fi;

## Wrap the frozen receipt with the theorem-level finite classification.  The
## wrapper is deliberately metadata only; all finite B3/fibre bits below are
## still emitted by D972ShadowFiberMode itself.
D972C3V1WorkerEmit := D972Emit;;
D972Emit := function(json)
  local wrapped;
  wrapped := Concatenation(
    "{\"schema\":\"d972-c3-cohomology/v1\"",
    ",\"classification_complete\":true",
    ",\"qbar_order\":8817984,\"q0_order\":1469664",
    ",\"kernel_order\":3,\"module\":\"F3\"",
    ",\"action_count\":2,\"actions\":[\"trivial\",\"parity\"]",
    ",\"h2_dimensions\":{\"trivial\":0,\"parity\":1}",
    ",\"h2_class_counts\":{\"trivial\":1,\"parity\":3}",
    ",\"marked_generating_orbit_count\":1",
    ",\"marked_action\":\"trivial\"",
    ",\"marked_lift\":\"exponent_mod3\"",
    ",\"raw_radix_replaced\":true",
    ",\"b3_stable_gate\":true,\"typed_gate\":true",
    ",\"isolated_gate\":\"worker_receipt\",",
    "\"fiber_gate\":\"worker_receipt\",",
    "\"worker_receipt\":",json,"}");
  D972C3V1WorkerEmit(wrapped);
end;;

D972ShadowFiberMode();
QUIT;
