---
uuid: f14b8223-4059-4d76-8ad3-0803b1b4bd56
id: TC-2434
title: The dashboard opens within 2 seconds for a user with five groups
suite: null
priority: MEDIUM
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

Given a signed-in user with five groups, when the dashboard opens, then it is fully shown within 2 seconds.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. The user belongs to five groups with expenses.

## Steps

1. Open the dashboard.
2. Measure the time until every group card is shown.

## Expected Result

Every group card is shown within 2 seconds.
