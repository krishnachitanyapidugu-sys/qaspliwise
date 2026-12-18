---
uuid: a0b2bcd4-34b3-4c99-9ea7-6afc3fdfa812
id: TC-2607
title: Reject an expired token and record the outlet id in the rejection log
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

Verify that the logging of a rejected stale token captures outlet context along with the invalid-code outcome.

## Preconditions

'- An authenticated outlet staff user exists and is signed in at outlet O-116.
- Outlet O-116 is linked to the member's program.
- Member M-217 has token T-LOG-OUTLET issued 6 minutes ago and never used.
- Audit/log storage includes outlet id fields for scan attempts.

## Steps

1. Scan QR code token T-LOG-OUTLET.
2. Capture the response.
3. Open the corresponding rejected scan log entry.

## Expected Result

'- The response is 'Invalid code'.
- The rejected scan log entry includes outlet id O-116.
- No check-in is recorded for the token.
