---
uuid: 0d748de0-2e37-4f86-880c-fd2e60004eb0
id: TC-2633
title: >-
  Successful check-in persists correct outlet id after timezone change on client
  device
suite: null
priority: MEDIUM
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Alternate flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify that client device timezone does not alter the recorded outlet id or prevent timestamp persistence.

## Preconditions

'- Outlet staff user 'staff_14' is authenticated and assigned to outlet 'OUTLET-1400'.
- The client device timezone is set differently from the outlet timezone.
- Token 'TOKEN-VALID-014' is valid, unused, and eligible.

## Steps

1. Change the client device timezone to a different timezone.
2. Submit the verify request for 'TOKEN-VALID-014'.
3. Inspect the persisted check-in record.

## Expected Result

'- The check-in succeeds.
- The record contains a timestamp.
- The record contains outlet id 'OUTLET-1400'.
- The client timezone does not change the outlet id stored.
