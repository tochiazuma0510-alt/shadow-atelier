import sys, json, hashlib, itertools
sys.path.insert(0, 'search')
import koubou158_L3_core_v1_1 as core

ROOT = '.'
q3 = json.loads(open(core.Q3_CHIEF, encoding='utf-8').read())
e4 = core.E4(q3)
cofaces_3_4 = q3['formulas']['cofaces_3_4']

FIXED_WORD = core.FIXED_WORD


def word_substitute(word, images):
    out = []
    for letter in word:
        img = images[abs(letter) - 1]
        out.extend(img if letter > 0 else core.inv_word(img))
        out = core.reduce_word(out)
    return out


Z_WORDS = {
    "xy_inv": [-2, -1],   # (xy)^-1 = y^-1 x^-1
    "yx_inv": [-1, -2],   # (yx)^-1 = x^-1 y^-1
}


def make_tau(z_word):
    return [[2], z_word]  # x->y, y->z_word


def build_g(m):
    return core.reduce_word([2] * m + FIXED_WORD)


def push_through_coface(word, coface_slot):
    images = [coface_slot[0], coface_slot[2]]
    return word_substitute(word, images)


def element_blob(v):
    return v[0] + v[1]


def sha_inner(gradient, value):
    digest = hashlib.sha256()
    rows = sorted(gradient.items(), key=lambda row: (row[0][0], row[0][1]))
    for (component, element), coefficient in rows:
        blob = element_blob(element)
        digest.update(component.to_bytes(1, "little"))
        digest.update(len(blob).to_bytes(2, "little"))
        digest.update(blob)
        digest.update(int(coefficient).to_bytes(1, "little"))
    return digest.hexdigest()


def sha_obj(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


EXPECTED_SHA = "788fd8712f76a3ca254bb2179b5498fed3ca00e649ba0321ef297d2d985cc71e"

# ground truth (already known correct, L3-core native)
A_word = core.substitute2(FIXED_WORD, core.X0, core.Y0)
B_word = core.substitute2(FIXED_WORD, core.X0, core.Z0)
C_word = core.substitute2(FIXED_WORD, core.Y0, core.Z0)
frozen_h1 = core.reduce_word(C_word + core.inv_word(B_word) + A_word)
frozen_val = e4.eval(frozen_h1)
frozen_grad = core.fox_gradient(e4, frozen_h1)
frozen_binding = {"name": "hexagon_1_coface_0", "kind": "hexagon", "entry_count": len(frozen_grad),
                  "quotient_value_hex": element_blob(frozen_val).hex(),
                  "canonical_gradient_sha256": sha_inner(frozen_grad, frozen_val),
                  "canonical_order": "component then exact canonical E4 bytes",
                  "digest_is_binding_only_not_element_equality": True}
print("frozen sha_obj check:", sha_obj(frozen_binding), "expect", EXPECTED_SHA,
      sha_obj(frozen_binding) == EXPECTED_SHA)

m = 0
results = []
for z_key, z_word in Z_WORDS.items():
    tau_images = make_tau(z_word)
    for direction in ("A", "B"):
        g = build_g(m)
        if direction == "A":
            tau_g = word_substitute(g, tau_images)
            tau2_g = word_substitute(tau_g, tau_images)
        else:
            # direction B: use tau^2 as the "generating" step (tau^-1 of A)
            tau_a_g = word_substitute(g, tau_images)
            tau_a2_g = word_substitute(tau_a_g, tau_images)
            # "tau(g)" under B := tau_A^2(g); "tau^2(g)" under B := tau_A(g)
            tau_g = tau_a2_g
            tau2_g = tau_a_g
        factors = {"g": g, "tau_g": tau_g, "tau2_g": tau2_g}
        for perm in itertools.permutations(["tau2_g", "tau_g", "g"]):
            seq = [factors[p] for p in perm]
            H = core.reduce_word(seq[0] + seq[1] + seq[2])
            h1_pb4 = push_through_coface(H, cofaces_3_4[0])
            val = e4.eval(h1_pb4)
            grad = core.fox_gradient(e4, h1_pb4)
            binding = {"name": "hexagon_1_coface_0", "kind": "hexagon", "entry_count": len(grad),
                      "quotient_value_hex": element_blob(val).hex(),
                      "canonical_gradient_sha256": sha_inner(grad, val),
                      "canonical_order": "component then exact canonical E4 bytes",
                      "digest_is_binding_only_not_element_equality": True}
            outer = sha_obj(binding)
            eqword = (h1_pb4 == frozen_h1)
            results.append({
                "z_word_variant": z_key, "direction": direction, "perm_order": list(perm),
                "word_len": len(h1_pb4), "value_is_identity": val == e4.identity,
                "entry_count": len(grad), "sha256": outer,
                "sha_match_tier1": outer == EXPECTED_SHA, "eq_frozen_word": eqword,
                "h1_pb4_word": h1_pb4, "gradient": grad,
            })

for r in results:
    print(f"z={r['z_word_variant']:7s} dir={r['direction']} perm={r['perm_order']} "
          f"len={r['word_len']:3d} entries={r['entry_count']:3d} valid={r['value_is_identity']} "
          f"eqword={r['eq_frozen_word']} SHA_MATCH={r['sha_match_tier1']}")

print()
print("=== entry_count==72 near-matches ===")
near = [r for r in results if r["entry_count"] == 72]
for r in near:
    print(r["z_word_variant"], r["direction"], r["perm_order"], "sha=", r["sha256"])

import pickle
with open("scratchpad/koubou158_m2_24combo_raw.pkl", "wb") as fh:
    pickle.dump({"results": results, "frozen_h1": frozen_h1, "frozen_grad": frozen_grad,
                 "frozen_val": frozen_val}, fh)
print("saved raw pickle")
