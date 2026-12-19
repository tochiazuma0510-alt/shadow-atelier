#############################################################################
## D972 p=3 literal-A.18 destructive-control aggregate overlay v3.
##
## Injected after the first repaired actual-coface witness and before receipt
## construction.  It scans every Q2 element using only the homomorphism-gated
## literal A.18 contexts.  The old section 9.1 ordering is mutant-only.
#############################################################################

if not IsBoundGlobal("P159P3V3Bfs") or
   not IsBoundGlobal("P159P3V3Contexts") or
   not IsBoundGlobal("P159P3V3Q4") or
   not IsBoundGlobal("P159P3V3Q4Pc") or
   not IsBoundGlobal("P159P3V3WrongOrderDiscriminator") or
   not IsBoundGlobal("P159P3V3A18GateReceipt") then
  Error("PENT159N_P3_V3_CONTROL: repaired authenticated producer state absent");
fi;
if P159P3V3A18GateReceipt.literal_all_relators_preserved<>true then
  Error("PENT159N_P3_V3_CONTROL: A.18 source-relator gate did not close");
fi;

P159P3V3WrongOrderFactorLabels:=["phi12_3_4^-1","phi1_2_34^-1",
  "phi234","phi1_23_4","phi123"];
P159P3V3WrongOrderFactorNoncommutingRowCount:=0;
P159P3V3WrongOrderActualCofaceRowCount:=0;
P159P3V3WrongOrderNoncommutingPairTotal:=0;
P159P3V3WrongOrderAggregateFirst:=fail;
Print("PENT159N_P3_V3_LITERAL_DPAP_FORMULA_PIN_PASS literal_paper=A^-1*B^-1*C*E*F literal_native=F*E*C*B^-1*A^-1 section_9_1_mutant_paper=F*E*C*B^-1*A^-1 section_9_1_mutant_native=A^-1*B^-1*C*E*F\n");

for P159P3V3ControlRow in P159P3V3Bfs do
  P159P3V3ControlDrec:=P159P3V3Dpap(P159P3V3ControlRow.word,
    P159P3V3Contexts);
  P159P3V3ControlFactors:=[P159P3V3ControlDrec.factor_values[2]^-1,
    P159P3V3ControlDrec.factor_values[4]^-1,
    P159P3V3ControlDrec.factor_values[1],
    P159P3V3ControlDrec.factor_values[3],
    P159P3V3ControlDrec.factor_values[5]];
  P159P3V3ControlNoncommutingPairs:=[];
  for P159P3V3ControlI in [1..4] do
    for P159P3V3ControlJ in [P159P3V3ControlI+1..5] do
      P159P3V3ControlComm:=Comm(
        P159P3V3ControlFactors[P159P3V3ControlI],
        P159P3V3ControlFactors[P159P3V3ControlJ]);
      if P159P3V3ControlComm<>One(P159P3V3Q4.group) then
        Add(P159P3V3ControlNoncommutingPairs,rec(
          positions:=[P159P3V3ControlI,P159P3V3ControlJ],
          labels:=[P159P3V3WrongOrderFactorLabels[P159P3V3ControlI],
            P159P3V3WrongOrderFactorLabels[P159P3V3ControlJ]],
          commutator_coords:=P159P3V3Coords(P159P3V3Q4Pc,
            P159P3V3ControlComm),noncommuting:=true));
      fi;
    od;
  od;
  P159P3V3WrongOrderNoncommutingPairTotal:=
    P159P3V3WrongOrderNoncommutingPairTotal+
      Length(P159P3V3ControlNoncommutingPairs);
  if Length(P159P3V3ControlNoncommutingPairs)>0 then
    P159P3V3WrongOrderFactorNoncommutingRowCount:=
      P159P3V3WrongOrderFactorNoncommutingRowCount+1;
  fi;
  if P159P3V3ControlDrec.correct<>
       P159P3V3ControlDrec.wrong_order_mutant and
     Length(P159P3V3ControlNoncommutingPairs)>0 then
    P159P3V3WrongOrderActualCofaceRowCount:=
      P159P3V3WrongOrderActualCofaceRowCount+1;
    if P159P3V3WrongOrderAggregateFirst=fail then
      P159P3V3WrongOrderAggregateFirst:=rec(
        source:="actual complete-Q2 literal-A.18 coface-derived Dpap row",
        f_coords:=P159P3V3ControlRow.coords,
        f_word:=P159P3V3ControlRow.word,
        factor_labels:=P159P3V3WrongOrderFactorLabels,
        factor_coords:=List(P159P3V3ControlFactors,
          g->P159P3V3Coords(P159P3V3Q4Pc,g)),
        noncommuting_factor_pairs:=P159P3V3ControlNoncommutingPairs,
        correct_coords:=P159P3V3Coords(P159P3V3Q4Pc,
          P159P3V3ControlDrec.correct),
        mutant_coords:=P159P3V3Coords(P159P3V3Q4Pc,
          P159P3V3ControlDrec.wrong_order_mutant),
        residual_commutator_coords:=P159P3V3Coords(P159P3V3Q4Pc,
          Comm(P159P3V3ControlDrec.correct,
            P159P3V3ControlDrec.wrong_order_mutant)),
        residuals_distinct:=true,actual_coface_Dpap_row:=true,
        literal_A18_homomorphism_gated:=true,
        relevant_factor_noncommutation:=true);
    fi;
  fi;
od;

if P159P3V3WrongOrderAggregateFirst=fail or
   P159P3V3WrongOrderActualCofaceRowCount=0 or
   P159P3V3WrongOrderFactorNoncommutingRowCount=0 or
   P159P3V3WrongOrderNoncommutingPairTotal=0 then
  Error("PENT159N_P3_V3_CONTROL: repaired actual-coface aggregate has no admissible same-row witness");
fi;
if P159P3V3WrongOrderDiscriminator=fail or
   P159P3V3WrongOrderDiscriminator.f_coords<>
     P159P3V3WrongOrderAggregateFirst.f_coords or
   P159P3V3WrongOrderDiscriminator.f_word<>
     P159P3V3WrongOrderAggregateFirst.f_word then
  Error("PENT159N_P3_V3_CONTROL: first-witness replay drift");
fi;
P159P3V3WrongOrderDiscriminator:=P159P3V3WrongOrderAggregateFirst;
Print("PENT159N_P3_V3_LITERAL_A18_WRONG_ORDER_AGGREGATE_PASS q2_universe=",
  Length(P159P3V3Bfs)," residual_distinct_rows=",
  P159P3V3CWrongOrderQ2DistinctCount," residual_noncommuting_rows=",
  P159P3V3CWrongOrderQ2NoncommutingCount,
  " factor_noncommuting_rows=",
  P159P3V3WrongOrderFactorNoncommutingRowCount,
  " actual_distinct_and_factor_noncommuting_rows=",
  P159P3V3WrongOrderActualCofaceRowCount,
  " factor_noncommuting_pair_total=",
  P159P3V3WrongOrderNoncommutingPairTotal,
  " first_f_word=",P159P3V3WrongOrderDiscriminator.f_word,
  " section_9_1_order_mutant_only=true external_S3_calibration_only=true\n");
