---
uuid: f3560ef9-0cf4-4352-bbbe-c716bb0f3d50
id: TC-2861
title: 'API: an unequal split whose shares fall short is refused'
suite: bjk
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags: []
requirements:
  - id: SPLITWISE-EPIC-01-STORY-03
    title: Add an expense and split it
script_status: approved
script_framework: playwright-ts
script_updated_at: '2026-11-19T11:51:40.613Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

For an unequal split the shares must add up to the amount; shares that fall short are reported with the missing amount.

## Preconditions

Signed in through the sign-in form as ${TEST_USERNAME} / ${TEST_PASSWORD}, who is a member of the group ${TEST_GROUP_NAME} with at least one other member.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = ${TEST_PASSWORD}, keeping the session cookie.
2. Send GET / and take the id of the group card named ${TEST_GROUP_NAME} (its link is "/groups/<id>").
3. Send GET /groups/<id>/expenses/new and take the selected "paid_by" value and every "share_<memberId>" field name.
4. Send POST /groups/<id>/expenses with "description" = "Dinner", "amount" = "300.00", "paid_by" = that value, "split" = "UNEQUAL", the first share = "100.00" and every other share = "0".

## Expected Result

Step 4 answers 422 and the page shows "Shares are 200.00 short of 300.00"; no expense is added.
