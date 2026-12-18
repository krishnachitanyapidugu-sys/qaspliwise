---
uuid: 4f79ef02-f4ba-4d2a-9fe0-d95efb970c04
id: TC-2622
title: Timestamp is written in the same transaction as successful check-in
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

Verify that the record is created with a timestamp immediately when the successful scan completes, not later as a delayed background update.

## Preconditions

'- Outlet staff user 'staff_03' is authenticated and assigned to outlet 'OUTLET-300'.
- Member token 'TOKEN-VALID-003' is valid, unexpired, and unused.
- The data store allows observing record creation time and persisted timestamp values.

## Steps

1. Capture the current server time as close as possible to request submission.
2. Send the verify request for 'TOKEN-VALID-003' as 'staff_03'.
3. Capture the record creation time and persisted timestamp from the stored check-in record.
4. Compare the persisted timestamp to the request time window.

## Expected Result

'- The check-in record is created as part of the successful request.
- The persisted timestamp falls within the request execution window.
- No separate delayed update is required for the timestamp to appear.
