---
uuid: 371c5d4c-4826-42ab-9e0f-c1b7d71b64eb
id: TC-2435
title: Adding an expense works with a screen reader
suite: null
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Non-functional
requirements:
  - id: SPLITWISE-EPIC-01-STORY-05
    title: Fast and accessible to everyone
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:45:16.552Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:45:28.881Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
---
## Description

Given a screen reader user, when they add an expense, then every field and button is announced with its label.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. A screen reader (NVDA or VoiceOver) is on.

## Steps

1. Open a group with the keyboard only.
2. Open Add expense.
3. Move through every field and button with Tab.
4. Listen to what is announced.

## Expected Result

Every field and button is announced with a clear label, and the expense can be saved without a mouse.
