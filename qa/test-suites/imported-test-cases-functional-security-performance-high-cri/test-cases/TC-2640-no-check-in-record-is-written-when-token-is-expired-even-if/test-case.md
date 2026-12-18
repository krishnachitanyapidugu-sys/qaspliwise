---
uuid: 8e99691b-8825-4136-a925-2846f197e51a
id: TC-2640
title: >-
  No check-in record is written when token is expired even if staff is
  authenticated
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Negative flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify that rejected expired scans do not create a persisted record with timestamp or outlet id.

## Preconditions

'- Outlet staff user 'staff_19' is authenticated and assigned to outlet 'OUTLET-1900'.
- Token 'TOKEN-EXPIRED-019' is older than 2 minutes and therefore invalid.
- No existing check-in record exists for this token.

## Steps

1. Submit the verify request for 'TOKEN-EXPIRED-019' as 'staff_19'.
2. Observe the rejection response.
3. Query the record store for any entry created from that token.

## Expected Result

'- The request is rejected.
- No check-in record is created.
- No timestamp or outlet id is persisted for the expired token.
