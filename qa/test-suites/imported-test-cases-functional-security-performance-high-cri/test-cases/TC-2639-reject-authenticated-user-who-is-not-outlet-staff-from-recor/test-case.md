---
uuid: 043f2240-5ee9-41a6-8ad2-bbea28ff1d20
id: TC-2639
title: Reject authenticated user who is not outlet staff from recording a check-in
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

Ensure a non-staff authenticated user cannot create a check-in record with timestamp and outlet id.

## Preconditions

'- User 'member_01' is authenticated but has a non-staff role.
- Token 'TOKEN-VALID-020' is valid, unused, and eligible at outlet 'OUTLET-2000'.

## Steps

1. Authenticate as 'member_01'.
2. Submit the verify request for 'TOKEN-VALID-020'.
3. Check whether any check-in record was persisted.

## Expected Result

'- The request is rejected due to insufficient authorization.
- No check-in record is created.
- No timestamp or outlet id is stored.
