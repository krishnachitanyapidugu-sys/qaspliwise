---
uuid: a2aba2da-7ad6-485c-8eec-a57445c13fbd
id: TC-2569
title: >-
  Offline Membership Card is shown even when the latest online QR had not yet
  expired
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

Verify that being offline suppresses the QR code regardless of the validity window of the last cached QR.

## Preconditions

'- A valid member account exists with an active membership.
- The member opened the Membership Card online less than 60 seconds ago, so the last QR token would still be valid if online.
- The device has the latest cached card and is now offline.
- The member is signed in.

## Steps

1. While the cached QR would still be within its normal validity window, disable network connectivity on the device.
2. From the home screen, tap "Membership Card".
3. Observe the card contents.

## Expected Result

'- The app shows the cached card in a dimmed state with an "Offline" label.
- The QR code is not displayed despite the previous token still being within its lifetime.
- No refresh or retry indicator is shown as part of this offline acceptance behavior.
