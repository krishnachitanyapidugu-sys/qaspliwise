---
uuid: 2371b14e-ac7c-4047-8b2e-845e96c97e0e
id: TC-2630
title: Authenticated outlet staff can record check-in at their assigned outlet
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

Validate the core success path that a legitimate outlet staff member can complete a check-in and create a persisted record.

## Preconditions

'- User 'staff_11' is authenticated with an outlet staff role.
- 'staff_11' is assigned to outlet 'OUTLET-1100'.
- Token 'TOKEN-VALID-011' is valid, unused, and eligible at that outlet.

## Steps

1. As 'staff_11', submit the verify request for 'TOKEN-VALID-011'.
2. Wait for the verify flow to complete successfully.
3. Retrieve the resulting check-in record.

## Expected Result

'- The check-in completes successfully.
- A check-in record is created.
- The record contains a timestamp.
- The record contains outlet id 'OUTLET-1100'.
