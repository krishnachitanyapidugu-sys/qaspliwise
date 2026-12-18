---
uuid: 68301fc5-afcd-42d3-8004-eccef1860249
id: TC-2565
title: >-
  Offline membership card shows cached data dimmed with Offline label and no QR
  code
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
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify the acceptance criteria behavior when the device is offline and the member opens Membership Card from the home screen.

## Preconditions

'- A valid member account exists with an active membership.
- The member has previously opened the Membership Card while online so a cached card exists on the device.
- The cached card contains the member name and masked membership number.
- The device is signed in as this member.
- Network connectivity is disabled on the device before the test begins.

## Steps

1. Launch the app on the device.
2. From the home screen, tap "Membership Card".
3. Observe the Membership Card screen.

## Expected Result

'- The previously cached card is displayed.
- The card is visually dimmed/disabled compared with the normal online card state.
- An "Offline" label is visible on the card.
- No QR code is displayed anywhere on the card screen.
