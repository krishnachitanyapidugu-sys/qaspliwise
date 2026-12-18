---
uuid: 5d279866-5a1a-428d-9f50-11ca6d22bc52
id: TC-2543
title: >-
  Active member can open Membership Card from home screen and see masked number
  plus QR code
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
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

Verify the happy path for an active member opening the Membership Card from the home screen.

## Preconditions

User is authenticated as a member with an active membership. The member profile has a display name and a membership number ending in 1234. Network connectivity is available.

## Steps

Open the app home screen.
Tap the 'Membership Card' entry.

## Expected Result

The Membership Card view opens and displays the member's name, the membership number masked except for the last 4 digits, and a visible QR code.
