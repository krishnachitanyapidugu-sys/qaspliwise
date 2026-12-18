---
uuid: b22ea33b-d5a2-47ac-a5d9-ed00efface21
id: TC-2634
title: Successful check-in timestamp is recorded when server clock is near midnight
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Edge / boundary
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Validate timestamp recording at a date boundary to ensure the record is still created correctly.

## Preconditions

'- Outlet staff user 'staff_15' is authenticated and assigned to outlet 'OUTLET-1500'.
- Token 'TOKEN-VALID-015' is valid, unused, and eligible at that outlet.
- The test environment can be scheduled near 23:59:59 server time.

## Steps

1. Wait until the server clock is within a few seconds of midnight.
2. Submit the verify request for 'TOKEN-VALID-015'.
3. Inspect the stored check-in record timestamp and outlet id.

## Expected Result

'- The check-in completes successfully.
- A timestamp is stored and reflects the actual completion time around the date boundary.
- The outlet id stored is 'OUTLET-1500'.
