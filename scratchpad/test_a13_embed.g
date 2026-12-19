## quick check: does the Prop-0.3 embedding (as in strike-a18.g/strike-a14.g)
## reproduce the literal JUDGE_S1_IMG/JUDGE_S2_IMG given in the spec for the
## canonical W-E-A10-9t1 window?
a1 := ( 1, 2)( 3, 5)( 4,10)( 6, 9);;
b1 := ( 2, 9, 5)( 3, 4,10)( 6, 8, 7);;
JUDGE_S1_IMG := ( 1, 2, 3, 4, 5, 6, 7, 8, 9)(11,12);;
JUDGE_S2_IMG := ( 1, 5,10, 3, 9, 7, 8, 6, 2)(12,13);;

A10 := AlternatingGroup(10);;  S10 := SymmetricGroup(10);;
S3 := SymmetricGroup(3);;
Dgrp := DirectProduct(A10, S3);;
embA := Embedding(Dgrp, 1);;  embS := Embedding(Dgrp, 2);;
agen := Image(embA, a1) * Image(embS, (1,3));;
bgen := Image(embA, b1) * Image(embS, (1,3,2));;
s1 := bgen^-1 * agen;;
s2 := agen^-1 * bgen^2;;

Print("computed s1 = ", s1, "\n");
Print("literal   s1 = ", JUDGE_S1_IMG, "\n");
Print("s1 match? ", s1 = JUDGE_S1_IMG, "\n");
Print("computed s2 = ", s2, "\n");
Print("literal   s2 = ", JUDGE_S2_IMG, "\n");
Print("s2 match? ", s2 = JUDGE_S2_IMG, "\n");

## also check w0 = b1^-1*a1
Print("w0 = b1^-1*a1 = ", b1^-1*a1, "\n");

## check <a1,b1> = A10
Print("<a1,b1>=A10? ", Group(a1,b1) = A10, "\n");
Print("a1^2=1? ", a1^2=(), "  b1^3=1? ", b1^3=(), "\n");
QUIT;
