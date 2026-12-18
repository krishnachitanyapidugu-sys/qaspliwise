---
uuid: ac0ff713-91c0-4b8f-80a6-44001600e17a
id: TC-2577
title: Verify valid member QR with a member first name containing special characters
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

Ensure the first name is displayed correctly when it includes characters commonly found in real names.

## Preconditions

'- Authenticated outlet staff user exists.
- Outlet is linked to the member's program.
- Member exists with a first name containing a special character, such as O'Connor or Zoë.
- A valid, unused, current token exists for that member.

## Steps

1. Sign in as outlet staff.
2. Open the verify/check-in screen.
3. Scan a valid QR code for a member whose first name includes a special character or apostrophe.
4. Check the verification details shown in the app.

## Expected Result

The app displays the status as 'valid', shows the member first name exactly as stored, and shows the eligible offers.
