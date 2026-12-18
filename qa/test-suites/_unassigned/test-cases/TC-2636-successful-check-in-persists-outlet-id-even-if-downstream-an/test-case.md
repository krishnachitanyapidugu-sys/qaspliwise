---
uuid: 1a53c187-e14c-42c3-94c7-fd15fd10b843
id: TC-2636
title: >-
  Successful check-in persists outlet id even if downstream analytics is
  unavailable
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Integration
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Ensure the core record is still written with timestamp and outlet id when a non-critical downstream consumer is down.

## Preconditions

'- Outlet staff user 'staff_17' is authenticated and assigned to outlet 'OUTLET-1700'.
- Token 'TOKEN-VALID-017' is valid, unused, and eligible.
- Any downstream analytics or reporting integration is temporarily unavailable, but the primary database is operational.

## Steps

1. Bring the non-critical analytics/reporting consumer offline.
2. Submit the verify request for 'TOKEN-VALID-017'.
3. Inspect the primary check-in store.

## Expected Result

'- The check-in still completes successfully.
- The record is created in the primary store.
- The record contains a timestamp.
- The record contains outlet id 'OUTLET-1700'.
