\\ Calibration + main computation. Each block prints a machine-parsable
\\ "KEY: value" line so the receipt step can extract results without
\\ re-deriving them (machine-piped, no hand transcription).

\\ --- calibration 1: h(Q(zeta_23)) = 3 (known value) ---
calib1_bnf = bnfinit(polcyclo(23));
calib1_h = calib1_bnf.no;
print("CALIB1_POLY: polcyclo(23)");
print("CALIB1_H: ", calib1_h);
print("CALIB1_EXPECT: 3");
if (calib1_h != 3,
  print("CALIB1_STATUS: FAIL");
  error("calibration 1 failed: h(Q(zeta_23)) != 3, got ", calib1_h)
,
  print("CALIB1_STATUS: PASS")
);

\\ --- calibration 2: h(Q(zeta_20)) = 1 (known value) ---
calib2_bnf = bnfinit(polcyclo(20));
calib2_h = calib2_bnf.no;
print("CALIB2_POLY: polcyclo(20)");
print("CALIB2_H: ", calib2_h);
print("CALIB2_EXPECT: 1");
if (calib2_h != 1,
  print("CALIB2_STATUS: FAIL");
  error("calibration 2 failed: h(Q(zeta_20)) != 1, got ", calib2_h)
,
  print("CALIB2_STATUS: PASS")
);

\\ --- main: h(Q(zeta_28)) ---
main_bnf = bnfinit(polcyclo(28));
main_h = main_bnf.no;
print("MAIN_POLY: polcyclo(28)");
print("MAIN_H_GRH: ", main_h);

\\ Unconditional certification: bnfcertify returns 1 if it can remove
\\ the GRH dependency, 0 otherwise. Record honestly either way.
main_cert = bnfcertify(main_bnf);
print("MAIN_CERTIFY: ", main_cert);
if (main_cert == 1,
  print("MAIN_UNCONDITIONAL: true")
,
  print("MAIN_UNCONDITIONAL: false")
);

quit;
