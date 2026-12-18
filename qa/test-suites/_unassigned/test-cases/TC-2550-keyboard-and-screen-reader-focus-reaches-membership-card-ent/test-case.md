---
uuid: 50e03d1e-eef1-40a0-9557-e5fa9f01263b
id: TC-2550
title: Keyboard and screen-reader focus reaches Membership Card entry on home screen
suite: null
priority: MEDIUM
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Non-functional
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify the home screen entry is reachable for assistive interaction before opening the card.

## Preconditions

User is authenticated as a member with an active membership. A keyboard or screen reader is enabled on the device.

## Steps

Navigate the home screen using keyboard focus or screen reader gestures.
Move focus to the 'Membership Card' entry.
Activate the entry.

## Expected Result

The 'Membership Card' entry is focusable and can be activated, and the Membership Card view opens.
