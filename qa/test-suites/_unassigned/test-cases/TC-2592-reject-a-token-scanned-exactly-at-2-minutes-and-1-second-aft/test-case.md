---
uuid: 9e565b6e-f4d7-4b3d-a15a-b5007d92eac6
id: TC-2592
title: Reject a token scanned exactly at 2 minutes and 1 second after issuance
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Edge / boundary
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify the boundary behavior for a token that is just beyond the allowed age window.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-101 exists and is linked to the member's program.
- Member M-202 has a QR check-in token T-BOUNDARY issued 2 minutes and 1 second ago.
- T-BOUNDARY has not been used before.
- System time is known and stable for the test.

## Steps

1. At the recorded current time, scan QR code token T-BOUNDARY.
2. Capture the response.
3. Verify logs for the attempt.

## Expected Result

'- The scan is rejected.
- The response message is exactly 'Invalid code'.
- No check-in is recorded for T-BOUNDARY.
- The rejected attempt is logged.
