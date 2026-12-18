---
uuid: 4a34ef2d-5530-43fd-be7b-bf73d410fd2f
id: TC-2554
title: >-
  Navigating away and reopening the card restarts token validity from the latest
  displayed token
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Integration
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify that after the card is reopened, the QR token shown on re-entry becomes the active token and the previously displayed token remains invalid.

## Preconditions

Active member account exists for user U1. U1 is authenticated. The card view can be opened from home and closed back to home. The test harness can inspect and validate QR tokens.

## Steps

1. Open the membership card and record Token A.
2. Wait 30 seconds and close the card, returning to the home screen.
3. Reopen the membership card and record the newly displayed token as Token B.
4. Wait 60 seconds from the time Token B first appeared.
5. Record the refreshed token as Token C.
6. Validate Token A, Token B, and Token C.

## Expected Result

Token B is the token active when the card is reopened, and Token A is no longer valid once Token B is shown. After 60 seconds, Token C replaces Token B. Token A and Token B are rejected after Token C appears, while Token C is accepted.
