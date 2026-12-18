---
uuid: 68c62879-38e2-4b4f-b394-d0de4a594940
id: TC-2551
title: QR token auto-refreshes exactly after 60 seconds while card remains open
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Integration
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify the displayed QR code rotates to a new short-lived check-in token after 60 seconds on an open membership card.

## Preconditions

Active member account exists for user U1 with membership card accessible from the home screen. U1 is authenticated on a device with stable network connectivity. The membership card is currently open and a valid QR code is visible. Test harness can read the encoded token from the QR code and can clock-warp or wait precisely.

## Steps

1. Open the Membership Card from the home screen and capture the QR token encoded in the currently displayed QR code as Token A.
2. Keep the membership card screen open without navigating away.
3. Wait exactly 60 seconds from the moment Token A was first displayed.
4. Capture the QR token currently displayed as Token B.
5. Attempt to use Token A in the check-in validation flow used by the partner outlet/staff scanner simulation.
6. Attempt to use Token B in the same validation flow.

## Expected Result

At the 60-second mark, the visible QR code changes to a new code whose encoded token differs from Token A. Token A is rejected as no longer valid. Token B is accepted as the current valid check-in token.
