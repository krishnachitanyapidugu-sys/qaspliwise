---
uuid: 65484b70-a042-4a9a-bc8f-3f720e37592e
id: TC-2566
title: Offline card screen does not expose a stale QR code placeholder
suite: null
priority: LOW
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

Verify that the offline Membership Card view suppresses any QR rendering rather than showing a broken or stale QR image.

## Preconditions

'- A valid member account exists with an active membership.
- The device has a cached Membership Card from a prior online session.
- The device is currently offline.
- The member is authenticated on the device.

## Steps

1. Open the app home screen.
2. Tap "Membership Card".
3. Inspect the area where the QR code normally appears in online mode.

## Expected Result

'- The Membership Card screen opens using the cached card.
- The QR area is empty and does not contain a QR image, broken image icon, or placeholder code.
- The card remains dimmed and marked "Offline".
