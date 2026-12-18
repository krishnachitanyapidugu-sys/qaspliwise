---
uuid: 37c59639-93a6-435e-992f-15925ef863b0
id: TC-2642
title: Do not persist a record when outlet is not linked to the member's program
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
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

Confirm a not-eligible-at-this-outlet response does not write a check-in record.

## Preconditions

'- Outlet staff user 'staff_21' is authenticated and assigned to outlet 'OUTLET-2100'.
- Token 'TOKEN-NOT-ELIGIBLE-021' belongs to a member whose program is not linked to 'OUTLET-2100'.

## Steps

1. Submit the verify request for 'TOKEN-NOT-ELIGIBLE-021'.
2. Observe the response.
3. Verify no check-in record exists for the token.

## Expected Result

'- The request is rejected with the not eligible outcome.
- No check-in record is created.
- No timestamp or outlet id is stored.
