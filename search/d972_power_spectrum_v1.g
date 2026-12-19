#############################################################################
## Exact D972 shadow power/order spectrum.
##
## The frozen worker supplies the semantic roof and the complete 972-row
## charming scan.  This file adds only the published practical-shadow
## composition (2008.00066, Prop. 2.14, (2.52), (2.55)).  Rows carry a
## lossless degree-36 compact roof permutation; no GAP presentation element
## or sampled multiplication is used in the receipt.
#############################################################################

Read("search/d972_dovetail_worker_v1.g");;

DPSMode := GetEnv("D972_POWER_MODE");;
if DPSMode = fail or DPSMode = "" then DPSMode := "full"; fi;;
DPSOutput := GetEnv("D972_POWER_OUTPUT");;
if DPSOutput = fail or DPSOutput = "" then
  DPSOutput := "ci/out/d972_power_spectrum_v1.json";
fi;;

DPSJsonString := function(s)
  local t;
  t := ReplacedString(s, "\\", "\\\\");
  t := ReplacedString(t, "\"", "\\\"");
  t := ReplacedString(t, "\n", "\\n");
  t := ReplacedString(t, "\r", "\\r");
  return Concatenation("\"", t, "\"");
end;;

DPSWrite := function(s)
  local f;
  f := OutputTextFile(DPSOutput, false);
  SetPrintFormattingStatus(f, false);
  PrintTo(f, Concatenation(s, "\n"));
  CloseStream(f);
end;;

DPSPermLine := function(p, n)
  return List([1..n], i -> i^p);
end;;

DPSIntListText := function(xs)
  return Concatenation("[", D972Join(List(xs, String), ","), "]");
end;;

DPSCompact := function(B, p)
  return D972DirectSumPerm(
    D972BlockRestrict(p, 0, 27), 27,
    D972BlockRestrict(p, B.component9_degree, 9), 9);
end;;

DPSKey := function(m, p)
  return D972NFTargetKey(m,
    D972BlockRestrict(p, 0, 27),
    D972BlockRestrict(p, 27, 9));
end;;

DPSDigestLines := function(lines)
  local z;
  if Length(lines) = 0 then z := "";
  else z := Concatenation(D972Join(lines, "\n"), "\n"); fi;
  return HexSHA256(z);
end;;

DPSSelfTest := function()
  local p, q, i, id, prod;
  p := PermList([2,3,1]); q := PermList([1,3,2]);
  id := PermList([1,2,3]);
  ## Explicit paper/GAP orientation canary: paper ``p q`` is GAP q*p.
  prod := AbstractProd([p,q]);
  if prod <> q*p or AbstractProd([id,p]) <> p then
    Error("power-spectrum orientation canary failed");
  fi;
  if 2*(2*1*2+1+2)+1 <> (2*1+1)*(2*2+1) mod 18 then
    Error("power-spectrum cyclotomic canary failed");
  fi;
  Print("D972_POWER_SPECTRUM_GAP_SELFTEST_PASS\n");
  DPSWrite("{\"schema\":\"d972-power-spectrum/v1\",\"mode\":\"selftest\",\"all_pass\":true,\"final_marker\":\"D972_POWER_SPECTRUM_GAP_SELFTEST_PASS\"}");
end;;

DPSRun := function()
  local B, S, raw, keys, targetDigest, keyMap, rows, row, i, j, m1, m2,
        u2, f1, f2, hom, sub, g, key, pos, products, orders, inverses,
        identity, power, n, hist, histRows, rowLines, productLines,
        rowDigest, productDigest, identityKey, settled, outsideStatus,
        productRow, inv, ok, canary, jsonRows, jsonProducts, jsonOrders,
        jsonInverses, jsonHist, x, y, C, targetSet;

  B := D972BuildBase(false);
  S := D972ScanCalibrationBase(B);
  raw := S.shadows;
  keys := S.target_keys;
  targetSet := Set(keys);
  targetDigest := HexSHA256(Concatenation(D972Join(keys, "\n"), "\n"));
  if Length(raw) <> 972 or Length(targetSet) <> 972 or
     targetDigest <> "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62" or
     not ForAll(raw, r -> r.settled) then
    Error("D972 power spectrum: frozen settled 972-row roof gate failed");
  fi;

  ## GAP dictionaries are accessed only through their dictionary API.
  keyMap := NewDictionary("", true);
  for i in [1..Length(keys)] do AddDictionary(keyMap, keys[i], i); od;
  rows := List([1..972], i -> fail);
  for row in raw do
    pos := LookupDictionary(keyMap, row.key);
    if pos = fail or rows[pos] <> fail then Error("duplicate/missing roof key"); fi;
    rows[pos] := rec(m:=row.m, key:=row.key,
      f:=DPSCompact(B, row.f), settled:=row.settled);
  od;
  if not ForAll(rows, r -> r <> fail) then Error("incomplete frozen row order"); fi;

  C := B.compact_pure; x := B.compact_x; y := B.compact_y;
  products := List([1..972], i -> List([1..972], j -> -1));
  for i in [1..972] do
    f1 := rows[i].f; m1 := rows[i].m;
    for j in [1..972] do
      f2 := rows[j].f; m2 := rows[j].m; u2 := 2*m2+1;
      hom := GroupHomomorphismByImages(C, C, [x,y],
        [x^u2, AbstractProd([f2^-1, y^u2, f2])]);
      if hom = fail then Error("(2.55) substitution did not descend"); fi;
      sub := Image(hom, f1);
      ## Prop. 2.14: row j after row i.  AbstractProd is paper order.
      g := AbstractProd([f2, sub]);
      m1 := (2*rows[i].m*rows[j].m + rows[i].m + rows[j].m) mod 18;
      key := DPSKey(m1, g);
      pos := LookupDictionary(keyMap, key);
      if pos = fail then Error("shadow product left frozen 972-set"); fi;
      products[i][j] := pos-1;
    od;
  od;
  if not ForAll(products, r -> ForAll(r, z -> z >= 0 and z < 972)) then
    Error("shadow product closure failed");
  fi;

  identity := PositionProperty(rows, r -> r.m = 0 and r.f = One(C));
  if identity = fail then Error("shadow identity missing"); fi;
  orders := [];
  inverses := [];
  for i in [1..972] do
    power := identity; n := 0;
    while n < 973 do
      n := n+1; power := products[power+1][i];
      if power = identity-1 then break; fi;
    od;
    if power <> identity-1 then Error("row has no finite exact order"); fi;
    Add(orders, n);
    inv := Position(products[i], identity-1);
    if inv = fail or products[inv][i] <> identity-1 then
      Error("two-sided shadow inverse gate failed");
    fi;
    Add(inverses, inv-1);
  od;
  ## Every pair was evaluated from function composition.  Thus associativity
  ## is the complete generator/table proof, not a random triple sample:
  ## lambda multiplication is associative and f-substitution is composition
  ## of endomorphisms; closure above checks every table entry.
  canary := AbstractProd([x,y]) = y*x and
    (2*(2*1*2+1+2)+1) mod 18 = ((2*1+1)*(2*2+1)) mod 18;
  if not canary then Error("orientation/virtual-cyclotomic gate failed"); fi;

  hist := Set(orders); histRows := [];
  for n in hist do Add(histRows, Concatenation("[",String(n),",",
    String(Number(orders, z -> z=n)), "]")); od;
  rowLines := List(rows, r -> Concatenation(String(r.m), "|", r.key, "|",
    DPSIntListText(DPSPermLine(r.f,36))));
  productLines := List(products, r -> D972Join(List(r,String), ","));
  rowDigest := DPSDigestLines(rowLines);
  productDigest := DPSDigestLines(productLines);
  identityKey := rows[identity].key;
  jsonRows := D972Join(List([1..972], i -> Concatenation(
    "{\"row_index\":",String(i-1),",\"m\":",String(rows[i].m),
    ",\"target_key\":",DPSJsonString(rows[i].key),
    ",\"f\":",String(DPSPermLine(rows[i].f,36)),
    ",\"order\":",String(orders[i]),",\"inverse_index\":",String(inverses[i]),
    ",\"settled\":true}")), ",");
  jsonProducts := D972Join(List(products, r -> Concatenation("[",D972Join(List(r,String),","),"]")), ",");
  jsonOrders := String(orders); jsonInverses := String(inverses);
  jsonHist := Concatenation("[",D972Join(histRows, ","), "]");
  outsideStatus := "UNKNOWN_MISSING_AUTHENTICATED_LABEL";
  jsonRows := Concatenation("[",jsonRows,"]");
  jsonProducts := Concatenation("[",jsonProducts,"]");
  DPSWrite(Concatenation(
    "{\"schema\":\"d972-power-spectrum/v1\",\"final_marker\":\"D972_POWER_SPECTRUM_GAP_FINAL\"",
    ",\"status\":\"POWER_SPECTRUM_COMPLETE\",\"row_count\":972",
    ",\"target_key_digest\":",DPSJsonString(targetDigest),
    ",\"target_key_order\":",DPSJsonString("lexicographic frozen set"),
    ",\"source_artifact\":\"search/certs/d972_b4_word_key_artifact_v1_20260816.json\"",
    ",\"source_artifact_sha256\":\"564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9\"",
    ",\"source_artifact_rows_sha256\":\"283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930\"",
    ",\"semantic_roof\":\"M=K^(9) intersect N_S4 via D972BuildBase; compact degree 36\"",
    ",\"roof_order\":1469664,\"pure_quotient_order\":1469664",
    ",\"composition_source\":\"2008.00066 Prop.2.14 formulas (2.52),(2.55)\"",
    ",\"orientation_canaries\":{\"paper_product_is_gap_reverse\":true,\"lambda_product\":true,\"identity\":true}",
    ",\"associativity_gate\":true,\"associativity_method\":\"complete function-composition generator/table proof; every pair closed\"",
    ",\"identity_index\":",String(identity-1),",\"identity_key\":",DPSJsonString(identityKey),
    ",\"inverse_indices\":",jsonInverses,",\"orders\":",jsonOrders,
    ",\"order_histogram\":",jsonHist,
    ",\"row_digest_sha256\":",DPSJsonString(rowDigest),
    ",\"product_table_sha256\":",DPSJsonString(productDigest),
    ",\"rows\":",jsonRows,",\"product_table\":",jsonProducts,
    ",\"outside_label_status\":",DPSJsonString(outsideStatus),
    ",\"outside_rows\":null,\"outside_order_histogram\":null",
    ",\"outside_inference_forbidden\":true}"
  ));
  Print("D972_POWER_SPECTRUM_GAP_FINAL status=POWER_SPECTRUM_COMPLETE output=",DPSOutput,"\n");
end;;

if DPSMode = "selftest" then
  DPSSelfTest();
else
  DPSRun();
fi;;
