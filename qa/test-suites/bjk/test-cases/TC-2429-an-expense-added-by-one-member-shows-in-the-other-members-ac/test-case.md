---
uuid: 971b551f-3029-4e42-a82a-8b6fa266b4d2
id: TC-2429
title: An expense added by one member shows in the other member's activity
suite: bjk
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-03
    title: Add an expense and split it
script_status: approved
script_framework: playwright-ts
script_updated_at: '2026-11-19T08:44:55.572Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

Given an expense added by one member, when another member opens their activity, then the expense is listed there.

## Preconditions

Two members of the group ${TEST_GROUP_NAME}: ${TEST_USERNAME} / ${TEST_PASSWORD} and ${TEST_SECOND_USERNAME} / ${TEST_SECOND_PASSWORD}.

## Steps

1. Sign in as ${TEST_USERNAME}.
2. Add an expense "Snacks" of 300.00 to ${TEST_GROUP_NAME}, split equally.
3. Sign out.
4. Sign in as ${TEST_SECOND_USERNAME}.
5. Open Activity.

## Expected Result

Activity lists "Snacks 300.00 added by" the first user, with "you owe 150.00".
