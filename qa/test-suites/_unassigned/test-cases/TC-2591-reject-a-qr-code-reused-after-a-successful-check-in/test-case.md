---
uuid: 0b832879-7628-4714-b896-daa8c57ac667
id: TC-2591
title: Reject a QR code reused after a successful check-in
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

Verify that a token already consumed for one check-in cannot be scanned again and is rejected with the generic invalid-code response and logged.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-100 exists and is linked to the member's program.
- Member M-201 has a QR check-in token T-USED that was already accepted once at outlet O-100.
- The original successful check-in exists in persistence for T-USED.
- Audit/log storage is available for verifying rejected scan attempts.

## Steps

1. Open the outlet staff scan flow.
2. Scan QR code token T-USED a second time.
3. Check the API/UI response.
4. Inspect the audit/log records for the second scan attempt.

## Expected Result

'- The second scan is rejected.
- The response shows the message 'Invalid code'.
- No additional check-in record is created for T-USED.
- The reuse attempt is logged as a rejected scan with the actor identity, outlet id, and token reference.
