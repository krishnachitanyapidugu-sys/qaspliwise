---
uuid: ad5ab287-e4c4-4af7-92b2-103b50e2aac7
id: TC-2590
title: Reject a QR code that expired just over the 2-minute limit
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

Verify that a check-in token older than 2 minutes is rejected with the generic invalid-code response and the scan attempt is logged.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-100 exists and is linked to the member's program.
- A member M-200 exists with a QR check-in token T-OLD issued at exactly 2 minutes and 1 second before the scan time.
- Token T-OLD has never been used for a check-in before.
- Audit/log storage is available for verifying rejected scan attempts.

## Steps

1. Open the outlet staff scan flow.
2. Scan QR code token T-OLD.
3. Check the API/UI response.
4. Inspect the audit/log records for the scan attempt.

## Expected Result

'- The scan is rejected.
- The response shows the message 'Invalid code'.
- No check-in is created for T-OLD.
- A rejected scan attempt is written to the log with the token reference, outlet id, actor identity, and rejection reason.
