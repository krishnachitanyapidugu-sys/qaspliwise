---
uuid: 782c178b-546b-403c-a9ed-a865a9fd3e84
id: TC-2576
title: Verify valid member QR when the member has multiple eligible offers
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

Confirm the app returns all eligible offers, not just the first one, for a valid scan.

## Preconditions

'- Authenticated outlet staff user exists.
- Outlet is linked to the member's program.
- Member has a first name and valid membership status.
- A valid, unused token exists for the member and is within the 2-minute limit.
- The member is eligible for more than one offer at this outlet.

## Steps

1. Sign in as outlet staff.
2. Open the verify/check-in screen.
3. Scan a valid, unused, current member QR code for a member eligible for multiple offers at this outlet.
4. Review the result screen.

## Expected Result

The app displays 'valid' status, the member first name, and all offers the member is eligible for at that outlet.
