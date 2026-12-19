# Luna task 157b — WO-157-2 83 checker next version

Role: Luna implementer. Preserve all v1/v1_1 evidence files. No git operations.

Read first:

- `ops/inbox_codex/sol_task_157_atype_results.txt`, WO-157-2
- `sol/sol_reply_156_c3lift.md` lines 175–199
- `scratchpad/gt_grt_dictionary_memo_v1.md` §8.4
- `crosscheck/check_koubou83_A2_full48_v1.py`
- `scratchpad/koubou83_c3lift_check_v1_1.g` around lines 188–275 and its cert writer

Implement:

1. Create `crosscheck/check_koubou83_A2_full48_v2.py`, leaving v1 byte-for-byte unchanged.
2. Add a mandatory, fail-closed W-1 semantic gate using an explicitly fixed noncommutative fixture. It must assert the paper-aware ν=1 identity
   `f1^-1 * sigma2 * f1 = x * sigma2 * x^-1`, `f1 = y*x^-1`,
   and assert that the former GAP/raw-order error fails on the same fixture. A commutative, cyclic, or empty fixture is forbidden. Emit the fixture, both evaluations, and booleans into the verdict.
3. Machine-generate an `ad_convention` block containing at least:
   `paper_ad_x(u)=x*u*x^-1`; `gap_power_convention: u^x=x^-1*u*x`; the actual label used by the implementation; ν-to-action-class table; noncentral fixture assertion result; `word_convention_id`; `action_convention_id`; checker source SHA-256.
4. Version output schema/path to v2 and preserve the v1 output. Avoid self-hash fixed-point mistakes: source SHA may be computed at runtime, not embedded in the source.
5. The stale comments cited by the mail are actually in `scratchpad/koubou83_c3lift_check_v1_1.g`, not the Python v1 path. Preserve v1_1 and create a versioned successor `scratchpad/koubou83_c3lift_check_v1_2.g` that corrects the `m=0 only` / `m=0 so u=1` comments. If adding the same W-1/ad-convention output to that GAP successor is practical and fail-closed, do so; otherwise state precisely why the Python v2 is the requested enforcement point and what remains.
6. Run bounded syntax/self-tests and the checker if it completes promptly. If it becomes heavy, stop and report a GHA command instead. Do not claim `verified`.

Write a full implementation report to `sol/luna_reply_157b_83_checker_v2.md`, including changed paths, commands, exit codes, verdict digest if generated, and limitations.
