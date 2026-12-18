---
uuid: bda00aad-2645-46ed-8acb-e03e39a83819
id: TC-2862
title: 'API: a settlement where someone pays themselves is refused'
suite: bjk
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags: []
requirements:
  - id: SPLITWISE-EPIC-01-STORY-04
    title: See balances and settle up
script_status: approved
script_framework: playwright-ts
script_updated_at: '2026-11-19T10:53:12.476Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

POST /groups/:id/settle rejects a payer and payee who are the same person.

## Preconditions

Signed in through the sign-in form as ${TEST_USERNAME} / ${TEST_PASSWORD}, who is a member of the group ${TEST_GROUP_NAME}.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = ${TEST_PASSWORD}, keeping the session cookie.
2. Send GET / and take the id of the group card named ${TEST_GROUP_NAME} (its link is "/groups/<id>").
3. Send GET /groups/<id>/expenses/new and take the selected "paid_by" option value (the signed-in user's id).
4. Send POST /groups/<id>/settle with form fields "payer_id" and "payee_id" both = that id, "amount" = "50.00" and "method" = "Cash".

## Expected Result

Step 4 answers 422 and the page shows "Someone cannot pay themselves"; no settlement is recorded.
