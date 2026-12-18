---
uuid: 9545e877-9f38-4024-a9e5-d55b1f0335e2
id: TC-2859
title: 'API: creating a group without a name is refused with "Name is required"'
suite: bjk
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags: []
requirements:
  - id: SPLITWISE-EPIC-01-STORY-02
    title: Create a group and add friends
script_status: approved
script_framework: playwright-ts
script_updated_at: '2026-11-19T10:53:59.679Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

POST /groups validates the name before anything is saved.

## Preconditions

Signed in through the sign-in form as ${TEST_USERNAME} / ${TEST_PASSWORD}.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = ${TEST_PASSWORD}, keeping the session cookie.
2. Send POST /groups with form fields "name" = "" and "group_type" = "TRIP", without following redirects.
3. Read the response status and the page text.

## Expected Result

Step 2 answers 422 (not a 302 to a new group) and the page shows "Name is required".
