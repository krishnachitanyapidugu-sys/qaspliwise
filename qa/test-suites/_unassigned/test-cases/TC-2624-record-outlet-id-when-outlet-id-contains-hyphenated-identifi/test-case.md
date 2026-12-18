---
uuid: ad0ced81-6350-4216-8bd2-53cb47bb2055
id: TC-2624
title: Record outlet id when outlet id contains hyphenated identifier format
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

Verify persistence works correctly when the outlet id uses a realistic alphanumeric/hyphenated identifier format.

## Preconditions

'- Outlet staff user 'staff_05' is authenticated and assigned to outlet 'OUTLET-NORTH-01'.
- A valid unused token 'TOKEN-VALID-005' exists for a member eligible at that outlet.

## Steps

1. Send the verify request for 'TOKEN-VALID-005' as 'staff_05'.
2. Inspect the created check-in record in the data store.

## Expected Result

'- The check-in succeeds.
- The record is created with a timestamp.
- The outlet id is stored exactly as 'OUTLET-NORTH-01'.
