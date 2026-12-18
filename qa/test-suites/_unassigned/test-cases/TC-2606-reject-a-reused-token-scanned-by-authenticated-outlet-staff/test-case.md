---
uuid: 75e1ce4d-16d0-41ee-bc22-6273ceab216e
id: TC-2606
title: >-
  Reject a reused token scanned by authenticated outlet staff after a temporary
  network retry
suite: null
priority: MEDIUM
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

Verify that a retry of the same token after the first success still returns invalid code and is logged.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-115 exists and is linked to the member's program.
- Member M-216 has token T-RETRY that can be successfully checked in once.
- A transient network retry mechanism is enabled in the client.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-RETRY and allow the first request to complete successfully.
2. Retry the same scan request using the client retry function.
3. Observe the second response.
4. Check the logs for the retried request.

## Expected Result

'- The retry is rejected.
- The second response shows 'Invalid code'.
- Only one successful check-in exists for the token.
- The retried attempt is logged as rejected.
