---
uuid: f3d63a71-3dee-495f-b150-07bbc01b8501
id: TC-2605
title: Reject a reused code after the outlet staff refreshes the scan page
suite: null
priority: LOW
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

Verify that refreshing the staff interface does not reset one-time-use enforcement for an already consumed token.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-114 exists and is linked to the member's program.
- Member M-215 has token T-REFRESH-REUSE that has already been checked in once.
- The staff scan page can be refreshed without ending the session.
- Audit/log storage is available.

## Steps

1. Refresh the outlet staff scan page.
2. Scan QR code token T-REFRESH-REUSE.
3. Check the response.
4. Verify the rejected attempt is logged.

## Expected Result

'- The scan is rejected after refresh.
- The response message is 'Invalid code'.
- No additional check-in is created.
- The attempt is logged as a rejected reuse.
