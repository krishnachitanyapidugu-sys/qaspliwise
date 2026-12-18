---
uuid: 7b622041-b601-485e-85cb-6d89c19e6638
id: TC-2431
title: Recording a cash settlement brings both balances to zero
suite: bjk
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-04
    title: See balances and settle up
script_status: approved
script_framework: playwright-python
script_updated_at: '2026-11-04T06:52:45.114Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-04T06:38:26.637Z'
  error: null
---
## Description

Given a member who owes 600.00, when a cash settlement of 600.00 is recorded, then both balances become 0.00.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. In the group ${TEST_GROUP_NAME}, ${TEST_FRIEND_EMAIL} owes the user 600.00.

## Steps

1. Open the group ${TEST_GROUP_NAME}.
2. Click Settle up.
3. Choose ${TEST_FRIEND_EMAIL} paid you, Cash, 600.00.
4. Click Save.
5. Open Balances.

## Expected Result

Both the user and ${TEST_FRIEND_EMAIL} show 0.00 in ${TEST_GROUP_NAME}.
