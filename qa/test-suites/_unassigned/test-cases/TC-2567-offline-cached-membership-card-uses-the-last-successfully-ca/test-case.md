---
uuid: 6420c82d-c1e1-4b05-ba50-746db632068c
id: TC-2567
title: Offline cached Membership Card uses the last successfully cached card version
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

Verify the app shows the most recently cached card state when offline rather than attempting to load newer data.

## Preconditions

'- A valid member account exists with an active membership.
- The member has two prior successful online sessions where the cached card was updated.
- The latest cached card includes the most recent member name formatting and membership number mask.
- The device is offline and the member is signed in.

## Steps

1. Open the app home screen.
2. Tap "Membership Card".
3. Compare the displayed card details with the last successfully cached card from the prior online session.

## Expected Result

'- The app shows the latest cached card data available on the device.
- The screen does not attempt to fetch fresh card data.
- The card is dimmed, labeled "Offline", and contains no QR code.
