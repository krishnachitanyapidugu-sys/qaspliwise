---
uuid: f2301151-ff41-4cfc-8c3f-31c351e50904
id: TC-2545
title: Membership Card shows the member's name from the active profile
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

Verify the displayed name on the card matches the authenticated member profile.

## Preconditions

User is authenticated as a member with an active membership. The profile name stored for the account is 'Jordan Lee'. Network connectivity is available.

## Steps

Open the app home screen.
Tap 'Membership Card'.
Read the name shown on the card.

## Expected Result

The card displays 'Jordan Lee' as the member name.
