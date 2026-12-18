---
uuid: 6ba3180d-2601-4363-840d-61c6588a268c
id: TC-2570
title: Offline Membership Card view does not allow initiating a QR scan interaction
suite: null
priority: LOW
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Security
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify the displayed offline card is informational only and does not present an actionable QR code.

## Preconditions

'- A valid member account exists with an active membership.
- A cached Membership Card exists on the device.
- The device is offline.
- The member is authenticated.

## Steps

1. Open the app home screen.
2. Tap "Membership Card".
3. Attempt to interact with the area where the QR code normally appears.

## Expected Result

'- The card is displayed dimmed with an "Offline" label.
- There is no QR code element to tap, focus, long-press, or otherwise interact with.
