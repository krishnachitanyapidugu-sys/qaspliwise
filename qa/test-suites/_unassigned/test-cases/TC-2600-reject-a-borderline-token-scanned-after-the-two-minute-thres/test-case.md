---
uuid: e4e7bff3-5f3e-411f-b0d0-127029358f21
id: TC-2600
title: >-
  Reject a borderline token scanned after the two-minute threshold but before a
  refresh
suite: null
priority: MEDIUM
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

Verify that a token that has just crossed the age threshold is rejected even if it is otherwise still visible in the scanner UI.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-109 exists and is linked to the member's program.
- Member M-210 has token T-JUST-EXPIRED issued exactly 2 minutes and 2 seconds before the scan.
- The scanner UI is open and ready to capture a QR code.
- Audit/log storage is available.

## Steps

1. Keep the scanner UI open until the token age reaches 2 minutes and 2 seconds.
2. Scan QR code token T-JUST-EXPIRED.
3. Record the response shown to the staff member.
4. Verify the attempt is logged.

## Expected Result

'- The scan is rejected.
- The user sees 'Invalid code'.
- No check-in is recorded.
- The rejected scan is written to the log.
