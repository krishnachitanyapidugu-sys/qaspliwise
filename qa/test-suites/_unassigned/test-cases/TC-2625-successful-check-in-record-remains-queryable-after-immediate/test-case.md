---
uuid: 53b57202-6887-4c36-8297-24c515ebb3d1
id: TC-2625
title: Successful check-in record remains queryable after immediate read after write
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

Confirm the timestamp and outlet id are available immediately after a successful check-in completes.

## Preconditions

'- Outlet staff user 'staff_06' is authenticated and assigned to outlet 'OUTLET-600'.
- Token 'TOKEN-VALID-006' is valid, unexpired, unused, and eligible at 'OUTLET-600'.
- The system supports immediate retrieval of the most recent check-in record.

## Steps

1. Submit the verify request for 'TOKEN-VALID-006'.
2. Immediately query the record store for the created check-in.
3. Read the timestamp and outlet id fields from the record.

## Expected Result

'- The record is available immediately after the request completes.
- The timestamp field is populated.
- The outlet id field equals 'OUTLET-600'.
