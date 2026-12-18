---
uuid: 7c010605-8d1a-4ab0-9112-bccbb8f65d3b
id: TC-2598
title: Reject a token that has expired and was never used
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

Verify that an unused token older than 2 minutes is still rejected and logged, even if all other conditions are valid.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-107 exists and is linked to the member's program.
- Member M-208 has token T-EXPIRED-UNUSED issued 30 minutes ago.
- T-EXPIRED-UNUSED has never been scanned before.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-EXPIRED-UNUSED.
2. Check the response.
3. Check the rejected attempt log.

## Expected Result

'- The scan is rejected.
- The response message is 'Invalid code'.
- No check-in record is created.
- The attempt is logged as a rejected scan due to expiration.
