---
uuid: 700e2b7f-f416-41fb-a022-4e9d88179bf9
id: TC-2585
title: Reject valid member QR scanned from a different outlet context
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

Confirm a scan does not show membership details when the outlet context is not the same as the configured outlet for the test member's program linkage.

## Preconditions

'- Authenticated outlet staff user exists at Outlet A.
- Outlet A is not linked to the member's program.
- A valid member token exists for a member linked only to Outlet B.

## Steps

1. Sign in as outlet staff at Outlet A.
2. Open the verify/check-in screen for Outlet A.
3. Scan a valid member QR code that belongs to a member whose program linkage is configured for Outlet B only.
4. Observe the result shown by the app.

## Expected Result

The app does not display valid status, first name, or offers for this scan.
