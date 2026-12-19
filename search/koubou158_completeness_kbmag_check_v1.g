# Quick availability check for the kbmag package on this Windows GAP install.
Read("search/probe/wac_v1/gap_output_prelude.g");
avail := TestPackageAvailability("kbmag", "");
Print("KBMAG_TEST_PACKAGE_AVAILABILITY=", avail, "\n");
loaded := LoadPackage("kbmag");
Print("KBMAG_LOAD_RESULT=", loaded, "\n");
