---
uuid: a64bcf04-f82b-402c-9384-977543ed73fc
id: TC-2560
title: >-
  Suspended membership message is shown for a member with masked membership data
  on the card view
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Confirm the status message replaces the QR code even when the account has valid member details available for display.

## Preconditions

A member account exists with membership status set to Suspended, valid member name and membership number exist in the profile, and the member is authenticated on the home screen.

## Steps

Tap Membership Card from the home screen.
Inspect the card content after it opens.

## Expected Result

A suspension status message is shown and the QR code area remains empty; the presence of valid member details does not cause a QR code to appear.
