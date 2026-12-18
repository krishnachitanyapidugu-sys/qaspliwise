---
uuid: e1c0b1d6-55e5-49bb-8221-c046bd4550dc
id: TC-2602
title: Reject a token used once and then resubmitted through the verify endpoint
suite: null
priority: HIGH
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

Verify API-level enforcement of one-time use if the same scanned token payload is submitted twice.

## Preconditions

'- An authenticated outlet staff API client exists and is authorized as outlet staff.
- Outlet O-111 exists and is linked to the member's program.
- Member M-212 has token T-API-REUSE that is valid for one scan and has not yet been used.
- The verify endpoint is available.
- Audit/log storage is available.

## Steps

1. Submit token T-API-REUSE to the verify endpoint and confirm the first call succeeds.
2. Submit the exact same token payload to the verify endpoint again.
3. Observe the second response.
4. Inspect logs for the second call.

## Expected Result

'- The second verify call is rejected.
- The response returns 'Invalid code'.
- No second check-in is created.
- The second call is logged as a rejected reuse attempt.
