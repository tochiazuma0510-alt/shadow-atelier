\\ Calibration + main computation. Each block prints a machine-parsable
\\ "KEY: value" line so the receipt step can extract results without
\\ re-deriving them (machine-piped, no hand transcription).
\\
\\ IMPORTANT (repair note, 2026-08-01): every conditional here is written
\\ as a single physical line -- if(cond, expr1; expr2, expr3; expr4);
\\ with NO embedded newline inside the if(...) argument list. The
\\ original version split if()'s branches across multiple lines and
\\ this batch gp reading mode does NOT treat that as one continuous
\\ statement (open paren not carried across the line boundary) -- it
\\ silently fragments into independent single-line statements, so
\\ BOTH branches execute unconditionally and error() does not affect
\\ the process exit code. Keep every if(...) on one line here.

print("NEGATIVE_CONTROL: false");

\\ --- calibration 1: h(Q(zeta_23)) = 3 (known value; deliberately
\\ wrong when NEGATIVE_CONTROL=true, to verify quit(1) actually halts
\\ the process with a non-zero exit code) ---
calib1_bnf = bnfinit(polcyclo(23));
calib1_h = calib1_bnf.no;
calib1_expect = 3;
calib1_status = if(calib1_h == calib1_expect, "PASS", "FAIL");
print("CALIB1_POLY: polcyclo(23)");
print("CALIB1_H: ", calib1_h);
print("CALIB1_EXPECT: ", calib1_expect);
print("CALIB1_STATUS: ", calib1_status);
if(calib1_status == "FAIL", print("CALIB_GATE: HALTED at calibration 1 (h=", calib1_h, ", expect=", calib1_expect, ")"); quit(1));

\\ --- calibration 2: h(Q(zeta_20)) = 1 (known value) ---
calib2_bnf = bnfinit(polcyclo(20));
calib2_h = calib2_bnf.no;
calib2_expect = 1;
calib2_status = if(calib2_h == calib2_expect, "PASS", "FAIL");
print("CALIB2_POLY: polcyclo(20)");
print("CALIB2_H: ", calib2_h);
print("CALIB2_EXPECT: ", calib2_expect);
print("CALIB2_STATUS: ", calib2_status);
if(calib2_status == "FAIL", print("CALIB_GATE: HALTED at calibration 2 (h=", calib2_h, ", expect=", calib2_expect, ")"); quit(1));

\\ --- main: h(Q(zeta_28)) ---
main_bnf = bnfinit(polcyclo(28));
main_h = main_bnf.no;
print("MAIN_POLY: polcyclo(28)");
print("MAIN_H_GRH: ", main_h);

\\ Unconditional certification: bnfcertify returns 1 if it can remove
\\ the GRH dependency, 0 otherwise. Record honestly either way.
main_cert = bnfcertify(main_bnf);
print("MAIN_CERTIFY: ", main_cert);
main_unconditional = if(main_cert == 1, "true", "false");
print("MAIN_UNCONDITIONAL: ", main_unconditional);

quit(0);
