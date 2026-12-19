# Luna Task895 -- physical-connection v11 semantic artifact layout repair

You are Luna.  Repair only the ordinary-production failure of GHA
`33875933747/1`, job `101032793346`.  Read AGENTS.md, workflow v10, Luna
Reply891 and Sol(max) Reply892 completely.  Do not change either accepted
executable, redesign the workflow, run GHA, use Git/credentials, or add
hardening.

The exact failure after steps 1--16 passed was:

```text
[Errno 2] No such file or directory:
/home/runner/work/_temp/semantic/prepare-receipt.json
```

Independent download of the pinned 24,694-byte artifact shows this exact
internal roster:

```text
task729-six-receipts/prepare-receipt.json
task729-six-receipts/block-0-receipt.json
task729-six-receipts/block-1-receipt.json
task729-six-receipts/block-2-receipt.json
task729-six-receipts/block-3-receipt.json
task729-six-receipts/join-receipt.json
task757-checker-only-output/independent-result.json
task757-checker-only-output/workflow-receipt.json
```

Create only:

1. `.github/workflows/d972-r07-canonical-p1-physical-connection-v11.yml`;
2. `sol/luna_reply_895_r07_physical_connection_semantic_layout_v11.md`.

Start from v10 byte-for-byte.  Change only version/marker/upload labels and
the eight semantic-artifact CLI paths in the authenticated producer command
to the two exact subdirectories above.  Use exactly one new marker
`[task895-physical-connection-v11]`.  Preserve all authority queries,
repository guards, source/executable hashes, v6/v7 executables, resource
caps, resume/publication boundary and final checker command.

Extract and `bash -n` every run block/heredoc, safely parse YAML, compile both
Python heredocs and the accepted executables, run their bounded selftests,
and make a tiny temporary directory with exactly the eight paths above to
prove every revised argument resolves and that the eight old flat paths do
not.  Do not download/open any large production artifact.

Report exact byte/LF/SHA-256 receipt and semantic diff.  End with

```text
READY_FOR_SOL_AUDIT=yes or no
PHYSICAL_CONNECTION=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```
