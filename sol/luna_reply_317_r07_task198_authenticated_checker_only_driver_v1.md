# Luna reply 317: authenticated checker-only driver v1

Implementation status: COMPLETE.  Exactly the two authorized files were
written:

- `search/d972_r07_seven_context_roof_presentation_checker_only_gha_driver_v1.g`
- `sol/luna_reply_317_r07_task198_authenticated_checker_only_driver_v1.md`

The driver is ASCII-only and contains no task198 producer path, producer
import, producer invocation, workflow edit, staged-input edit, GAP execution,
Python execution, GHA execution, network action, or git action.

The driver pins the 44-row current independent-checker normalized cone plus
the unchanged task198 checker source and the two checker-only roots omitted
from that normalized cone (47 checker-side pins total).  It separately pins
the exact task176 production receipt and manifest used by the checker.

Captured producer authority required by the driver:

- run `33155653989`, head `bed1d5e6b41477b8799f2a33a24e46f7800f9510`
- artifact `9684074697`, artifact SHA256
  `adbd58fb887bce0b3be86ce1302447f7a1fd875607384ef39c159ba855b36840`
- receipt bytes `31017244`, SHA256
  `d4bccb2f6443acde5ebe07c3648fc9a505315fd4b2eb00e6cdbad372fa9c5f4b`
- receipt self digest
  `cdfd677f4d912232ad7d125bfec092905619e99f3d9ba9d6896614236443fec7`
- terminal `ROOF_BRIDGE_ISOMORPHISM`, rows `6441`, rows SHA256
  `e00880c01bc96ba8f0549311f4955662668d74001ecf5c06097646dad4268950`

The capture manifest is required byte-for-byte as the canonical 986-byte
ASCII object specified in task 317 (SHA256
`34b2dba916afd90e9dec51c09e4cc0ec1bafd9e1423eb2b0b3d347bbe76fcd14`).  The
producer attestation is required to bind that run, head, artifact, receipt
bytes/SHA/self digest, and terminal, with `independent_checker=absent`; its
expected 576-byte SHA256 is
`80e4372ee0ef3f2a64e6640cd833bcd8976fa7b5d76b592eec6617c50ee8c48f`.

The generated shell rejects stale aliases and owned outputs, checks all
staged pins, invokes the independent checker exactly once with the registered
14400-second, 8-GB, Q0, edge, row, operation, DAG, serialized-byte, and
checkpoint-byte limits, requires the exact positive checker line, constructs
an enriched canonical verdict with an independently computed self digest,
and writes the checker attestation and final sentinel only after all gates.
The final sentinel is the last shell write; GAP performs the post-execution
checks.

Resource/performance accounting is explicit:

- task198 producer invocations = 0
- receipt parses in checker process = 1
- independent 6441-row checker replay = 1
- process count = 1; physical checker process count = 1

The future execution remains forbidden until the parent stages the three exact
capture inputs at the prescribed `ci/in/` paths and an independent Sol(max)
audit accepts this driver.  The authenticated capture run is not being
cancelled; no A4, lift, fake-certificate, or Ihara conclusion is advanced.

Driver bytes: 37497
Driver SHA256: `99cc89f7d0fef17af4815fa23f98fa61840e6c937f7f95eeff8b0c4c7298cde2`
Reply byte length: 3420

TASK317 CHECKER-ONLY DRIVER:             COMPLETE
TASK198 PRODUCER RECOMPUTATION:          0
CAPTURE RECEIPT EXACT PIN:               PRESENT
CAPTURE MANIFEST/ATTESTATION:            EXPECTED / NOT YET STAGED
EXECUTION:                               UNEXECUTED
v220 A1:                                 3/4
A4 / LIFT / FAKE / IHARA:                NO PROGRESS

TASK317_R07_TASK198_AUTHENTICATED_CHECKER_ONLY_DRIVER_V1_COMMISSION
