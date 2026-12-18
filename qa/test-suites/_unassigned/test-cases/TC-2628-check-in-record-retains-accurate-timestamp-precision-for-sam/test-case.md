---
uuid: 9158079a-fd04-4dae-bd94-4872c7dcf2d5
id: TC-2628
title: Check-in record retains accurate timestamp precision for same-minute scans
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

Verify that multiple successful check-ins in the same minute still get individually recorded timestamps, not a collapsed minute-level value.

## Preconditions

'- Outlet staff user 'staff_09' is authenticated and assigned to outlet 'OUTLET-900'.
- Two valid unused tokens 'TOKEN-VALID-009A' and 'TOKEN-VALID-009B' exist and are eligible at that outlet.
- The system stores timestamps with at least second-level precision or equivalent unique ordering.

## Steps

1. Submit the verify request for 'TOKEN-VALID-009A' and wait for success.
2. Within the same minute, submit the verify request for 'TOKEN-VALID-009B' and wait for success.
3. Retrieve both persisted records and compare their timestamp values.

## Expected Result

'- Both check-ins are recorded successfully.
- Each record has a timestamp.
- The timestamps are stored as distinct values or maintain a correct chronological order for separate completions.
