---
uuid: ceac2507-863e-4dc7-a393-9fb3f95aca15
id: TC-2629
title: >-
  Successful scan records check-in even when member name contains special
  characters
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

Verify that member data complexity does not prevent persistence of timestamp and outlet id for a successful scan.

## Preconditions

'- Outlet staff user 'staff_10' is authenticated and assigned to outlet 'OUTLET-1000'.
- A valid member exists with first name containing non-ASCII or apostrophe characters, such as 'Zoë' or 'O'Neil'.
- Token 'TOKEN-VALID-010' is valid, unused, and eligible at the outlet.

## Steps

1. Submit the verify request for 'TOKEN-VALID-010'.
2. Confirm the request succeeds.
3. Inspect the persisted check-in record.

## Expected Result

'- The check-in is recorded successfully.
- The record includes a timestamp.
- The record includes outlet id 'OUTLET-1000'.
- Special characters in unrelated member data do not prevent persistence.
