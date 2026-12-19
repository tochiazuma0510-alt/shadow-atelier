FIXED_WORD := [-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1];;
F := FreeGroup("s1","s2");;
s1 := F.1;; s2 := F.2;;
B3 := F / [s1*s2*s1*(s2*s1*s2)^-1];;
b1 := B3.1;; b2 := B3.2;;
x12 := b1^2;;
x13 := b2*b1^2*b2^-1;;
x23 := b2^2;;
PB3 := Subgroup(B3, [x12,x13,x23]);;
Print("idx=",Index(B3,PB3),"\n");;

EmbedF2ToPB3Elt := function(word)
  local out, letter;
  out := One(B3);;
  for letter in word do
    if letter = 1 then out := out*x12;
    elif letter = -1 then out := out*x12^-1;
    elif letter = 2 then out := out*x23;
    elif letter = -2 then out := out*x23^-1;
    else Error("bad letter");
    fi;
  od;
  return out;
end;;
f := EmbedF2ToPB3Elt(FIXED_WORD);;
Print("f defined, TNUM types: s1=",TNUM_OBJ(s1)," f=",TNUM_OBJ(f)," B3.1=",TNUM_OBJ(B3.1),"\n");;
Print("FamilyObj(s1)=FamilyObj(f)? ", FamilyObj(s1)=FamilyObj(f), "\n");;
t := s1*f;;
Print("s1*f ok\n");;
t2 := t*s1^-1;;
Print("t*s1^-1 ok\n");;
QUIT;
