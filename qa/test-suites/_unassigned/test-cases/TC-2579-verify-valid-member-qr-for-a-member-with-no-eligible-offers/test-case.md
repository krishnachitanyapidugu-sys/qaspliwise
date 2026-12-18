---
uuid: ac30a008-a69b-45b8-985f-3269978d15db
id: TC-2579
title: Verify valid member QR for a member with no eligible offers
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

Check how the app behaves when the membership is valid but there are no offers eligible at the outlet.

## Preconditions

'- Authenticated outlet staff user exists.
- Outlet is linked to the member's program.
- Member exists with a first name and valid membership status.
- A valid, unused, current token exists for that member.
- No offers are eligible for that member at this outlet.

## Steps

1. Sign in as outlet staff.
2. Open the verify/check-in screen.
3. Scan a valid QR code for a member whose membership is valid but who has no eligible offers at this outlet.
4. Review the response shown in the app.

## Expected Result

The app displays 'valid' status and the member first name, and shows that there are no eligible offers to display.
