# Luna reply 538 — PSL(2,8)-504 occurrence floor

Status: `PSL504_FLOOR_MEMBER` (quotient MEMBER only; not an A0 MEMBER claim).
Task537 descent precondition is present and PASS:
`PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR`.

## Reproduction

```text
python -u search/d972_r07_a0_psl504_occurrence_floor_v1.py
python -u search/check_d972_r07_a0_psl504_occurrence_floor_v1.py
```

Both processes independently returned the same core result:

```text
group_size                    504
occurrence_ambient_key_count  6056
seed_rank                     21
exhausted_correction_rank    505
action_attempts              2020
action_rises                 484
physical_image_rank          407
target_pair                   [0, 0]
target_remainder_nnz         0
target_remainder_digest      4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
terminal                     PSL504_FLOOR_MEMBER
```

The producer checked all 44 occurrence seed identities, PB3 marking/boundary,
both base hexagons, divisibility by 18, and all 44 direct
`physical_G(g760*r_i)-physical_G(g760)` versus fixed aggregation rows.
The independent checker used a different group enumeration and reverse pivot
order, rebuilt the six substitutions, Fox rows, action closure, aggregation,
target, and all-44 direct rows; it agreed entrywise on the terminal data.

The producer emitted 505 retained occurrence-basis nodes with normalized
seed/action expressions and 407 image-basis coefficients; the target reduces
to zero in that image. No order-2916 lift, A0 common word, fake, Ihara, or
Lean verification is asserted.

## Frozen input hashes

```text
scratchpad/a0_paper_words_v1.json
  90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893
scratchpad/fuda1_a0_rmax_data.g
  625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba
scratchpad/a0_paper_coarse_v2.py
  d2844ed315b6e7702a841ccd06a210d6f2e90b956161a2c132bf4d9a66daacd8
sol/fable_reply_r07_a0_paper_closure_v1.md
  24ce12d320b56e732f84f97c781f335e8f338af8d3f83dbe33f51131fef471c9
sol/proof_r07_a0_seed12_coarse_obstruction_live_bridge_v436.md
  8313658565f6cd29d49f8ce910e86f7867674fdbf14693f03414d7f3cb6785ed
sol/proof_r07_a0_psl504_occurrence_floor_v437.md
  4671e1f46e5489355b850e7f2c04d73d36d96d7eca1feadde199b56ae273e3d6
sol/sol_reply_537_audit_r07_a0_psl504_floor_v1.md
  b331fea766aef5287f52dad25b01b70711b658c54294b5217afe2e1c0d79d002
```

Downstream flags: `A0_NONMEMBER=false`, `A0_COMMON=false`, `FAKE=false`,
`IHARA=false`, `verified=false`; `quotient_member=true`.

`R07_A0_PSL504_OCCURRENCE_FLOOR_V1`
