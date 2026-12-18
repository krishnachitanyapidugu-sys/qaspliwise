---
uuid: 2443c0dc-ee52-4419-8a9e-25d815a1fcab
id: TC-2641
title: Tampered token does not create a timestamped outlet record
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: CRITICAL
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

Ensure an altered QR token is rejected without persisting a check-in record.

## Preconditions

'- Outlet staff user 'staff_20' is authenticated and assigned to outlet 'OUTLET-2000'.
- A valid original token exists, and a tampered version 'TOKEN-TAMPERED-020' has been altered from it.

## Steps

1. Submit the verify request using 'TOKEN-TAMPERED-020'.
2. Observe the response.
3. Search the check-in store for any record linked to the tampered token.

## Expected Result

'- The request is rejected with the invalid code outcome.
- No check-in record is created for the tampered token.
- No timestamp or outlet id is persisted.
