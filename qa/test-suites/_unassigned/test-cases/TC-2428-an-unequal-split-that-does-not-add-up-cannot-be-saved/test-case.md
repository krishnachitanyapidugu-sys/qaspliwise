---
uuid: 16d6dd87-dc40-4503-9c24-7cb428a5869d
id: TC-2428
title: An unequal split that does not add up cannot be saved
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Negative flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-03
    title: Add an expense and split it
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-11-03T10:09:54.232Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-03T10:10:07.647Z'
  error: null
---
## Description

Given an unequal split, when the shares do not add up to the amount, then the expense cannot be saved and the difference is shown.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. A group ${TEST_GROUP_NAME} with the user and ${TEST_FRIEND_EMAIL} as members.

## Steps

1. Open the group ${TEST_GROUP_NAME}.
2. Click Add expense.
3. Enter "Hotel" and 1000.00.
4. Choose Split unequally.
5. Give the user 400.00 and ${TEST_FRIEND_EMAIL} 500.00.
6. Click Save.

## Expected Result

The expense is not saved and "Shares are 100.00 short of 1000.00" is shown.
