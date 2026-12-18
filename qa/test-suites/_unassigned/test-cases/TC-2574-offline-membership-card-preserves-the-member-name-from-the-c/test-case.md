---
uuid: 0da2387e-1fd7-4908-89b3-b9552941d134
id: TC-2574
title: Offline Membership Card preserves the member name from the cached card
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

Verify that offline mode shows the last cached identity information rather than a blank or partial card.

## Preconditions

'- A valid member account exists with an active membership.
- A card cache exists on the device containing the member name.
- The device is offline.
- The member is authenticated.

## Steps

1. Open the app home screen.
2. Tap "Membership Card".
3. Read the member name displayed on the card.

## Expected Result

'- The cached member name is displayed on the Membership Card screen.
- The card is dimmed and shows an "Offline" label.
- No QR code is shown.
