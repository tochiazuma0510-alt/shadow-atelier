import json
import sys
from pathlib import Path
from collections import deque
from math import gcd
from datetime import datetime, timezone

sys.path.insert(0, "search")
import koubou158_L3_core_v1_1 as core  # noqa: E402

ROOT = Path(".")
q3_path = ROOT / core.Q3_CHIEF
sha = core.sha_file(q3_path)
size = q3_path.stat().st_size
assert sha == core.Q3_CHIEF_SHA
assert size == core.Q3_CHIEF_BYTES
q3 = json.loads(q3_path.read_text(encoding="utf-8"))
e4 = core.E4(q3)

now = datetime.now(timezone.utc).isoformat()

# ---------- Task 1 (M2): a12 order + outside_residues cross-check ----------
a12 = e4.gen(1)
cur = a12
L_ord = 1
while cur != e4.identity:
    cur = e4.mul(cur, a12)
    L_ord += 1

perm_only_order = 1
p = a12[0]
cp = p
while cp != core.perm_one(e4.degree):
    cp = core.perm_mul(cp, p)
    perm_only_order += 1
pc_only_order = 1
pcur = a12[1]
while pcur != e4.pc.one():
    pcur = e4.pc.mul(pcur, a12[1])
    pc_only_order += 1

receipt_set = sorted(q3["canonical_roof_powers"]["outside_residues_complete_mod9"])
gcd_reading_set = sorted({m % 9 for m in range(9) if gcd(2 * m + 1, 9) == 1})
notdiv3_reading_set = sorted({e for e in range(1, 9) if e % 3 != 0})

roofkey_row37 = q3["selected_solution"]["roof_key"]
roof_row_index = q3["selected_solution"]["roof_row_index"]
marking_m_frozen = q3["selected_solution"]["marking_m"]

m2_cert = {
    "schema": "koubou158-M2-msweep/v1",
    "generated_at_utc": now,
    "grade": "partial measurement -- step 1 (L_ord) and the outside_residues_complete_mod9 spot-check are DIRECTLY COMPUTED and settled; steps 2-3 (the roofkey(m1, FIXED_WORD) sweep and its L3-radical membership follow-through) are NOT EXECUTED -- blocked on a genuine convention ambiguity in the receipt, reported below rather than guessed (per task instruction).",
    "input_provenance": {
        "q3_chief_receipt": {
            "path": str(core.Q3_CHIEF).replace("\\", "/"),
            "sha256": sha,
            "bytes": size,
        },
        "l3_core": {"path": "search/koubou158_L3_core_v1_1.py"},
    },
    "step1_L_ord": {
        "definition": "order of a12 = e4.gen(1) (PB4 marked_generators label 'a12', formulas.presentations.PB4.labels[0]) computed directly in E4 = Q4 x Pi4[3] by repeated e4.mul until identity is reached",
        "L_ord": L_ord,
        "component_orders_for_reference": {
            "perm_component_order_in_Q4_alone": perm_only_order,
            "pc_component_order_in_Pi4[3]_alone": pc_only_order,
            "note": "L_ord = lcm(perm_order, pc_order) as expected for componentwise multiplication in the E4=Q4 x Pi4[3] direct-product structure; L_ord=18 is NOT the same object as canonical_roof_powers' order-9 orbit -- that orbit powers a DIFFERENT base word (frozen row19 of the 972-row word-key artifact, itself a composite word, not literally a12), confirmed by direct inspection of search/d972_b345_q3_chief_v1.g's D972Q3CanonicalPowers function (base:=wordsObj.rows[19].word, not the raw generator a12).",
        },
    },
    "outside_residues_complete_mod9_crosscheck": {
        "receipt_value": receipt_set,
        "task_proposed_formula_value_{m_mod_9:_gcd(2m+1,9)=1}_for_m=0..8": gcd_reading_set,
        "matches_task_proposed_formula": receipt_set == gcd_reading_set,
        "actual_generating_rule_found_in_producer": "search/d972_b345_q3_chief_v1.g line ~954: outside:=all{[1,2,4,5,7,8]} -- i.e. {e in 1..8 : e mod 3 != 0} (exponents of the order-9 GT-compose orbit that are NOT divisible by 3), a literal constant list, not derived from a gcd(2m+1,9) formula anywhere in the source",
        "actual_generating_rule_value_{e_in_1..8:_e_mod_3!=0}": notdiv3_reading_set,
        "matches_actual_generating_rule": receipt_set == notdiv3_reading_set,
        "verdict": "The task's proposed working-hypothesis formula {m mod 9 : gcd(2m+1,9)=1} = {0,2,3,5,6,8} does NOT match the receipt's outside_residues_complete_mod9=[1,2,4,5,7,8]. The receipt's set instead matches the much simpler literal reading 'exponents 1..8 not divisible by 3' (i.e. NOT the identity/order-9-wraparound points 0,3,6 of the order-9 orbit). This is a documentary fact about the producer's own constant, not a re-derivation of why M_ord=9 -- flagging the mismatch as instructed rather than silently accepting or silently correcting the task's working hypothesis.",
    },
    "steps2_3_roofkey_sweep": {
        "status": "NOT EXECUTED -- blocked, reported rather than guessed",
        "roof_row37_target": {
            "roof_row_index": roof_row_index,
            "roof_key": roofkey_row37,
            "marking_m_in_selected_solution": marking_m_frozen,
        },
        "why_blocked": [
            "canonical_roof_powers computes 'roof_key' as a ONE-argument function of a WORD: pow.key := row[2] from the frozen 972-row word-key artifact, looked up by exact coarse-key match on [0, EvalGroupWord(word,[px,py]), EvalGroupWord(word,[gx,gy])] (search/d972_b345_q3_chief_v1.g D972Q3CanonicalPowers, lines ~858-973). It never takes a second free word argument. There is no 'roofkey(m1, w)' two-argument function defined anywhere in the receipt or its producer scripts.",
            "the 'exponent' field in canonical_roof_powers/direct_word_scan (0..9, roof_key of row37 = exponent 2) is NOT a power of a12 -- it indexes GT-compose iterates of a DIFFERENT base word (frozen row19, a 24-letter composite pure-braid word), built via D972Q3GTComposeM0, not by literal group-power of a single marked generator. So 'roofkey(m1,...)' cannot simply mean 'apply canonical_roof_powers.rows[m1].key' once m1 ranges over 0..17 (L_ord=18) -- the roof orbit only has 10 defined points (exponent 0..9, period 9), not 18.",
            "the task's FIXED_WORD (from search/koubou158_L3_core_v1_1.py) was checked and found to be BYTE-IDENTICAL to canonical_roof_powers.rows[exponent=2].word (=row37's word, =selected_solution.typed_source_word, since selected_solution.correction_word=[] i.e. the identity correction was chosen). So FIXED_WORD is not an independent probe word -- it already IS the row37 roof-power word. This makes 'roofkey(m1, FIXED_WORD)' read most naturally as 'recompute roofkey at marking m1 instead of the frozen marking_m=0', generalizing the selected_solution.marking_m field -- but marking_m:=0 is a LITERAL HARDCODED CONSTANT in the producer (search/d972_b345_q3_chief_v1.g line ~1192, 'marking_m:=0'), not the output of any m-dependent computation. No m-parametrized construction of 'marking_m' exists anywhere in the codebase to generalize.",
            "tracing the underlying 'key' format itself ([stage, pair-encoded-P-image, pair-encoded-G9-image]) back to its origin (search/d972_b4_word_key_artifact_v1.g line 70: B4WKkey:=[B4WKSh.m, D972Can9(B4WKfirst), D972Can4(B4WKsecond)]) shows the encoding functions D972Can9/D972Can4 and the base scan D972BuildBase/D972ScanCalibrationBase live in yet another, older layer (search/d972_dovetail_worker_v1.g, loaded via a source-prefix trick), from the earlier 972-shadow campaign -- a prior session (search/certs/koubou158_M1M2_findex_v1_20260822.json, a DIFFERENT M1/M2 task about a subgroup M, not this m1) explicitly found that layer's defining homomorphism/subgroup data NOT reconstructible without guessing and stopped for the same reason.",
        ],
        "concrete_question_for_the_designer": "What word, as a function of m1 and FIXED_WORD, is 'roofkey(m1, FIXED_WORD)' supposed to be evaluated on -- e.g. (i) a12^m1 * FIXED_WORD (left-multiply), (ii) FIXED_WORD * a12^m1 (right-multiply), (iii) a12^m1 * FIXED_WORD * a12^-m1 (conjugate), or (iv) something else entirely -- and is the resulting 'roofkey' the SAME coarse [P,G9]-level key format as canonical_roof_powers.rows[*].key (which would require replaying D972Q3EvalGroupWord+D972Can9/D972Can4 in GAP), or a new key defined directly on the L3 core's E4=Q4 x Pi4[3] representation?",
    },
}

out_path = ROOT / "search/certs/koubou158_M2_msweep_v1_20260822.json"
text = json.dumps(m2_cert, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
out_path.write_text(text, encoding="utf-8")
readback = out_path.read_text(encoding="utf-8")
assert readback == text, "M2 cert checked-write readback MISMATCH"
print("wrote", out_path, len(text), "bytes; readback OK")

# ---------- Task 2: E4 roof fibre order ----------
gens6 = e4.marks_pc
pc = e4.pc
seen = {pc.one()}
queue = deque([pc.one()])
while queue:
    v = queue.popleft()
    for g in gens6:
        nv = pc.mul(v, g)
        if nv not in seen:
            seen.add(nv)
            queue.append(nv)
marks_pc_span_order = len(seen)

seen_full = {pc.one()}
queue = deque([pc.one()])
gens10 = [core.gen_pcvec(i) for i in range(1, core.N_GEN + 1)]
while queue:
    v = queue.popleft()
    for g in gens10:
        nv = pc.mul(v, g)
        if nv not in seen_full:
            seen_full.add(nv)
            queue.append(nv)
pi4_standalone_order = len(seen_full)

lib_path = ROOT / "search/koubou157f_q3_chief_lib_v1.g"
lib_sha = core.sha_file(lib_path)
lib_size = lib_path.stat().st_size

e4_cert = {
    "schema": "koubou158-E4-roof-fibre/v1",
    "generated_at_utc": now,
    "grade": "documentary claim (koubou157f_q3_chief_lib_v1.g, pullback_certified record) cross-checked by direct BFS computation in the shared L3 core (search/koubou158_L3_core_v1_1.py); the BFS confirms the generation-surjectivity ingredient of the claim but does NOT independently re-derive the Goursat/common-quotient argument itself (that argument's stated reason, 'Q0_ab and Q4_ab have trivial 3-primary part', is quoted verbatim, not re-proved here)",
    "question": "E4 stage roof fibre order: 27 or 3^10 (=|Pi4[3]|=59049)?",
    "answer": "3^10 = 59049 (NOT 27). The 27-element fibre belongs to a DIFFERENT, lower stage (E3/Q0 correction fibre) -- see koubou158_M1M2_findex_v1 cert's warning (b): 'correction_fibre_size=27 is an E3-LEVEL quantity, NOT the q3-stage index -- these are DIFFERENT STAGES'.",
    "source_of_documentary_claim": {
        "path": "search/koubou157f_q3_chief_lib_v1.g",
        "sha256": lib_sha,
        "bytes": lib_size,
        "lines_quoted": "~1573-1593 (typedBoundary record)",
        "pullback_required_definitions_verbatim": "Q4=PB4/M4; P4=PB4/N4(3); C4=PB4/(M4*N4(3)); K4=M4 intersection N4(3); E4=PB4/K4",
        "square_verbatim": "E4 = Q4 x_C4 P4",
        "kernel_verbatim": "V=ker(E4->Q4)",
        "pullback_certified_verbatim": {
            "E3": "Q0 x Pi3[3]",
            "E4": "Q4 x Pi4[3]",
            "V": "Pi4[3]",
            "V_to_Pi4_injective": True,
            "reason": "Q0_ab and Q4_ab have trivial 3-primary part",
        },
        "common_quotient_C4_trivial_verbatim": True,
        "actual_coarse_trivial_correction_fibre_order_verbatim": 27,
        "note_on_27_vs_this_kernel": "the '27' recorded a few lines away in the SAME typedBoundary record (actual_coarse_trivial_correction_fibre_order:=27) is explicitly a SEPARATE field from V/pullback_certified -- it is the coarse-trivial exact-word-correction fibre used by the q3 roof/correction search (the Q0=PxG9-level B(2,3) correction group), not ker(E4->Q4). The two 27s that could be confused (E3-level correction fibre order 27, and a naive guess that E4's kernel might also be 27) are different objects; the record keeps them as separate fields in the same rec(), consistent with this reading.",
    },
    "direct_computation_cross_check": {
        "method": "BFS over Pi4[3] (the shared L3 core's IndependentPc, order-3 exponent group) starting from the identity, using ONLY the 6 marks_pc images of E4's actual marked generators (e4.marks_pc, i.e. the pc-components of the SAME 6 generators that generate the E4 subgroup used throughout the L3/M2 lane) -- this directly tests whether the projection of the generated E4 subgroup onto its Pi4[3] factor is surjective, the concrete ingredient the Goursat/pullback argument needs to conclude ker(E4->Q4)=full Pi4[3] given the (separately documented, not re-derived here) C4-trivial fact.",
        "marks_pc_generators_are_literal_standard_basis_e1..e6": True,
        "span_of_marks_pc[1..6]_via_BFS": marks_pc_span_order,
        "standalone_Pi4[3]_order_via_full_10-generator_BFS": pi4_standalone_order,
        "receipt_PB4_order_decimal": q3["groups"]["PB4"]["order_decimal"],
        "conclusion": "marks_pc[1..6] alone already generate all 59049 elements of Pi4[3] (matches the independently-computed full order via all 10 pc-generators, and matches receipt PB4.order_decimal='59049'). This confirms the projection of E4's generating set onto the Pi4[3] factor is surjective -- consistent with, and a genuine independent numerical check supporting, the corpus's V=Pi4[3] (order 3^10) claim. It does NOT by itself prove ker(E4->Q4)=Pi4[3] (that final step relies on the documented C4-trivial/Goursat argument, quoted above, which was not re-derived from scratch here -- full literal enumeration of ker(E4->Q4) is computationally infeasible since |Q4|=583152628325845597028352).",
    },
    "input_provenance": {
        "q3_chief_receipt": {
            "path": str(core.Q3_CHIEF).replace("\\", "/"),
            "sha256": sha,
            "bytes": size,
        }
    },
}

out_path2 = ROOT / "search/certs/koubou158_E4_roof_fibre_v1_20260822.json"
text2 = json.dumps(e4_cert, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
out_path2.write_text(text2, encoding="utf-8")
readback2 = out_path2.read_text(encoding="utf-8")
assert readback2 == text2, "E4 fibre cert checked-write readback MISMATCH"
print("wrote", out_path2, len(text2), "bytes; readback OK")
