---
uuid: dc86ae9a-6c9c-4ebd-9d5c-b927e3873144
id: TC-2860
title: >-
  API: an expense without a description is refused with "Description is
  required"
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
script_updated_at: '2026-11-19T10:53:47.237Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

POST /groups/:id/expenses validates the description first.

## Preconditions

Signed in through the sign-in form as ${TEST_USERNAME} / ${TEST_PASSWORD}, who is a member of the group ${TEST_GROUP_NAME}.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = ${TEST_PASSWORD}, keeping the session cookie.
2. Send GET / and take the id of the group card named ${TEST_GROUP_NAME} (its link is "/groups/<id>").
3. Send GET /groups/<id>/expenses/new and take the selected "paid_by" option value.
4. Send POST /groups/<id>/expenses with form fields "description" = "", "amount" = "100.00", "paid_by" = that value and "split" = "EQUAL".

## Expected Result

Step 4 answers 422 and the page shows "Description is required"; no expense is added.
