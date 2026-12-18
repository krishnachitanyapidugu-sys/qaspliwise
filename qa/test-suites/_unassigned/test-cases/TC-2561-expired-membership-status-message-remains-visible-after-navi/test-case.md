---
uuid: c4696687-b418-4ed0-9b94-6b5ccbbf6497
id: TC-2561
title: >-
  Expired membership status message remains visible after navigating away and
  back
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

Verify the card does not later replace the status message with a QR code during simple navigation back to the same screen.

## Preconditions

A member account exists with membership status set to Expired, the member is authenticated, and the app can navigate between home and Membership Card without logging out.

## Steps

Open Membership Card from the home screen.
Confirm the expired status message is displayed.
Navigate back to the home screen.
Open Membership Card again.

## Expected Result

Each time the card is opened, the expired status message is shown and no QR code appears.
