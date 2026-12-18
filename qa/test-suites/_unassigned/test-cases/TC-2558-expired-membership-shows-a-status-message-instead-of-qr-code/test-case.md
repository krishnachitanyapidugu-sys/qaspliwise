---
uuid: d28fa574-450f-4426-bb2a-40bee039604f
id: TC-2558
title: >-
  Expired membership shows a status message instead of QR code when opening
  Membership Card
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

Verify that an expired member cannot see a QR code in the Membership Card view and instead sees a clear expiration status message.

## Preconditions

A member account exists with membership status set to Expired, the member is authenticated on the home screen, and the account has a valid membership profile with a member name and membership number on record.

## Steps

From the home screen, tap the Membership Card entry.
Wait for the Membership Card view to load.

## Expected Result

The Membership Card view displays a clear message indicating the membership is expired, and no QR code is rendered anywhere in the card area.
