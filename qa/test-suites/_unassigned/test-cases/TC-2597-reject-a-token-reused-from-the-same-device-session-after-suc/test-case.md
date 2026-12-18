---
uuid: 0578056c-f5c1-49b4-a12a-66fab2eacb58
id: TC-2597
title: Reject a token reused from the same device session after successful check-in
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

Verify that the one-time-use rule is enforced within a single staff session and the second scan is logged.

## Preconditions

'- An authenticated outlet staff user exists and is signed in on a single device/session.
- Outlet O-106 exists and is linked to the member's program.
- Member M-207 has token T-SAME-SESSION that has not yet been used.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-SAME-SESSION and complete the successful check-in.
2. Without signing out, scan the same token again in the same session.
3. Capture the response from the second scan.
4. Verify the log entry for the second scan attempt.

## Expected Result

'- The second scan is rejected.
- The response shows 'Invalid code'.
- No duplicate check-in is created.
- The second attempt is logged as a rejected reuse within the same session.
