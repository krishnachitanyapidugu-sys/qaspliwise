---
uuid: bd8f64cd-7b88-4684-b774-ca2a29d057f5
id: TC-2635
title: Successful scan persists record under normal load
suite: null
priority: MEDIUM
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Non-functional
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Confirm the timestamp and outlet id are still recorded when the verify endpoint is exercised at modest concurrent load.

## Preconditions

'- Outlet staff user 'staff_16' is authenticated and assigned to outlet 'OUTLET-1600'.
- Token 'TOKEN-VALID-016' is valid, unused, and eligible.
- The system has a few concurrent verify requests in progress from other valid tokens.

## Steps

1. Generate a small number of concurrent successful verify requests against the endpoint.
2. Include 'TOKEN-VALID-016' as one of the valid requests.
3. After the request completes, inspect the created record.

## Expected Result

'- The request completes successfully.
- The check-in record for 'TOKEN-VALID-016' is created.
- The record contains a timestamp.
- The record contains outlet id 'OUTLET-1600'.
