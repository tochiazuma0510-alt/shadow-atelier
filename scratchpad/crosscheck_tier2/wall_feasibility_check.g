SizeScreen([4096, 0]);;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;

CheckWall := function(certPath, label)
  local content, f, s;
  # crude JSON field extraction (a1/b1 are permutation strings)
  local getField, a1str, b1str, a1, b1, xx, yy, PN, sz, solv;
  content := StringFile(certPath);;
  getField := function(name)
    local mk, pos1, pos2;
    mk := Concatenation("\"", name, "\":\"");
    pos1 := PositionSublist(content, mk);;
    if pos1 = fail then return fail; fi;
    pos1 := pos1 + Length(mk);;
    pos2 := PositionSublist(content, "\"", pos1);;
    return content{[pos1..pos2-1]};;
  end;;
  a1str := getField("a1");;
  b1str := getField("b1");;
  if a1str = fail or b1str = fail then
    Print(label, ": a1/b1 not found in cert\n");
    return fail;
  fi;
  a1 := EvalString(a1str);;
  b1 := EvalString(b1str);;
  xx := a1^2;;  yy := b1^2;;
  PN := Group(xx, yy);;
  sz := Size(PN);;
  solv := IsSolvable(PN);;
  Print(label, ": |PN| = ", sz, "  IsSolvable(PN) = ", solv, "\n");
  return rec(size:=sz, solvable:=solv);;
end;;

CheckWall("search/certs/wall28_cert_20260731.json", "wall28");
CheckWall("search/certs/wall36_cert_20260731.json", "wall36");
CheckWall("search/certs/wall37_cert_20260731.json", "wall37");
QUIT;
