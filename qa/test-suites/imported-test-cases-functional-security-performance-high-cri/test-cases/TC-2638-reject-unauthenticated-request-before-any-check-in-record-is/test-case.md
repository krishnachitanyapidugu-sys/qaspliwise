---
uuid: 0cbeac23-be14-4b47-9dd1-376896d0fba9
id: TC-2638
title: Reject unauthenticated request before any check-in record is created
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: CRITICAL
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Security
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Confirm the endpoint does not create a timestamped outlet record when no authenticated outlet staff principal is present.

## Preconditions

'- No user is authenticated.
- Token 'TOKEN-VALID-019' exists and would otherwise be valid and eligible for some outlet.
- A clean record store is available to verify no write occurs.

## Steps

1. Send the verify request for 'TOKEN-VALID-019' without an authentication token or session.
2. Observe the response.
3. Query the check-in store for any record created for 'TOKEN-VALID-019'.

## Expected Result

'- The request is rejected as unauthorized.
- No check-in record is created.
- No timestamp or outlet id is persisted for the request.
