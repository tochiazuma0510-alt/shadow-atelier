#############################################################################
## D972 corrected pentagon-interleave canary, bounded p=3 outer producer v1.
## Authenticates and executes the standalone mathematical source, then closes
## the nested-Read masked-syntax-error mode with an independent receipt gate.
#############################################################################

P159P3O1MathSource := "search/d972_pent_interleave_canary_p3_math_v1.g";
P159P3O1MathSha :=
  "ecc6a10befc8b37c627a90f29588b7ff4c992f31384642aa22a0fe4d76608c49";
P159P3O1ReceiptPath :=
  "ci/out/d972_pent_interleave_canary_p3_receipt_v1_20260824.json";

P159P3O1MathRaw:=StringFile(P159P3O1MathSource);
if P159P3O1MathRaw=fail or HexSHA256(P159P3O1MathRaw)<>P159P3O1MathSha then
  Error("PENT159N_P3_OUTER_V1: mathematical source missing or SHA drift");
fi;
Print("PENT159N_P3_V1_MATH_SOURCE_PIN_PASS path=",P159P3O1MathSource,
  " bytes=",Length(P159P3O1MathRaw)," sha256=",P159P3O1MathSha,"\n");
Read(P159P3O1MathSource);

## GAP may return from a nested Read after a syntax diagnostic without a
## failing process status.  Require the exact closed receipt state after Read.
if not IsBoundGlobal("P159P3V1Write") or
   not IsBoundGlobal("P159P3V1Receipt") or
   not IsBoundGlobal("P159P3V1Output") then
  Error("PENT159N_P3_OUTER_V1: math source returned without receipt state");
fi;
P159P3O1WriteState:=ValueGlobal("P159P3V1Write");
P159P3O1ReceiptState:=ValueGlobal("P159P3V1Receipt");
P159P3O1OutputState:=ValueGlobal("P159P3V1Output");
if not IsRecord(P159P3O1WriteState) or
   not IsRecord(P159P3O1ReceiptState) or
   P159P3O1OutputState<>P159P3O1ReceiptPath or
   P159P3O1ReceiptState.schema<>"d972-pent-interleave-canary-p3/v1" then
  Error("PENT159N_P3_OUTER_V1: invalid receipt state/schema");
fi;
P159P3O1ReceiptRaw:=StringFile(P159P3O1ReceiptPath);
if P159P3O1ReceiptRaw=fail or
   Length(P159P3O1ReceiptRaw)<>P159P3O1WriteState.bytes or
   HexSHA256(P159P3O1ReceiptRaw)<>P159P3O1WriteState.sha256 then
  Error("PENT159N_P3_OUTER_V1: receipt closed-write/hash mismatch");
fi;
if P159P3O1ReceiptState.quotients.Q2.prime<>3 or
   P159P3O1ReceiptState.quotients.Q2.order_decimal<>"2187" or
   P159P3O1ReceiptState.commutator_instrument.enumerated_count<>
     P159P3O1ReceiptState.commutator_instrument.derived_order or
   P159P3O1ReceiptState.actual_charming_onto_gate.raw_pair_count<>
     P159P3O1ReceiptState.actual_charming_onto_gate.evaluated_count or
   not P159P3O1ReceiptState.destructive_controls.wrong_order_control_requires_actual_coface_row or
   P159P3O1ReceiptState.destructive_controls.wrong_order_external_S3_calibration_accepted_as_pass then
  Error("PENT159N_P3_OUTER_V1: prime/coverage/control receipt gate failed");
fi;
if not (P159P3O1ReceiptState.terminal_token in [
    "PENT159N_P3_ACTUAL_CHARMING_SENSITIVE__P3_COMPLETE",
    "PENT159N_P3_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_COMPLETE",
    "PENT159N_P3_INSTRUMENT_AND_ACTUAL_CHARMING_BLIND__P3_COMPLETE"]) then
  Error("PENT159N_P3_OUTER_V1: unrecognized terminal token");
fi;
Print("PENT159N_P3_V1_OUTER_FINAL_PASS receipt_path=",P159P3O1ReceiptPath,
  " bytes=",P159P3O1WriteState.bytes," sha256=",P159P3O1WriteState.sha256,
  " terminal=",P159P3O1ReceiptState.terminal_token,"\n");
