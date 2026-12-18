---
uuid: 0cff232b-e69b-4bca-9f9c-34dc445a9bc7
id: TC-2573
title: >-
  Offline Membership Card keeps masked membership number visible while omitting
  QR code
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

Verify that the offline presentation still shows the cached card content such as the masked membership number, while hiding the QR code.

## Preconditions

'- A valid member account exists with an active membership.
- The device has a cached Membership Card.
- The device is offline.
- The member is signed in.

## Steps

1. Open the home screen.
2. Tap "Membership Card".
3. Inspect the membership number and QR region on the card.

## Expected Result

'- The card shows the cached membership details including the masked membership number.
- The card is dimmed and has an "Offline" label.
- The QR code is not present.
