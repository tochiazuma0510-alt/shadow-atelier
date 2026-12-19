#############################################################################
## d972_cm_fibre_completeness_producer_v1.g
##
## FRAME=B4_PROPER_CM.  Producer for the fail-closed completeness gates in
## Sol/Luna task 159c, authorized by mail 159e.  This source deliberately does
## not Read() any search/checker helper.  Its only mathematical input is the
## pinned immutable JSON corpus listed below.
##
## This version establishes the marked quotient/deletion binding and measures
## the source/target F2 reduction kernel before any pentagon scan.  It never
## assumes that the old 27-word coarse-q3 correction kernel is a C_M fibre.
#############################################################################

if LoadPackage("json") <> true then
  Error("159e CM producer: GAP json package unavailable");
fi;;

CMFrame := "B4_PROPER_CM";;
CMSchema := "d972-cm-fibre-completeness-producer/v1";;
CMOutput := "search/certs/d972_cm_fibre_completeness_producer_v1_20260823.json";;
if IsBound(CM_OUTPUT) then CMOutput := CM_OUTPUT; fi;;

CMQ3Path := "ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json";;
CMQ3Sha := "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72";;
CMWordsPath := "search/certs/d972_b4_word_key_artifact_v1_20260816.json";;
CMWordsSha := "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
CMMapsPath := "search/certs/d972_b4_marity_reduction_maps_v1.json";;
CMMapsSha := "6bab29852ec35210abe7bfc46e68c5457abc76653af3778921a71be8256dbfc2";;
CMPhase2bPath := "search/certs/d972_phase2b_nonsplit_v1_20260813.json";;
CMPhase2bSha := "648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9";;
CMPhase2bCheckPath := "search/certs/d972_phase2b_nonsplit_v1_check_20260813.json";;
CMPhase2bCheckSha := "90db0fc500eb44bd905059d7a00dfaf4920c8c9890ed151d773141456fd059bb";;
CMPaperPath := "papers/2008.00066-what-are-gt-shadows.pdf";;
CMPaperSha := "c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33";;
CMFormulaSha := "b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef";;

CMJoin := function(xs, sep)
  local out, i;
  if Length(xs) = 0 then return ""; fi;
  out := xs[1];;
  for i in [2..Length(xs)] do out := Concatenation(out, sep, xs[i]); od;
  return out;
end;;

CMJson := function(x)
  local names, parts, i;
  if x = fail then return "null"; fi;
  if IsBool(x) then if x then return "true"; else return "false"; fi; fi;
  if IsInt(x) or IsRat(x) then return String(x); fi;
  if IsString(x) then
    return Concatenation("\"", ReplacedString(ReplacedString(x,"\\","\\\\"),
      "\"","\\\""), "\"");
  fi;
  if IsRecord(x) then
    names := Set(RecNames(x));;
    parts := List(names, i -> Concatenation(CMJson(i), ":", CMJson(x.(i))));;
    return Concatenation("{", CMJoin(parts, ","), "}");
  fi;
  if IsList(x) then return Concatenation("[", CMJoin(List(x, CMJson), ","), "]"); fi;
  Error("159e CM producer: unsupported JSON value");
end;;

CMWrite := function(path, obj)
  local stream;
  stream := OutputTextFile(path, false);;
  if stream = fail then Error("159e CM producer: cannot open output"); fi;
  SetPrintFormattingStatus(stream, false);;
  PrintTo(stream, CMJson(obj), "\n");;
  CloseStream(stream);;
end;;

CMReadPinned := function(path, sha, label)
  local raw;
  raw := StringFile(path);;
  if raw = fail then Error("159e CM producer: missing ", label); fi;
  if HexSHA256(raw) <> sha then Error("159e CM producer: SHA drift ", label); fi;
  return rec(path := path, bytes := Length(raw), sha256 := sha,
    object := JsonStringToGap(raw));
end;;

CMPinFile := function(path, sha, label)
  local raw;
  raw := StringFile(path);;
  if raw = fail then Error("159e CM producer: missing ", label); fi;
  if HexSHA256(raw) <> sha then Error("159e CM producer: SHA drift ", label); fi;
  return rec(path := path, bytes := Length(raw), sha256 := sha);
end;;

CMPerm := function(row, degree)
  if Length(row) <> degree or Set(row) <> [1..degree] then
    Error("159e CM producer: invalid permutation row");
  fi;
  return PermList(row);
end;;

CMEval := function(word, marks)
  local out, letter;
  out := One(marks[1]);;
  for letter in word do
    if not IsInt(letter) or letter = 0 or AbsInt(letter) > Length(marks) then
      Error("159e CM producer: invalid marked word");
    fi;
    if letter > 0 then out := out * marks[letter];
    else out := out * marks[-letter]^-1; fi;
  od;
  return out;
end;;

CMReduce := function(word)
  local out, letter;
  out := [];;
  for letter in word do
    if not IsInt(letter) or letter = 0 then
      Error("159e CM producer: invalid free word");
    fi;
    if Length(out) > 0 and out[Length(out)] = -letter then
      Remove(out);
    else
      Add(out, letter);
    fi;
  od;
  return out;
end;;

CMInvWord := function(word)
  return CMReduce(List(Reversed(word), x -> -x));
end;;

CMSignedFpWord := function(word)
  local ext, out, i, generator, exponent, j;
  ext := ExtRepOfObj(word);; out := [];; i := 1;;
  while i <= Length(ext) do
    generator := ext[i];; exponent := ext[i+1];;
    if exponent > 0 then
      for j in [1..exponent] do Add(out, generator); od;
    elif exponent < 0 then
      for j in [1..-exponent] do Add(out, -generator); od;
    fi;
    i := i + 2;;
  od;
  return CMReduce(out);
end;;

CMPaperProduct := function(values)
  local out, i;
  if Length(values) = 0 then Error("159e CM producer: empty paper product"); fi;
  out := One(values[1]);;
  for i in Reversed([1..Length(values)]) do out := out * values[i]; od;
  return out;
end;;

CMPentagonResidual := function(values)
  if Length(values) <> 5 then Error("159e CM producer: pentagon width drift"); fi;
  return CMPaperProduct([CMPaperProduct([values[5],values[3]])^-1,
    values[2],values[4],values[1]]);
end;;

CMForwardProduct := function(values)
  local out, value;
  if Length(values) = 0 then Error("159e CM producer: empty forward product"); fi;
  out := One(values[1]);;
  for value in values do out := out * value; od;
  return out;
end;;

CMPermRow := function(p, degree)
  return List([1..degree], i -> i^p);
end;;

CMRestrict := function(p, offset, size)
  local row, i;
  row := [];;
  for i in [1..size] do row[i] := (offset + i)^p - offset; od;
  if Set(row) <> [1..size] then
    Error("159e CM producer: requested block does not close");
  fi;
  return PermList(row);
end;;

CMAssertRelators := function(relators, marks, label)
  local rel;
  for rel in relators do
    if not IsOne(CMEval(rel, marks)) then
      Error("159e CM producer: relator failure ", label);
    fi;
  od;
end;;

CMMain := function()
  local started, q3pin, wordpin, mapspin, p2pin, p2cpin, paperpin,
    q3, words, formulas, q0rows, q4rows, q0xy, q0pb3, q4marks,
    d43, sourceRelators, targetRelators, strand, gen, expected,
    actualP, actualG, expectedP, expectedG, deletionRows, bindingDigest,
    cmOrd, mOrd, classMap, sourceClass, targetClass, inc, hx, hy,
    sourceF2, targetF2, reduction, kernel, sourceOrder, targetOrder,
    kernelOrder, fibreGate, status, firstMissing, receipt, canonicalRows,
    keyDigest, row, rowIds, targetWordValues, value, rowIndex,
    oldCorrectionCount, oldCorrectionDigest;

  started := Runtime();;
  Print("CM159E_PHASE pins FRAME=", CMFrame, "\n");;
  q3pin := CMReadPinned(CMQ3Path, CMQ3Sha, "q3 artifact");;
  wordpin := CMReadPinned(CMWordsPath, CMWordsSha, "972 word-key artifact");;
  mapspin := CMReadPinned(CMMapsPath, CMMapsSha, "four deletion receipt");;
  p2pin := CMReadPinned(CMPhase2bPath, CMPhase2bSha, "phase2b receipt");;
  p2cpin := CMReadPinned(CMPhase2bCheckPath, CMPhase2bCheckSha,
    "phase2b checker receipt");;
  paperpin := CMPinFile(CMPaperPath, CMPaperSha, "paper PDF");;
  q3 := q3pin.object;; words := wordpin.object;; formulas := q3.formulas;;
  if q3.schema <> "d972-b345-q-chief/v1" or
     q3.formula_sha256 <> CMFormulaSha or
     words.schema <> "d972-b4-word-key-artifact/v1" or words.count <> 972 or
     mapspin.object.schema <> "d972-b4-marity-reduction-maps/v1" or
     mapspin.object.status <> "PROVED_BY_CANONICAL_STRAND_FORGETTING" or
     p2pin.object.schema <> "d972_phase2b_nonsplit/v1" or
     p2cpin.object.schema <> "d972_phase2b_nonsplit_check/v1" or
     p2cpin.object.all_checks_true <> true then
    Error("159e CM producer: pinned schema/semantic gate failed");
  fi;
  if words.source_target_key_digest <>
       "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62" or
     words.frozen_tuple_sha256 <>
       "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91" or
     words.canonical_bytes_sha256 <>
       "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930" then
    Error("159e CM producer: frozen 972 digest gate failed");
  fi;

  Print("CM159E_PHASE quotient_binding FRAME=", CMFrame, "\n");;
  q0rows := q3.coarse_models.Q0.marked_permutations;;
  q4rows := q3.coarse_models.Q4.marked_permutations;;
  if Length(q0rows) <> 2 or Length(q4rows) <> 6 then
    Error("159e CM producer: marked generator width drift");
  fi;
  q0xy := List(q0rows, r -> CMPerm(r, 36));;
  ## M contains c=x23*x12*x13, so the pinned PB3/M marking is X,Z,Y with
  ## Z=(Y*X)^-1.  This is replayed here rather than imported from a helper.
  q0pb3 := [q0xy[1], (q0xy[2]*q0xy[1])^-1, q0xy[2]];;
  q4marks := List(q4rows, r -> CMPerm(r, 144));;
  sourceRelators := formulas.presentations.PB3.relations;;
  targetRelators := formulas.presentations.PB4.relations;;
  CMAssertRelators(sourceRelators, q0pb3, "PB3/M");;
  CMAssertRelators(targetRelators, q4marks, "PB4/Q4");;
  d43 := formulas.deletions_4_3;;
  if Length(d43) <> 4 then Error("159e CM producer: deletion width drift"); fi;
  deletionRows := [];;
  for strand in [1..4] do
    for gen in [1..6] do
      expected := CMEval(d43[strand][gen], q0pb3);;
      expectedP := CMRestrict(expected, 0, 9);;
      expectedG := CMRestrict(expected, 9, 27);;
      actualP := CMRestrict(q4marks[gen], 9*(strand-1), 9);;
      actualG := CMRestrict(q4marks[gen], 36+27*(strand-1), 27);;
      if actualP <> expectedP or actualG <> expectedG then
        Error("159e CM producer: joint deletion block mismatch");
      fi;
      Add(deletionRows, [strand, gen,
        List([1..9], i -> i^actualP), List([1..27], i -> i^actualG)]);
    od;
  od;
  bindingDigest := HexSHA256(CMJson(rec(
    convention := formulas.convention,
    PB3_relators := sourceRelators,
    PB4_relators := targetRelators,
    deletions_4_3 := d43,
    replayed_blocks := deletionRows,
    Q0_marked := q0rows,
    Q4_marked := q4rows)));

  cmOrd := Order(q4marks[1]);;
  mOrd := Order(q0pb3[1]);;
  if cmOrd mod mOrd <> 0 then
    Error("159e CM producer: C_M_ord does not reduce to M_ord");
  fi;
  classMap := [];;
  for sourceClass in [0..cmOrd-1] do
    targetClass := sourceClass mod mOrd;;
    Add(classMap, [sourceClass, targetClass]);
  od;

  ## Standard endpoint inclusion PB3 -> PB4 is coface slot 4, the fifth row.
  inc := formulas.cofaces_3_4[5];;
  hx := CMEval(inc[1], q4marks);;
  hy := CMEval(inc[3], q4marks);;
  sourceF2 := Group(hx, hy);;
  targetF2 := Group(q0xy);;
  Print("CM159E_PHASE f2_orders FRAME=", CMFrame, "\n");;
  sourceOrder := Size(sourceF2);;
  targetOrder := Size(targetF2);;
  reduction := GroupHomomorphismByImages(sourceF2, targetF2,
    [hx,hy], q0xy);;
  if reduction = fail or Size(Image(reduction)) <> targetOrder then
    Error("159e CM producer: natural F2 reduction is not a proved epimorphism");
  fi;
  kernel := Kernel(reduction);;
  kernelOrder := Size(kernel);;
  if sourceOrder <> targetOrder * kernelOrder then
    Error("159e CM producer: F2 kernel order accounting failed");
  fi;

  ## The old 27 records are retained only as a negative comparison universe.
  oldCorrectionCount := Length(q3.correction_fibre.records);;
  oldCorrectionDigest := HexSHA256(CMJson(q3.correction_fibre));;

  ## Freeze all 972 row IDs and their actual target F2 values.  This is a
  ## coverage inventory, not a claim that source fibres have been enumerated.
  rowIds := [];; targetWordValues := [];; rowIndex := 0;;
  for row in words.rows do
    rowIndex := rowIndex + 1;;
    if Length(row) <> 3 or not IsInt(row[1]) or row[1] < 0 or
       row[1] >= mOrd then
      Error("159e CM producer: malformed 972 row");
    fi;
    value := CMEval(row[3], q0xy);;
    Add(rowIds, rec(row_id := rowIndex, m_class := row[1], key := row[2],
      source_word_sha256 := HexSHA256(CMJson(row[3])),
      target_value := List([1..36], i -> i^value)));
    Add(targetWordValues, List([1..36], i -> i^value));
  od;
  if rowIndex <> 972 then Error("159e CM producer: 972 row coverage failed"); fi;
  canonicalRows := HexSHA256(CMJson(rowIds));;
  keyDigest := HexSHA256(CMJson(List(rowIds, r -> r.key)));;

  ## This producer intentionally stops before claiming completeness.  A full
  ## source-fibre receipt needs lossless words for every element of ker(F2
  ## source -> F2/M_F2), plus representative-independence for the ordered
  ## pentagon predicate.  Neither follows from the old 27 q3 corrections.
  fibreGate := rec(
    natural_reduction_surjective := true,
    source_F2_order := String(sourceOrder),
    target_F2_order := String(targetOrder),
    kernel_order := String(kernelOrder),
    old_q3_correction_count := oldCorrectionCount,
    old_q3_correction_digest := oldCorrectionDigest,
    old_27_assumed_complete_CM_fibre := false,
    full_kernel_word_enumeration_executed := false,
    representative_independence_closed := false,
    full_972_fibre_coverage_closed := false);
  status := "UNKNOWN_INCOMPLETE_FIBRE";;
  firstMissing := "LOSSLESS_WORD_ENUMERATION_OF_FULL_NATURAL_F2_REDUCTION_KERNEL";;

  receipt := rec(
    schema := CMSchema,
    FRAME := CMFrame,
    DIR := "NECESSARY_FILTER_ONLY",
    status := status,
    allowed_terminal_token := status,
    first_missing_datum := firstMissing,
    runtime_ms := Runtime()-started,
    pins := rec(q3 := rec(path:=q3pin.path,bytes:=q3pin.bytes,sha256:=q3pin.sha256),
      words972 := rec(path:=wordpin.path,bytes:=wordpin.bytes,sha256:=wordpin.sha256),
      four_deletions := rec(path:=mapspin.path,bytes:=mapspin.bytes,sha256:=mapspin.sha256),
      phase2b := rec(path:=p2pin.path,bytes:=p2pin.bytes,sha256:=p2pin.sha256),
      phase2b_check := rec(path:=p2cpin.path,bytes:=p2cpin.bytes,sha256:=p2cpin.sha256),
      paper_pdf := rec(path:=paperpin.path,bytes:=paperpin.bytes,sha256:=paperpin.sha256)),
    quotient_binding := rec(
      claim := "Q4 is the marked image of PB4 under the four canonical deletions into PB3/M; hence its marked-map kernel is C_M=intersection_i d_i^-1(M), relative to the pinned PB3/M model",
      source_relators_replayed := Length(sourceRelators),
      target_relators_replayed := Length(targetRelators),
      marked_deletion_blocks_replayed := Length(deletionRows),
      kernel_equality_relative_to_pinned_M := true,
      binding_sha256 := bindingDigest),
    congruence_universe := rec(C_M_ord := cmOrd, M_ord := mOrd,
      all_source_m1_classes := [0..cmOrd-1], reduction_map := classMap,
      assumed_18 := false),
    fibre_gate := fibreGate,
    coverage_inventory := rec(row_count := rowIndex,
      frozen_target_key_digest := words.source_target_key_digest,
      frozen_tuple_sha256 := words.frozen_tuple_sha256,
      frozen_canonical_rows_sha256 := words.canonical_bytes_sha256,
      producer_row_inventory_sha256 := canonicalRows,
      producer_key_list_sha256 := keyDigest,
      target_value_list_sha256 := HexSHA256(CMJson(targetWordValues)),
      CLAIM_COVER_1 := false),
    pentagon := rec(executed := false,
      formula := "paper (2.20) ordered five-coface defect",
      formula_manifest_sha256 := CMFormulaSha,
      pass_or_fail_tokens_emitted := false),
    forbidden_promotions := ["FAKE_GT_SHADOW","GENUINE","SURVIVES_DEF_3_12",
      "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE","CM_PENTAGON_PASS_EXISTS",
      "CM_FILTER_BLIND_ON_972"],
    rerun := rec(local_command := ".\\gap.ps1 search\\d972_cm_fibre_completeness_producer_v1.g",
      gha_required_for_next_stage := true,
      next_stage := firstMissing));;
  CMWrite(CMOutput, receipt);;
  Print("CM159E_FINAL FRAME=", CMFrame, " status=", status,
    " C_M_ord=", cmOrd, " M_ord=", mOrd,
    " source_F2_order=", sourceOrder, " target_F2_order=", targetOrder,
    " kernel_order=", kernelOrder, " output=", CMOutput, "\n");;
end;;

CMMain();;
QUIT_GAP(0);
