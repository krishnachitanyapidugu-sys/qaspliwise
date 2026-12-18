---
uuid: 2f8c8996-68b3-4402-a6ed-919a8f3f5c79
id: TC-2546
title: QR code is rendered as a scannable code on the Membership Card
suite: null
priority: LOW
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

Verify a visible QR code is present when an active member opens the card.

## Preconditions

User is authenticated as a member with an active membership. Network connectivity is available.

## Steps

Open the app home screen.
Tap 'Membership Card'.
Observe the card's code area.

## Expected Result

A QR code is displayed in the card view and is visually distinguishable as a QR code element.
