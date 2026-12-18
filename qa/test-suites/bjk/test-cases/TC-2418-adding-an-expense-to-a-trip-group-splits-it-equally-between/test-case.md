---
uuid: e374c9c3-b048-4481-aebd-428654356a43
id: TC-2418
title: Adding an expense to a trip group splits it equally between members
suite: bjk
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-03
    title: Add an expense and split it
script_status: approved
script_framework: playwright-python
script_updated_at: '2026-11-03T08:17:54.742Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

_Not specified._

## Preconditions

Signed in as ${TEST_USERNAME}. The trip group ${TEST_GROUP_NAME} exists with Bob as a member.

## Steps

1. Open the group ${TEST_GROUP_NAME}.
2. Open the expense ${TEST_EXPENSE_DESCRIPTION}.
3. Check the split.

## Expected Result

The expense of 1200.00 is split 600.00 / 600.00 between Alice and Bob.
