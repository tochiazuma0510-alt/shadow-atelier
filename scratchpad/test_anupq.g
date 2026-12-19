LoadPackage("anupq");;
F := FreeGroup(2);;
P := Pq(F : Prime := 7, ClassBound := 4, Exponent := 7);;
Print("Size(P) = ", Size(P), "\n");
Print("PLagsOFP\n");
Print("DONE_TEST_ANUPQ\n");
QUIT;
