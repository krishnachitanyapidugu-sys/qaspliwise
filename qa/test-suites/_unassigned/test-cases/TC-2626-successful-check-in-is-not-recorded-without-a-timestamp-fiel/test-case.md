---
uuid: 8b1f675a-0ed6-44bf-a11f-16b0625bc437
id: TC-2626
title: Successful check-in is not recorded without a timestamp field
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

Validate that a persisted successful check-in always includes a timestamp and never stores a null or empty timestamp.

## Preconditions

'- Outlet staff user 'staff_07' is authenticated and assigned to outlet 'OUTLET-700'.
- Token 'TOKEN-VALID-007' is valid, unexpired, unused, and eligible at that outlet.

## Steps

1. Perform the verify request for 'TOKEN-VALID-007'.
2. Inspect the persisted check-in record fields.

## Expected Result

'- The check-in completes successfully.
- The persisted record contains a timestamp value.
- The timestamp is neither null nor empty.
