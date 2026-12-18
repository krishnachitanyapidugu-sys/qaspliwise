---
uuid: 9b18446e-e5f7-4110-94af-c96a91f2f4a6
id: TC-2595
title: Reject a stale token with no other token fields altered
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

Verify that age alone causes rejection even when the token format otherwise appears valid and unmodified.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-104 exists and is linked to the member's program.
- Member M-205 has a syntactically valid token T-STALE issued 10 minutes ago.
- T-STALE has never been used.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-STALE.
2. Record the response.
3. Review the rejected scan log entry.

## Expected Result

'- The token is rejected solely because it is too old.
- The response message is 'Invalid code'.
- No check-in record is created.
- The attempt is logged as a rejected scan.
