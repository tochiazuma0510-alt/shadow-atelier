## scratchpad/fib_prune_sample.g -- sample real SmallGroups across U to estimate:
##  (1) prune rate (fraction admitting an S3 quotient at all)
##  (2) prune-step (GQuotients) cost alone
## Sampled at several orders spanning U, first 200 groups (or all if fewer) per order.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

S3 := SymmetricGroup(3);;
sampleOrders := [6,12,18,24,30,60,90,120,150,180,240,300,360,420,480,540,600,660,720,900,1080,1200,1440,1620,1800,1998];;

totalChecked := 0;;
totalAdmits := 0;;
t0 := GAPLIB_WallElapsedMs();;
for ord in sampleOrders do
  nr := NumberSmallGroups(ord);;
  cap := Minimum(nr, 200);;
  admits := 0;;
  for i in [1..cap] do
    G := SmallGroup(ord, i);;
    quo := GQuotients(G, S3);;
    if Length(quo) > 0 then admits := admits + 1; fi;
  od;
  totalChecked := totalChecked + cap;;
  totalAdmits := totalAdmits + admits;;
  Print("order=", ord, " nr=", nr, " sampled=", cap, " admits_S3_quo=", admits,
        " elapsed_ms=", GAPLIB_WallElapsedMs()-t0, "\n");
od;
Print("TOTAL sampled=", totalChecked, " admits=", totalAdmits, " rate=", Float(totalAdmits)/Float(totalChecked), "\n");
Print("total_elapsed_ms=", GAPLIB_WallElapsedMs(), "\n");
QUIT;
