---
uuid: 5f18babb-5775-4a50-879a-bd70afc20cbe
id: TC-2621
title: Persist correct outlet id when staff scans from a different linked outlet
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

Confirm the recorded outlet id matches the outlet where the scan occurred, not the member's home outlet or program owner outlet.

## Preconditions

'- Outlet staff user 'staff_02' is authenticated and assigned to outlet 'OUTLET-200'.
- The member belongs to a program that is linked to 'OUTLET-200'.
- Token 'TOKEN-VALID-002' is valid, unexpired, and unused.
- A second outlet 'OUTLET-999' exists and is associated with the member's program but is not the current outlet.

## Steps

1. Submit the verify request for 'TOKEN-VALID-002' while authenticated as 'staff_02' at outlet 'OUTLET-200'.
2. After success, inspect the persisted check-in record created by the request.

## Expected Result

'- The check-in is recorded once.
- The stored outlet id is 'OUTLET-200'.
- The stored outlet id is not 'OUTLET-999' or any other outlet.
