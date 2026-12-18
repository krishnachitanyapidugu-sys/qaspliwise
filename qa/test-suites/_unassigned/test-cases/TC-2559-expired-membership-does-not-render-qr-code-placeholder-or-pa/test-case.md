---
uuid: 13944381-3abd-4e68-b937-0e863fa7e9ef
id: TC-2559
title: Expired membership does not render QR code placeholder or partial code
suite: null
priority: LOW
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Edge / boundary
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Ensure an expired membership does not briefly show a QR code skeleton, broken image, or partial code before the status message appears.

## Preconditions

A member account exists with membership status set to Expired, the member is authenticated, and the Membership Card screen may use a loading state before final rendering.

## Steps

From the home screen, tap Membership Card.
Observe the screen during load and after load completes.

## Expected Result

The final screen shows only the expired status message for the card state and never renders any QR code, QR placeholder, or partial scannable code.
