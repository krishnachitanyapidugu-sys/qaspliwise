---
uuid: 08f123d3-ab33-4951-b0b6-a1cfa31660ee
id: TC-2430
title: Balances show who owes whom in a group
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
  - id: SPLITWISE-EPIC-01-STORY-04
    title: See balances and settle up
---
## Description

Given expenses in a group, when the member opens Balances, then each person shows how much they owe or are owed.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. A group ${TEST_GROUP_NAME} where the user paid an expense of 1200.00 split equally with ${TEST_FRIEND_EMAIL}.

## Steps

1. Open the group ${TEST_GROUP_NAME}.
2. Open Balances.

## Expected Result

The user is owed 600.00 and ${TEST_FRIEND_EMAIL} owes 600.00.
