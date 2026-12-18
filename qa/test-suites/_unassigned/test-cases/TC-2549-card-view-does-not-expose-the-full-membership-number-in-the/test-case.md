---
uuid: 0fbcf166-2658-4b6b-bdb7-9949c32baba7
id: TC-2549
title: Card view does not expose the full membership number in the QR visible payload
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

Verify the visible QR-related data does not reveal the full membership number in the rendered card UI.

## Preconditions

User is authenticated as a member with an active membership and a known membership number of 4444333322221111. Network connectivity is available.

## Steps

Open the home screen.
Tap 'Membership Card'.
Inspect the text and any visible debug-free UI data on the card.

## Expected Result

Only the masked membership number is visible in the UI, and the full membership number is not shown on-screen alongside the QR code.
