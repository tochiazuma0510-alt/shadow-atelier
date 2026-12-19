import json

def abelianization(f_word):
    X = Y = 0
    for letter, exp in f_word:
        if letter == 'x':
            X += exp
        else:
            Y += exp
    return X, Y

k3 = json.load(open("certificates/K3.v1.json", encoding="utf-8"))
print("K3:")
for i, sh in enumerate(k3["shadows"]):
    X, Y = abelianization(sh["f_word"])
    print(i, "m=", sh["m"], "word=", sh["f_word"], "ab=(%d,%d)" % (X, Y))

a1 = json.load(open("certificates/A1.v2.2.json", encoding="utf-8"))
print("N_A:")
for i, sh in enumerate(a1["settled_witness"]["detail"]):
    X, Y = abelianization(sh["f_word"])
    print(i, "m=", sh["m"], "word=", sh["f_word"], "ab=(%d,%d)" % (X, Y))
