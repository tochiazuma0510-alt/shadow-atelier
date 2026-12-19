#############################################################################
## drophunt_checker_run_v5_emit.g -- item 5.3: emit v3 receipts for the 5
## small calibration windows (both seeds) via search/drophunt_checker_
## producer_v3.g's new DCP3EmitReceipt, for round-trip checker verification.
#############################################################################

Read("search/drophunt_checker_producer_v3.g");;
if LoadPackage("lins") <> true then Error("DV5: LINS load failed"); fi;;

DV5T0 := GAPLIB_WallElapsedMs();;
DV5Search := LowIndexNormalSubgroupsSearch(DCP3B3, 100);;
DV5Nodes := ComputedNormalSubgroups(DV5Search);;
Print("DV5_LINS100 nodes=", Length(DV5Nodes), " elapsed_ms=", GAPLIB_WallElapsedMs()-DV5T0, "\n");;

DV5Targets := [
  rec(bIndex:=96, expKord:=18, expF2:=2, label:="cheap1_fib2"),
  rec(bIndex:=12, expKord:=18, expF2:=3, label:="cheap2_fib3"),
  rec(bIndex:=18, expKord:=18, expF2:=3, label:="cheap3_fib3"),
  rec(bIndex:=3,  expKord:=18, expF2:=3, label:="L3_fib3_K2ingredient"),
  rec(bIndex:=48, expKord:=36, expF2:=2, label:="fib4_kordvalidated")
];;

DV5Emitted := [];;
for DV5Tgt in DV5Targets do
  DV5Matches := Filtered(DV5Nodes, n -> Index(n) = DV5Tgt.bIndex);;
  for DV5Node in DV5Matches do
    DV5L := Grp(DV5Node);;
    DV5Qrec := DCP3BuildWindow(DV5L);;
    if DV5Qrec.K_ord = DV5Tgt.expKord and DV5Qrec.F2 = DV5Tgt.expF2 then
      DV5NodeId := HexSHA256(Concatenation("index=", String(DV5Tgt.bIndex), "\n",
        JoinC(Set(List(GeneratorsOfGroup(DV5L), String)), "\n"), "\n"));;
      for DV5Seed in DCP3Seeds do
        DV5Result := DCP3EvalWindow(DV5Qrec, DV5Seed);;
        DV5OutPath := Concatenation("search/certs/drophunt_checker_v3_receipt_",
          DV5Tgt.label, "_", DV5Seed.name, "_20260829.json");;
        DV5Emit := DCP3EmitReceipt(DV5OutPath, DV5NodeId, DV5Tgt.bIndex,
          DV5Qrec, DV5Seed.name, DV5Seed.codes, DV5Result, 0);;
        Print("DV5_EMIT label=", DV5Tgt.label, " seed=", DV5Seed.name,
          " c_in_K=", DV5Qrec.c_in_K, " path=", DV5Emit.path, "\n");;
        Add(DV5Emitted, DV5Emit.path);;
      od;;
      break;;
    fi;;
  od;;
od;;

Print("DV5_TOTAL_ELAPSED_MS=", GAPLIB_WallElapsedMs()-DV5T0, "\n");;
Print("ALL_DONE\n");;
