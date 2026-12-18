---
uuid: 79b5d03a-60ac-4ab3-a401-0fb35c261126
id: TC-2547
title: >-
  Opening Membership Card from home screen preserves active authentication
  context
suite: null
priority: HIGH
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

Verify the card opens without requiring re-authentication for an already authenticated active member.

## Preconditions

User is authenticated as a member with an active membership and is already on the home screen. No session timeout is in progress.

## Steps

Tap 'Membership Card' on the home screen.

## Expected Result

The card opens directly without prompting the user to sign in again, and the member's details are displayed.
