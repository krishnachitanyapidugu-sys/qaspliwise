---
uuid: 11208d2e-e2f0-4688-8f25-e41c1d2665fc
id: TC-2568
title: >-
  Offline Membership Card remains accessible from the home screen entry after
  app relaunch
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

Verify the offline state behavior still applies after closing and reopening the app with an existing cache.

## Preconditions

'- A valid member account exists with an active membership.
- The device has a cached Membership Card from an earlier online session.
- The device is offline.
- The member is authenticated or the app is configured to restore the authenticated session on relaunch.

## Steps

1. Close the app completely.
2. Reopen the app.
3. On the home screen, tap "Membership Card".
4. Observe the card state.

## Expected Result

'- The cached Membership Card is shown after relaunch.
- The card is dimmed and displays an "Offline" label.
- No QR code is shown.
