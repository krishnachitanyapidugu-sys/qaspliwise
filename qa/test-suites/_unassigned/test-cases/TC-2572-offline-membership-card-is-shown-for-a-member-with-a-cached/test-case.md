---
uuid: 9f325237-c53a-4f04-a0b8-218eab9123ac
id: TC-2572
title: >-
  Offline Membership Card is shown for a member with a cached card after
  connectivity loss on the home screen
suite: null
priority: MEDIUM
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

Verify the user can navigate from home to Membership Card after losing connectivity without an app restart.

## Preconditions

'- A valid member account exists with an active membership.
- The member is logged in and a cached Membership Card is available.
- The app is open on the home screen while online.
- Network connectivity is then disabled without restarting the app.

## Steps

1. With the app already open on the home screen, disable network connectivity.
2. Tap "Membership Card".
3. Observe the card presentation.

## Expected Result

'- The card opens successfully using cached data.
- The card is dimmed and labeled "Offline".
- No QR code is displayed.
