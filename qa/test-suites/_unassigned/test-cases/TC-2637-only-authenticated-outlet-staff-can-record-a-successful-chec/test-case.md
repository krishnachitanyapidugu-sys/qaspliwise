---
uuid: 82093379-22f5-49d4-894a-4f944074cf55
id: TC-2637
title: Only authenticated outlet staff can record a successful check-in
suite: null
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

Verify an authenticated outlet staff user can complete the scan and create the persisted record.

## Preconditions

'- User 'staff_18' is authenticated with outlet staff privileges.
- 'staff_18' is assigned to outlet 'OUTLET-1800'.
- Token 'TOKEN-VALID-018' is valid, unused, and eligible.

## Steps

1. Authenticate as 'staff_18'.
2. Submit the verify request for 'TOKEN-VALID-018'.
3. Read the resulting persisted check-in record.

## Expected Result

'- The check-in request succeeds.
- A check-in record is written.
- The record contains a timestamp.
- The record contains outlet id 'OUTLET-1800'.
