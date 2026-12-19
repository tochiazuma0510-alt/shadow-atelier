# Task678 reply

F668-3 is complete. One production roster validator, shared by real ingest and
the bounded fixtures, now requires four old blocks and four packets in exact
character order, matching old indices/block/record characters, cursor-derived
origin ranges `[0,2064]`, `[2064,4120]`, `[4120,6176]`, `[6176,8232]`, exactly
8232 consecutively identified origins with a recomputed canonical digest, and
each packet's character/count/digest binding before typed blob authentication.

Serial `py_compile` passed. The helper selftest passed with 11 live roster
mutations covering old-block swap/index/character, record character, origin
range, origin identity/digest, and packet swap/character/count/digest. The
preserved Task673 and Task676 fixtures also passed. One real prepare replay
passed with terminal `TASK554_PREPARE_PRODUCER_INGEST_READY`, ranks
`[505,503,503,503]`, 8232 origins, and 188,958,668 authenticated blob bytes.

F668-4 through F668-7 and the actual row-lead scan remain pending. This is a
candidate only; `verified=false`. No checker, workflow, proof, git, GHA,
download, or parallel Python was used.

READY_FOR_NEXT_F668_SLICE
