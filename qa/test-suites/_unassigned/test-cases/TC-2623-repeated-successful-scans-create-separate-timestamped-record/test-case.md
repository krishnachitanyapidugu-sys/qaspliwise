---
uuid: 72c14017-dbc4-482a-9b5f-cffd882d3886
id: TC-2623
title: >-
  Repeated successful scans create separate timestamped records per successful
  completion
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

Ensure that two distinct successful check-ins on two distinct valid tokens each create their own persisted record with outlet id and timestamp.

## Preconditions

'- Outlet staff user 'staff_04' is authenticated and assigned to outlet 'OUTLET-400'.
- Two different members or two different valid, unused tokens exist: 'TOKEN-VALID-004A' and 'TOKEN-VALID-004B'.
- Both tokens belong to members eligible at 'OUTLET-400'.

## Steps

1. Submit the verify request for 'TOKEN-VALID-004A' and wait for success.
2. Submit the verify request for 'TOKEN-VALID-004B' and wait for success.
3. Query the persisted check-in records for both successful requests.

## Expected Result

'- Two separate check-in records exist.
- Each record has its own timestamp.
- Each record stores outlet id 'OUTLET-400'.
- The records are not merged into a single entry.
