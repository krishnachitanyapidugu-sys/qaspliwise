---
uuid: eb9d5c3e-c4e6-4041-a4c0-d31a1a7a6bf7
id: TC-2593
title: Reject a token already used at a different outlet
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

Verify that a token consumed at one outlet cannot be reused at another outlet and still returns the generic invalid-code response.

## Preconditions

'- An authenticated outlet staff user exists and is signed in at outlet O-102.
- Outlet O-102 is linked to the member's program.
- Member M-203 has token T-CROSS-OUTLET that was already used successfully for a check-in at outlet O-101.
- Audit/log storage is available for verifying rejected scan attempts.

## Steps

1. At outlet O-102, scan QR code token T-CROSS-OUTLET.
2. Observe the response.
3. Check the audit/log entry for the scan attempt.

## Expected Result

'- The scan is rejected.
- The response shows 'Invalid code'.
- No second check-in is created anywhere for T-CROSS-OUTLET.
- The rejected cross-outlet reuse attempt is logged with outlet O-102 and the actor identity.
