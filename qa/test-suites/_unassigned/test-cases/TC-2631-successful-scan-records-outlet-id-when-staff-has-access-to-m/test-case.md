---
uuid: 50996ed4-bd52-4563-a7db-86655127855e
id: TC-2631
title: Successful scan records outlet id when staff has access to multiple outlets
suite: null
priority: HIGH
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

Ensure the record captures the specific outlet used for the scan when the same staff principal can operate at multiple outlets.

## Preconditions

'- User 'staff_12' is authenticated and authorized for outlets 'OUTLET-1200A' and 'OUTLET-1200B'.
- Token 'TOKEN-VALID-012' is eligible at 'OUTLET-1200B' and unused.
- The current active outlet context is 'OUTLET-1200B'.

## Steps

1. Set the active outlet context to 'OUTLET-1200B'.
2. Submit the verify request for 'TOKEN-VALID-012'.
3. Inspect the stored check-in record.

## Expected Result

'- The check-in completes successfully.
- The record timestamp is populated.
- The recorded outlet id is 'OUTLET-1200B'.
