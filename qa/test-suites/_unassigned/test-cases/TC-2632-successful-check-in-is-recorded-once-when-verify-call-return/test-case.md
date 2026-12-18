---
uuid: c30260be-1926-4918-acd5-f3e614b3afc3
id: TC-2632
title: Successful check-in is recorded once when verify call returns success response
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify that a successful verify call produces exactly one persisted check-in entry.

## Preconditions

'- Outlet staff user 'staff_13' is authenticated and assigned to outlet 'OUTLET-1300'.
- Token 'TOKEN-VALID-013' is valid, unused, and eligible at the outlet.

## Steps

1. Submit the verify request for 'TOKEN-VALID-013'.
2. Wait for the success response.
3. Query the data store for check-in records linked to 'TOKEN-VALID-013'.

## Expected Result

'- Exactly one check-in record is created for the successful scan.
- The record includes a timestamp.
- The record includes outlet id 'OUTLET-1300'.
