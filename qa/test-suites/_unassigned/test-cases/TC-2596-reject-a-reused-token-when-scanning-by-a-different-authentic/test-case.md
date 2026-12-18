---
uuid: 87256f5c-0ab3-41ec-96e3-2149e5cef1ac
id: TC-2596
title: Reject a reused token when scanning by a different authenticated staff member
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

Verify that reuse rejection applies regardless of which outlet staff member performs the scan and that the failed attempt is logged.

## Preconditions

'- Two authenticated outlet staff users exist: Staff A and Staff B.
- Outlet O-105 exists and is linked to the member's program.
- Member M-206 has token T-STAFF-REUSE that was already checked in successfully by Staff A.
- Audit/log storage is available and records actor identity.

## Steps

1. Sign in as Staff B.
2. Scan QR code token T-STAFF-REUSE.
3. Observe the response.
4. Inspect the log entry for the attempt.

## Expected Result

'- The scan is rejected for Staff B as well.
- The response message is 'Invalid code'.
- No additional check-in is created.
- The log records Staff B as the actor and notes the attempt was rejected.
