import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, "search")
import koubou158_L3_core_v1_1 as core  # noqa: E402
import koubou158_M2_msweep_v2 as v2  # noqa: E402

ROOT = Path(".")
q3 = json.loads((ROOT / core.Q3_CHIEF).read_text(encoding="utf-8"))
e4 = core.E4(q3)
cofaces_3_4 = q3["formulas"]["cofaces_3_4"]

gap_out = (ROOT / "ci/out/koubou158_m2_hexagon_gen_v1_output.txt").read_text(encoding="utf-8")
words_by_tag = v2.parse_gap_output(gap_out)
images0 = [cofaces_3_4[0][0], cofaces_3_4[0][1], cofaces_3_4[0][2]]
h1_word_m0 = v2.word_substitute(words_by_tag["H1_WORD_M0"], images0)
print("hex1_coface_0(m=0) word length:", len(h1_word_m0))

value = e4.eval(h1_word_m0)
print("value == e4.identity:", value == e4.identity)

gradient = core.fox_gradient(e4, h1_word_m0)
print("entry_count:", len(gradient))


def element_blob(v):
    return v[0] + v[1]


def raw_gradient_binding(name, kind, gradient, value):
    digest = hashlib.sha256()
    rows = sorted(gradient.items(), key=lambda row: (row[0][0], row[0][1]))
    for (component, element), coefficient in rows:
        blob = element_blob(element)
        digest.update(component.to_bytes(1, "little"))
        digest.update(len(blob).to_bytes(2, "little"))
        digest.update(blob)
        digest.update(int(coefficient).to_bytes(1, "little"))
    return {
        "name": name, "kind": kind, "entry_count": len(rows),
        "quotient_value_hex": element_blob(value).hex(),
        "canonical_gradient_sha256": digest.hexdigest(),
        "canonical_order": "component then exact canonical E4 bytes",
        "digest_is_binding_only_not_element_equality": True,
    }


def sha_obj(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


binding = raw_gradient_binding("hexagon_1_coface_0", "hexagon", gradient, value)
print(json.dumps(binding, indent=2))
outer_sha = sha_obj(binding)
print("outer sha_obj(binding) =", outer_sha)
print("EXPECTED (frozen target6.base_gradient_sha256) = 788fd8712f76a3ca254bb2179b5498fed3ca00e649ba0321ef297d2d985cc71e")
print("MATCH:", outer_sha == "788fd8712f76a3ca254bb2179b5498fed3ca00e649ba0321ef297d2d985cc71e")
