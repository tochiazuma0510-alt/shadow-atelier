#############################################################################
## d972_b34_q3_positive_first_driver_v1.g
##
## Thin same-job driver for the versioned PB4/PB3 positive-first producer and
## independent Python checker.  All shell commands and paths are literals.
#############################################################################

D972B34Q3GDProducerPath := "search/d972_b34_q3_positive_first_v1.g";;
D972B34Q3GDProducerSHA :=
  "a93760fe6f766de2363260e04d373374c856d018c8f04d720ea8904bf42c9d48";;
D972B34Q3GDCheckerPath := "search/check_d972_b34_q3_positive_first_v1.py";;
D972B34Q3GDCheckerSHA :=
  "43ac9ea69556715148c67922a2a69eba9964c6c66dbcc9578cb27d51e64fe1ab";;
D972B34Q3GDArtifactPath := "ci/out/d972_b34_q3_positive_first_v1.json";;
D972B34Q3GDSelfLogPath := "ci/out/d972_b34_q3_positive_first_checker_selftest.log";;
D972B34Q3GDSelfSentinelPath := "ci/out/d972_b34_q3_positive_first_checker_selftest.ok";;
D972B34Q3GDFullLogPath := "ci/out/d972_b34_q3_positive_first_checker_full.log";;
D972B34Q3GDFullSentinelPath := "ci/out/d972_b34_q3_positive_first_checker_full.ok";;
D972B34Q3GDSelfSentinel := "D972_B34_Q3_CHECKER_SELFTEST_EXIT_ZERO";;
D972B34Q3GDFullSentinel := "D972_B34_Q3_CHECKER_FULL_EXIT_ZERO";;
D972B34Q3GDSelfMarker := "D972_B34_Q3_CHECKER_SELFTEST_PASS";;
D972B34Q3GDFullMarker := "B34_Q3_CHECKER_PASS";;

D972B34Q3GDRequireSHA := function(path,expected)
  local raw,got;
  raw:=StringFile(path);;
  if raw=fail then
    Error("157de driver: frozen input missing: ",path);
  fi;
  got:=HexSHA256(raw);;
  if got<>expected then
    Error("157de driver: frozen input SHA drift: ",path," got=",got);
  fi;
  return true;
end;;

D972B34Q3GDCountOccurrences := function(text,needle)
  local count,i,n,m;
  if not IsString(text) or not IsString(needle) or Length(needle)=0 then
    Error("157de driver: occurrence counter input drift");
  fi;
  n:=Length(text);; m:=Length(needle);; count:=0;;
  if n<m then return 0; fi;
  for i in [1..n-m+1] do
    if text{[i..i+m-1]}=needle then count:=count+1;; fi;
  od;
  return count;
end;;

D972B34Q3GDEchoLog := function(path)
  local raw;
  raw:=StringFile(path);;
  if raw=fail then
    Print("157de driver: checker log missing: ",path,"\n");
    return fail;
  fi;
  Print(raw,"\n");
  return raw;
end;;

D972B34Q3GDRequireSHA(D972B34Q3GDProducerPath,D972B34Q3GDProducerSHA);;
D972B34Q3GDRequireSHA(D972B34Q3GDCheckerPath,D972B34Q3GDCheckerSHA);;

D972B34Q3GDSelfSelected:=false;;
if IsBound(D972_B34_Q3_SELFTEST) and D972_B34_Q3_SELFTEST=true then
  D972B34Q3GDSelfSelected:=true;;
fi;
D972B34Q3GDFullSelected:=false;;
if IsBound(D972_B34_Q3_RUN) and D972_B34_Q3_RUN=true then
  D972B34Q3GDFullSelected:=true;;
fi;
if D972B34Q3GDSelfSelected and D972B34Q3GDFullSelected then
  Error("157de driver: SELFTEST and RUN cannot both be true");
fi;
if not D972B34Q3GDSelfSelected and not D972B34Q3GDFullSelected then
  Error("157de driver: select exactly one literal-true mode");
fi;

if D972B34Q3GDSelfSelected then
  Exec("mkdir -p 'ci/out'");;
  Read(D972B34Q3GDProducerPath);;
  if not IsBound(D972B34Q3CheckedIoSelftestMarker) or
     D972B34Q3CheckedIoSelftestMarker<>"D972_B34_Q3_CHECKED_IO_SELFTEST_PASS backend=OutputTextFile replace=true readback=true" or
     not IsBound(D972B34Q3CheckedIoSelftestMarkerCount) or
     D972B34Q3CheckedIoSelftestMarkerCount<>1 then
    Error("157dh: checked IO selftest marker count drift");
  fi;
  Exec("mkdir -p 'ci/out' && rm -f 'ci/out/d972_b34_q3_positive_first_checker_selftest.log' 'ci/out/d972_b34_q3_positive_first_checker_selftest.ok' && python3 -B search/check_d972_b34_q3_positive_first_v1.py --self-test > 'ci/out/d972_b34_q3_positive_first_checker_selftest.log' 2>&1 && printf '%s' 'D972_B34_Q3_CHECKER_SELFTEST_EXIT_ZERO' > 'ci/out/d972_b34_q3_positive_first_checker_selftest.ok'");;
  D972B34Q3GDSelfLog:=D972B34Q3GDEchoLog(D972B34Q3GDSelfLogPath);;
  D972B34Q3GDSelfSentinelRaw:=StringFile(D972B34Q3GDSelfSentinelPath);;
  if D972B34Q3GDSelfSentinelRaw<>D972B34Q3GDSelfSentinel then
    Error("157de driver: Python self-test did not exit zero");
  fi;
  if D972B34Q3GDSelfLog=fail or
     D972B34Q3GDCountOccurrences(D972B34Q3GDSelfLog,D972B34Q3GDSelfMarker)<>1 then
    Error("157de driver: Python self-test marker count is not one");
  fi;
  Print("B34_Q3_GHA_DRIVER_PASS mode=selftest\n");
else
  if not IsBound(D972_B34_Q3_OUTPUT) or
     D972_B34_Q3_OUTPUT<>D972B34Q3GDArtifactPath then
    Error("157de driver: full output path must be the fixed ci/out artifact");
  fi;
  Exec("mkdir -p 'ci/out'");;
  Read(D972B34Q3GDProducerPath);;
  D972B34Q3GDFullArtifactRaw:=StringFile(D972B34Q3GDArtifactPath);;
  if D972B34Q3GDFullArtifactRaw=fail or Length(D972B34Q3GDFullArtifactRaw)=0 then
    Error("157de driver: full producer artifact missing or empty");
  fi;
  D972B34Q3GDFullArtifactSHA:=HexSHA256(D972B34Q3GDFullArtifactRaw);;
  Exec("mkdir -p 'ci/out' && rm -f 'ci/out/d972_b34_q3_positive_first_checker_full.log' 'ci/out/d972_b34_q3_positive_first_checker_full.ok' && python3 -B search/check_d972_b34_q3_positive_first_v1.py ci/out/d972_b34_q3_positive_first_v1.json > 'ci/out/d972_b34_q3_positive_first_checker_full.log' 2>&1 && printf '%s' 'D972_B34_Q3_CHECKER_FULL_EXIT_ZERO' > 'ci/out/d972_b34_q3_positive_first_checker_full.ok'");;
  D972B34Q3GDFullLog:=D972B34Q3GDEchoLog(D972B34Q3GDFullLogPath);;
  D972B34Q3GDFullSentinelRaw:=StringFile(D972B34Q3GDFullSentinelPath);;
  if D972B34Q3GDFullSentinelRaw<>D972B34Q3GDFullSentinel then
    Error("157de driver: Python full checker did not exit zero");
  fi;
  if D972B34Q3GDFullLog=fail or
     D972B34Q3GDCountOccurrences(D972B34Q3GDFullLog,D972B34Q3GDFullMarker)<>1 then
    Error("157de driver: Python full checker marker count is not one");
  fi;
  Print("B34_Q3_GHA_DRIVER_PASS mode=full artifact_sha256=",
    D972B34Q3GDFullArtifactSHA,"\n");
fi;
