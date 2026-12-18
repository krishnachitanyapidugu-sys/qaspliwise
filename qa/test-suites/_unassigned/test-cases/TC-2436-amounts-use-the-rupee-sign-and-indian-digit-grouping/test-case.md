---
uuid: 45a955fa-9274-429f-a9ba-28ab7ad4e594
id: TC-2436
title: Amounts use the rupee sign and Indian digit grouping
suite: null
priority: LOW
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Non-functional
requirements:
  - id: SPLITWISE-EPIC-01-STORY-05
    title: Fast and accessible to everyone
---
## Description

Given amounts in Indian rupees, when they are shown, then they use the ₹ sign and Indian digit grouping (₹1,20,000.00).

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. The user's currency is INR and a group ${TEST_GROUP_NAME} has an expense of 120000.00.

## Steps

1. Open the group ${TEST_GROUP_NAME}.
2. Look at the expense amount and the balances.

## Expected Result

Amounts read ₹1,20,000.00 (not ₹120,000.00), with the ₹ sign before the number.
