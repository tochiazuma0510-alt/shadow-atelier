"""audit_m1_6_futile_v1.py

Ad-hoc audit script (implementer, 2026-08-22), commander-specified 4-step
"structural blind spot" judgment for the 972-side m-sweep's m1=6 (u=13)
deep-survival slice. NOT a producer, NOT a checker -- a one-shot analysis
script whose raw printed values are the deliverable. Reads search/*.py
modules (searcher-side reuse, same as koubou158_u1_v1.py already does),
does not write any cert.

Step 1: measure N_ord (the actual periodicity, in m, of the L3-filtration
target nabla_b_pi[m1]) by DIRECT computation (brute-force scan m=0..40,
find exact repeat), not by assumption.

Step 2: test whether nabla_b_pi[m1] depends on m1 ONLY through
u=2*m1+1 mod N_ord (once N_ord is measured) -- i.e. whether the vector at
m1=6 is IDENTICAL to the vector at some smaller/already-settled m1 in the
same residue class.

Step 3 (Task-Z-972): pure free-group (F2) reduction checks, no E4/GAP:
  (a) f . theta(f) == 1 ,  theta: x<->y (transposition), f = FIXED_WORD
  (b) tau^2(y^m1 f) . tau(y^m1 f) . y^m1 f == 1 , tau: x->y->z->x,
      z=(xy)^-1 (AS LITERALLY SPECIFIED in the commander's task text --
      flagged below: this differs from the convention actually wired into
      search/koubou158_m2_closedform_v1.py's build_secondary_h1, which
      uses TAU_Z_WORD=[-1,-2]=(yx)^-1, not (xy)^-1=[-2,-1). Both
      conventions are computed and reported, not silently unified.

Step 4 (torus peeling): same test as 3(b)'s free-reduction machinery,
applied to f . y^-nu . x^nu for nu in [-6,6].
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import koubou158_L3_core_v1_1 as core  # noqa: E402
import koubou158_m2_closedform_v1 as cf1  # noqa: E402
import koubou158_m2_closedform_v2 as cf2  # noqa: E402

FIXED_WORD = core.FIXED_WORD


def reduce_word(w):
    return core.reduce_word(w)


def inv_word(w):
    return core.inv_word(w)


def word_substitute(word, images):
    return cf1.word_substitute(word, images)


def freely_trivial(word) -> bool:
    return reduce_word(word) == []


# =====================================================================
# STEP 1: measure N_ord directly
# =====================================================================

def step1(e4, cofaces_3_4):
    print("=" * 70)
    print("STEP 1: measure N_ord (actual periodicity of nabla_b_pi[m] in m)")
    print("=" * 70)

    slot = 0
    coface_slot = cofaces_3_4[slot]
    x_img = coface_slot[0]
    y_img = coface_slot[2]
    # z per PRODUCTION convention (cf2/hexagon_words): Z_TOKEN=[-1,-2]=(yx)^-1
    z_img_prod = cf2.push_through_coface([-1, -2], coface_slot)
    # z per TASK-SPECIFIED convention: z=(xy)^-1 = [-2,-1]
    z_img_task = cf2.push_through_coface([-2, -1], coface_slot)

    def pc_order(word):
        val = e4.eval(word)
        pc = val[1]
        identity_pc = e4.pc.one()
        if pc == identity_pc:
            return 1
        # Pi4[3] has exponent 3 -- order must be 1 or 3
        cur = pc
        for k in (1, 2, 3):
            if cur == identity_pc:
                return k
            cur = e4.pc.mul(cur, pc)
        raise RuntimeError(f"pc element order not in {{1,2,3}}: {word}")

    ox = pc_order(x_img)
    oy = pc_order(y_img)
    oz_prod = pc_order(z_img_prod)
    oz_task = pc_order(z_img_task)
    print(f"pc-component orders (Pi4[3], exponent 3): "
          f"ord(x_img={x_img})={ox}  ord(y_img={y_img})={oy}  "
          f"ord(z_img_prod(yx)^-1={z_img_prod})={oz_prod}  "
          f"ord(z_img_task(xy)^-1={z_img_task})={oz_task}")

    # direct brute-force scan of nabla_b_primary_pi[m] for m=0..MAXM
    MAXM = 40
    vectors = {}
    for m in range(MAXM + 1):
        H = cf2.build_h1(m)
        word = cf2.push_through_coface(H, coface_slot)
        grad = core.fox_gradient(e4, word)
        pi = core.project_to_pi(grad)
        vectors[m] = pi

    # find minimal period P such that vectors[m]==vectors[m+P] for ALL
    # m in [0, MAXM-P] (a real, exhaustive-within-scan-range check, not a
    # single-pair coincidence)
    found_period = None
    for P in range(1, MAXM + 1):
        ok = all(vectors[m] == vectors[m + P] for m in range(0, MAXM + 1 - P))
        if ok:
            found_period = P
            break
    print(f"brute-force scan m=0..{MAXM}: exact repeat period found = {found_period}")

    # report which of vectors[0..found_period-1] m1=6 matches, if periodic
    if found_period is not None:
        r6 = 6 % found_period
        print(f"m1=6 mod N_ord({found_period}) = {r6}  ->  "
              f"vectors[6] == vectors[{r6}] : {vectors[6] == vectors[r6]}")
        print(f"vectors[6] == vectors[0] (identity/m=0 fiber) : "
              f"{vectors[6] == vectors[0]}")
        half_check = (found_period % 2 == 0 and 6 == found_period // 2)
        print(f"is m1=6 == N_ord/2 ?  N_ord={found_period}, N_ord/2="
              f"{found_period/2}  ->  {half_check}")
    else:
        print(f"NO exact period found within scan range 0..{MAXM} "
              f"(N_ord, if it exists, is > {MAXM} or does not exist as a "
              f"clean period within this range)")

    # cross-check against the theoretical prediction 3*lcm(ox,oy,oz)-style
    # reasoning (recorded, not substituted for the measurement above)
    print(f"[reference only, not used to override the measured value] "
          f"naive prediction from pc-orders: since project_to_pi discards "
          f"the perm(Q4) component entirely and pc.mul evolves "
          f"independently of the perm state (direct-product structure), "
          f"a SINGLE power g^m's pc-component cycles with period ord(g) in "
          f"{{1,3}}; summing mod 3 over a period-L cycle makes the total "
          f"count-mod-3 pattern repeat with period 3*L (compounding the "
          f"cycle-count-mod-3 on top of the L-periodic position pattern) "
          f"-- predicted period per generator: 3*ox={3*ox}, 3*oy={3*oy}, "
          f"3*oz_prod={3*oz_prod}, 3*oz_task={3*oz_task}")

    return found_period, vectors, dict(x_img=x_img, y_img=y_img,
                                        z_img_prod=z_img_prod, z_img_task=z_img_task)


# =====================================================================
# STEP 2: does nabla_b_pi depend on m only through u=2m+1 mod N_ord?
# =====================================================================

def step2(found_period, vectors):
    print()
    print("=" * 70)
    print("STEP 2: L3 separating invariant m-dependence audit")
    print("=" * 70)
    if found_period is None:
        print("N_ord not measured in step 1 within scan range -- step 2 "
              "cannot be evaluated against a concrete N_ord; reporting "
              "raw pairwise equalities among tested m instead.")
        return

    N_ord = found_period
    print(f"using measured N_ord = {N_ord}")
    maxm = max(vectors)
    all_match = True
    mismatches = []
    for m in range(0, maxm + 1):
        r = m % N_ord
        if vectors[m] != vectors[r]:
            all_match = False
            mismatches.append((m, r))
    print(f"exhaustive check over m=0..{maxm}: vectors[m] == vectors[m mod N_ord] "
          f"for ALL m ? {all_match}")
    if mismatches:
        print(f"  mismatches (first 10): {mismatches[:10]}")

    if all_match:
        print("CONCLUSION (step 2): nabla_b_pi[m] depends on m ONLY through "
              f"m mod N_ord={N_ord} (equivalently, through u=2m+1 mod "
              f"{2*N_ord if False else N_ord} in whatever sense N_ord itself "
              "encodes) -- the L3 separating invariant carries NO "
              "information beyond m mod N_ord. m1=6's fiber is IDENTICAL "
              f"to m1=(6 mod {N_ord})'s fiber.")
    else:
        print("CONCLUSION (step 2): nabla_b_pi[m] depends on m through MORE "
              "than m mod N_ord alone -- some other quantity is being seen "
              "by the construction beyond the measured fold period.")


# =====================================================================
# STEP 3: Task-Z-972 (free reduction only)
# =====================================================================

def step3():
    print()
    print("=" * 70)
    print("STEP 3: Task-Z-972 -- free-group (F2) reduction checks, no E4/GAP")
    print("=" * 70)

    f = FIXED_WORD
    X, Y = [1], [2]

    # (a) f . theta(f) == 1, theta: x<->y (pure transposition)
    theta_images = [Y, X]  # letter1(x)->Y, letter2(y)->X
    theta_f = word_substitute(f, theta_images)
    prod_a = reduce_word(f + theta_f)
    print(f"(a) f={f}")
    print(f"    theta(f)={theta_f}  (theta: x<->y)")
    print(f"    reduce(f . theta(f)) = {prod_a}   trivial(==1)? {prod_a == []}")

    # (b) tau^2(y^m1 f) . tau(y^m1 f) . y^m1 f == 1
    #     tau: x->y->z->x, z=(xy)^-1  [TASK-SPECIFIED convention]
    m1 = 6
    tau_images_task = {"y_is": [-2, -1]}  # z=(xy)^-1 = y^-1 x^-1 = [-2,-1]
    TAU_TASK = [Y, [-2, -1]]   # x->y=[2], y->z=(xy)^-1=[-2,-1]
    # production convention actually wired into koubou158_m2_closedform_v1.py
    TAU_PROD = cf1.TAU_IMAGES["A"]  # x->y=[2], y->(xy)^-1=[-2,-1] -- SAME as task! (see note below)
    TAU_PROD_ALT_ZWORD = [Y, [-1, -2]]  # what build_secondary_h1's TAU_Z_WORD=[-1,-2]=(yx)^-1 actually gives

    def tau_apply(word, images):
        return word_substitute(word, images)

    def check_b(m, tau_images, label):
        g = reduce_word(Y * m + f)  # y^m1 . f
        tau_g = tau_apply(g, tau_images)
        tau2_g = tau_apply(tau_g, tau_images)
        H = reduce_word(tau2_g + tau_g + g)
        print(f"    [{label}] g=y^{m}.f (len={len(g)})  tau(g) len={len(tau_g)}  "
              f"tau^2(g) len={len(tau2_g)}")
        print(f"    [{label}] reduce(tau^2(g).tau(g).g) len={len(H)}  "
              f"trivial(==1)? {H == []}")
        return H == []

    print(f"(b) m1={m1}, TESTING THREE tau conventions (flagged, not silently unified):")
    print(f"    TAU_TASK (mathematician's literal spec, z=(xy)^-1=[-2,-1]) "
          f"== cf1.TAU_IMAGES['A'] ? {TAU_TASK == TAU_PROD}")
    b_task = check_b(m1, TAU_TASK, "task-spec z=(xy)^-1")
    b_prod_altz = check_b(m1, TAU_PROD_ALT_ZWORD, "production build_secondary_h1 z=(yx)^-1 [-1,-2]")

    return {
        "a_trivial": prod_a == [],
        "b_task_trivial": b_task,
        "b_prod_altz_trivial": b_prod_altz,
    }


# =====================================================================
# STEP 4: torus peeling, nu in [-6,6]
# =====================================================================

def step4():
    print()
    print("=" * 70)
    print("STEP 4: torus peeling -- f . y^-nu . x^nu, nu in [-6,6]")
    print("=" * 70)
    f = FIXED_WORD
    X, Y = [1], [2]
    results = []
    for nu in range(-6, 7):
        y_pow = Y * nu if nu >= 0 else inv_word(Y) * (-nu)
        x_pow = X * nu if nu >= 0 else inv_word(X) * (-nu)
        cand = reduce_word(f + inv_word(y_pow) + x_pow) if False else None
        # f . y^-nu . x^nu  (literal concatenation, left to right)
        y_neg_nu = inv_word(Y * nu) if nu >= 0 else Y * (-nu)  # y^-nu
        word = reduce_word(f + y_neg_nu + x_pow)
        trivial = word == []
        results.append((nu, len(word), trivial))
        print(f"  nu={nu:+d}: reduce(f.y^-{nu}.x^{nu}) len={len(word)}  "
              f"trivial(==1)? {trivial}")
    any_trivial = any(r[2] for r in results)
    print(f"ANY nu in [-6,6] gives triviality? {any_trivial}")
    return results


def main():
    import json
    full = ROOT / core.Q3_CHIEF
    core.require(full.is_file(), "q3_chief receipt missing")
    got_sha = core.sha_file(full)
    core.require(got_sha == core.Q3_CHIEF_SHA, f"q3_chief SHA drift: got {got_sha}")
    q3 = json.loads(full.read_text(encoding="utf-8"))
    e4 = core.E4(q3)
    cofaces_3_4 = q3["formulas"]["cofaces_3_4"]

    found_period, vectors, imgs = step1(e4, cofaces_3_4)
    step2(found_period, vectors)
    b_results = step3()
    t_results = step4()

    print()
    print("=" * 70)
    print("RAW SUMMARY (machine values, for commander/mathematician review)")
    print("=" * 70)
    print(f"N_ord measured = {found_period}")
    print(f"step3 (a) f.theta(f) trivial = {b_results['a_trivial']}")
    print(f"step3 (b) task-spec z=(xy)^-1 trivial = {b_results['b_task_trivial']}")
    print(f"step3 (b) production-code z=(yx)^-1 trivial = {b_results['b_prod_altz_trivial']}")
    print(f"step4 any-nu-trivial = {any(r[2] for r in t_results)}")


if __name__ == "__main__":
    main()
