---
uuid: 42921999-9e3a-4fcd-b087-02bc5a112327
id: TC-2544
title: Membership number is displayed with all but last four digits masked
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

Verify the card does not expose the full membership number in the visible text.

## Preconditions

User is authenticated as a member with an active membership. The membership number is 9876543210. Network connectivity is available.

## Steps

Open the app home screen.
Tap 'Membership Card'.
Inspect the membership number shown on the card.

## Expected Result

The membership number is shown only as masked text with the last 4 digits visible, for example '******3210', and the full membership number is not displayed anywhere in the card text.
