---
uuid: daf4f716-b033-4a0b-a248-fc9bddbc7ae8
id: TC-2644
title: >-
  Concurrent successful scan does not create duplicate persisted records for one
  token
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

Validate that a single valid token used in near-simultaneous requests still results in only one recorded check-in if one succeeds and the other is rejected by token reuse logic.

## Preconditions

'- Outlet staff user 'staff_23' is authenticated and assigned to outlet 'OUTLET-2300'.
- Token 'TOKEN-RACE-023' is valid, unused, and eligible.
- The system can issue two near-simultaneous requests from the same staff principal.

## Steps

1. Submit two verify requests for 'TOKEN-RACE-023' as close together as possible.
2. Wait for both responses.
3. Query the record store for entries created for 'TOKEN-RACE-023'.

## Expected Result

'- At most one check-in record is created for the token.
- Any successful completion is recorded with a timestamp and outlet id 'OUTLET-2300'.
- No duplicate successful records exist for the same token.
