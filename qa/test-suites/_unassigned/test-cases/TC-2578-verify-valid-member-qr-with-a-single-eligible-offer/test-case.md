---
uuid: 4e0f79eb-1feb-4817-b473-52b0e7f728bd
id: TC-2578
title: Verify valid member QR with a single eligible offer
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

Confirm the app still presents offer data correctly when only one offer is available.

## Preconditions

'- Authenticated outlet staff user exists.
- Outlet is linked to the member's program.
- Member exists with a first name and valid membership status.
- A valid, unused, current token exists for that member.
- Only one offer is configured as eligible for this member at this outlet.

## Steps

1. Sign in as outlet staff.
2. Open the verify/check-in screen.
3. Scan a valid QR code for a member who is eligible for exactly one offer at this outlet.
4. Observe the verification result.

## Expected Result

The app displays 'valid' status, the member first name, and exactly one eligible offer.
