---
uuid: 286cf821-6c85-4404-aabc-e2f3723b81a3
id: TC-2856
title: 'API: the balances API returns every member''s net amount in INR'
suite: bjk
priority: HIGH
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
script_updated_at: '2026-11-19T10:47:32.538Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

For a group the token's user belongs to, the API returns the group and one entry per member with a net amount.

## Preconditions

Signed in through the sign-in form as ${TEST_USERNAME} / ${TEST_PASSWORD}, who is a member of the group ${TEST_GROUP_NAME}. The API token ${TEST_API_TOKEN} belongs to ${TEST_USERNAME}.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = ${TEST_PASSWORD}, keeping the session cookie.
2. Send GET / and take the id of the group card named ${TEST_GROUP_NAME} (its link is "/groups/<id>").
3. Send GET /api/groups/<id>/balances with header "Authorization: Bearer ${TEST_API_TOKEN}".
4. Read the JSON body.

## Expected Result

Status 200. The body has "group_id" = <id>, "group_name" = ${TEST_GROUP_NAME}, "currency" = "INR", and a "members" list where every entry has "user_id", "name", "email" and a "net" amount with two decimals; ${TEST_USERNAME} is in the list.
