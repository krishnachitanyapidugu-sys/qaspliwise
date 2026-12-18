---
uuid: 70c443d4-1c03-486c-8ee0-887d4d76b549
id: TC-2571
title: Offline Membership Card does not trigger a network request when opened
suite: null
priority: HIGH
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

Verify opening the Membership Card offline uses local cache only and does not attempt online retrieval.

## Preconditions

'- A valid member account exists with an active membership.
- A cached Membership Card exists on the device.
- Network connectivity is disabled.
- The device or test harness can observe outgoing network requests.

## Steps

1. Start network request monitoring.
2. Open the app home screen.
3. Tap "Membership Card".
4. Review captured network traffic during screen load.

## Expected Result

'- No network request is sent when the Membership Card screen opens offline.
- The cached card is shown dimmed with an "Offline" label and no QR code.
