---
uuid: a1c9c385-2f6e-48f2-ad59-221d318aced3
id: TC-2594
title: Reject a token reused immediately after a successful check-in
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Security
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify that rapid consecutive scans of the same token after one successful use are rejected and logged.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-103 exists and is linked to the member's program.
- Member M-204 has token T-REPEAT that can be scanned at the outlet.
- T-REPEAT has not yet been used at the start of the test.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-REPEAT and confirm it is accepted by the system in the first attempt.
2. Immediately scan the same QR code token T-REPEAT again.
3. Capture the second response.
4. Verify the log entry for the second scan.

## Expected Result

'- The first scan succeeds.
- The immediate second scan is rejected.
- The second response shows 'Invalid code'.
- The second attempt is logged as a rejected reuse attempt.
