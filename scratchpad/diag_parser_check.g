Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

# copy of ParseS4PassingFWords from the main driver (for isolated debugging)
ParseS4PassingFWords := function(path)
  local content, stream, mk1, pos, sStart, mk2, sEnd, body, out, p, mPos, j,
        digitStr, mVal, fwMk, fwStart, depth, k, fwEnd, fwBody, passMk, passPos,
        passVal, items, ip, sym, expSign, expDigits, expVal;
  stream := InputTextFile(path);
  if stream = fail then Error("ParseS4PassingFWords: cannot open ", path); fi;
  content := ReadAll(stream);
  CloseStream(stream);
  mk1 := "\"generation_detail\":[";
  pos := FindPositionFrom(content, mk1, 1);
  if pos = fail then Error("ParseS4PassingFWords: generation_detail marker not found"); fi;
  sStart := pos + Length(mk1);
  mk2 := "],\"frobenius_zero\":";
  sEnd := FindPositionFrom(content, mk2, sStart);
  if sEnd = fail then Error("ParseS4PassingFWords: frobenius_zero boundary not found"); fi;
  body := content{[sStart .. sEnd-1]};
  out := [];
  p := 1;
  while true do
    mPos := FindPositionFrom(body, "\"m\":", p);
    if mPos = fail then break; fi;
    j := mPos + 4;
    digitStr := "";
    while j <= Length(body) and body[j] in "0123456789" do
      Append(digitStr, [body[j]]);  j := j+1;
    od;
    if Length(digitStr) = 0 then Error("ParseS4PassingFWords: empty m digit at ", mPos); fi;
    mVal := Int(digitStr);
    fwMk := "\"f_word\":[";
    fwStart := FindPositionFrom(body, fwMk, mPos);
    if fwStart = fail then Error("ParseS4PassingFWords: f_word marker not found after ", mPos); fi;
    k := fwStart + Length(fwMk) - 1;
    depth := 0;  fwEnd := fail;
    while k <= Length(body) do
      if body[k] = '[' then depth := depth + 1;
      elif body[k] = ']' then
        depth := depth - 1;
        if depth = 0 then fwEnd := k; break; fi;
      fi;
      k := k + 1;
    od;
    if fwEnd = fail then Error("ParseS4PassingFWords: unbalanced f_word brackets at ", fwStart); fi;
    fwBody := body{[fwStart+Length(fwMk) .. fwEnd-1]};
    items := [];
    ip := 1;
    while true do
      ip := FindPositionFrom(fwBody, "\"", ip);
      if ip = fail then break; fi;
      sym := fwBody[ip+1];
      ip := ip + 4;
      expSign := 1;
      if ip <= Length(fwBody) and fwBody[ip] = '-' then expSign := -1; ip := ip+1; fi;
      expDigits := "";
      while ip <= Length(fwBody) and fwBody[ip] in "0123456789" do
        Append(expDigits, [fwBody[ip]]);  ip := ip+1;
      od;
      expVal := expSign * Int(expDigits);
      Add(items, [[sym], expVal]);
      ip := ip + 1;
    od;
    passMk := "\"pass\":";
    passPos := FindPositionFrom(body, passMk, fwEnd);
    if passPos = fail then Error("ParseS4PassingFWords: pass marker not found after ", fwEnd); fi;
    passVal := (body{[passPos+Length(passMk) .. passPos+Length(passMk)+3]} = "true");
    if passVal then
      Add(out, rec(m := mVal, fword := items));
    fi;
    p := passPos + Length(passMk);
  od;
  return out;
end;;

s4 := ParseS4PassingFWords("certificates/S4.v2.json");;
Print("parsed count = ", Length(s4), "\n");
for i in [1..Minimum(10,Length(s4))] do
  Print("  m=", s4[i].m, " fword=", s4[i].fword, "\n");
od;
# check for duplicate (m,fword) pairs
strs := List(s4, r -> Concatenation(String(r.m), ":", String(r.fword)));;
Print("distinct (m,fword) pairs = ", Length(Set(strs)), " / ", Length(strs), "\n");

# also check m distribution
mVals := List(s4, r -> r.m);;
Print("m value counts: ");
for mm in Set(mVals) do
  Print(mm, "->", Length(Filtered(mVals, x->x=mm)), " ");
od;
Print("\n");
QUIT;
