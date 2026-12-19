import sys, json, hashlib, importlib.util
from pathlib import Path
from collections import defaultdict
ROOT = Path(r"C:\Users\81905\Desktop\shadow-atelier")
sys.path.insert(0, str(ROOT / "search"))

spec = importlib.util.spec_from_file_location("_ss", ROOT / "search/d972_b345_seedspan_triple4_v1.py")
ss = importlib.util.module_from_spec(spec)
sys.modules["_ss"] = ss
spec.loader.exec_module(ss)

q3 = json.loads((ROOT / "ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json").read_text())
e3, e4, extra = ss.reconstruct_quotients(q3)

colgen = json.loads((ROOT / "ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json").read_text())
seed_words = colgen["seed_manifest"]["seed_words"]

FIXED_WORD = ss.FIXED_WORD
X0=[4]; Y0=[6]; Z0=[-4,-6]

def reduce_word(word):
    out=[]
    for l in word:
        if out and out[-1]==-l: out.pop()
        else: out.append(l)
    return out

def inv_word(w): return reduce_word([-x for x in reversed(w)])

def substitute2(word2,x,y):
    out=[]
    for l in word2:
        if l==1: out.extend(x)
        elif l==-1: out.extend(inv_word(x))
        elif l==2: out.extend(y)
        elif l==-2: out.extend(inv_word(y))
        out = reduce_word(out)
    return out

def fox_gradient_E4(word):
    acc=defaultdict(int); prefix=e4.identity
    for l in word:
        i=abs(l)
        if l>0:
            acc[(i,prefix)]+=1
            prefix=e4.mul(prefix,e4.generators[i-1])
        else:
            prefix=e4.mul(prefix,e4.inverse(e4.generators[i-1]))
            acc[(i,prefix)]+=-1
    return {k:v%3 for k,v in acc.items() if v%3}

def add_vec(a,b):
    out=defaultdict(int)
    for k,v in a.items(): out[k]=(out[k]+v)%3
    for k,v in b.items(): out[k]=(out[k]+v)%3
    return {k:v for k,v in out.items() if v}

def neg_vec(a): return {k:(-v)%3 for k,v in a.items()}

def translate_vec_E4(v,g):
    out=defaultdict(int)
    for (comp,elt),c in v.items():
        out[(comp,e4.mul(g,elt))]=(out[(comp,e4.mul(g,elt))]+c)%3
    return {k:c for k,c in out.items() if c}

def blob_hex(v): return (v[0]+v[1]).hex()

A_word=substitute2(FIXED_WORD,X0,Y0)
B_word=substitute2(FIXED_WORD,X0,Z0)
C_word=substitute2(FIXED_WORD,Y0,Z0)
Cbar=e4.eval(C_word)

w = seed_words[0]
word_a=substitute2(w,X0,Y0); word_b=substitute2(w,X0,Z0); word_c=substitute2(w,Y0,Z0)
grad_a=fox_gradient_E4(word_a); grad_b=fox_gradient_E4(word_b); grad_c=fox_gradient_E4(word_c)
diff=add_vec(grad_c,neg_vec(grad_b))
translated=translate_vec_E4(diff,Cbar)
s1=add_vec(translated,grad_a)

print("s1 entry_count", len(s1))
rows = sorted([comp, blob_hex(elt), coeff] for (comp,elt),coeff in s1.items())
h = hashlib.sha256(json.dumps(rows, sort_keys=True, separators=(",",":")).encode()).hexdigest()
print("s1 canonical sha256", h)
print("expected gradient_entry_count 574, gradient_sha256 bb8fe80f4af27f77826d43e7e02e5c65c7114a9b48bb5bf92d1080c37256736d")
