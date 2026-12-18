---
uuid: e90b504e-22fe-4243-b7c1-8342bf7a6aa9
id: TC-2564
title: >-
  Suspended membership opened from home screen does not allow QR scan
  interaction
suite: null
priority: CRITICAL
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

Confirm the status message is non-scannable and no QR interaction is available on a suspended account.

## Preconditions

A member account exists with membership status set to Suspended, the member is authenticated on the home screen, and the device supports tapping any QR area if present.

## Steps

Open Membership Card from the home screen.
Attempt to tap or long-press the area where a QR code would normally appear.

## Expected Result

Only the suspension message is visible; there is no QR code to scan, no QR-specific action menu appears, and no membership token is exposed.
