---
uuid: 6beb0d4f-dfe7-417d-8e77-2c00b915ef5a
id: TC-2620
title: Successful check-in persists timestamp and outlet id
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

Verify that a valid member check-in is recorded with both a timestamp and the outlet id when the scan completes successfully.

## Preconditions

'- Outlet staff user 'staff_01' is authenticated and assigned to outlet 'OUTLET-100'.
- A member exists in the outlet's program with a valid, unexpired, unused QR check-in token 'TOKEN-VALID-001'.
- The verify endpoint is available and configured to persist check-in records.

## Steps

1. Send the verify request for token 'TOKEN-VALID-001' as authenticated user 'staff_01'.
2. Wait for the request to complete successfully.
3. Query the check-in record store for the newest record created for the member/token.

## Expected Result

'- The check-in completes successfully.
- A new check-in record exists for the token/member.
- The record contains a non-null timestamp value.
- The record contains outlet id 'OUTLET-100'.
