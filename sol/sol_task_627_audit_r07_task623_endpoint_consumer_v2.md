# Sol(max) Task627: static audit of Task623 endpoint consumer v2

Audit the implementation against the entire Task623 specification. Read:

- `sol/luna_task_623_r07_fresh_precision2_endpoint_signature_consumer_v2.md`;
- `search/d972_r07_a0_fresh_precision2_endpoint_signature_v2.py`;
- `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v2.py`;
- `.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v2.yml`;
- `sol/luna_reply_623_r07_fresh_precision2_endpoint_signature_v2.md`;
- v470, Task611, v471, Task613, and the final Task601 v1/v2 receipt contracts
  needed to type the parent.

Write only `sol/sol_reply_627_audit_r07_task623_endpoint_consumer_v2.md`.
No implementation, GHA, production, or git.

Check every numbered Task623 section in order. In particular independently
confirm or reject:

1. compatibility with Task601's removal of `derived.states` and its compact
   binary exact-leaf receipt;
2. rerunning and byte-comparing the exact Task601 checker verdict before use;
3. canonical complete-root reconstruction, including prior terms and exact
   freely reduced path multiplication;
4. eleven actual occurrence contexts, all endpoint gates, exact-path trie and
   only then complete-signature coalescence;
5. actual Task565 precision-two arithmetic, all 32,260 lower and 48,384 top
   coordinates, Task595/Task601 degree-one comparisons, and rho2 sealing;
6. checker independence and whether its live path really recomputes those
   coordinates rather than unconditionally returning NOT_READY;
7. whether fixtures reach production predicates rather than toy dictionaries;
8. workflow pins, success-only artifact publication, inert fire gate, and
   resource caps.

Root has already observed likely blockers: both sides read a removed
`derived.states`; the producer does not parse the compact leaf protocol; the
checker appears to have no full target/residual replay and deliberately fails
its live path. Treat these as hypotheses to verify, not instructions to agree.

Give a finite, prioritized repair list with exact source surfaces. Classify
`PASS`, `PASS_AFTER_REPAIR`, or `FAIL`. Keep all grade2/A0/fake/Ihara claims
false and `verified=false`. Do not re-audit row36/648/A4 or widen scope.

