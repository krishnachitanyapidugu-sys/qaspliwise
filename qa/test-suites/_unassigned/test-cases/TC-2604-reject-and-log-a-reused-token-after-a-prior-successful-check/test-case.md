---
uuid: 0f51b2b3-23e7-408d-aff7-40de9e020653
id: TC-2604
title: >-
  Reject and log a reused token after a prior successful check-in record exists
  in persistent storage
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

Verify that persistence of the original check-in prevents a later duplicate scan from being accepted.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-113 exists and is linked to the member's program.
- Member M-214 has token T-PERSIST already stored with one successful check-in record in the database.
- The token has not expired since the original use.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-PERSIST.
2. Inspect the response.
3. Verify the database still contains only the original check-in record.
4. Review the rejection log.

## Expected Result

'- The scan is rejected.
- The response shows 'Invalid code'.
- No new check-in record is added to persistence.
- The rejected attempt is logged.
