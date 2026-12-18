---
uuid: d9563f99-c657-44a6-89a1-99af34d706f7
id: TC-2422
title: Sign in with the right email and password opens the dashboard
suite: bjk
priority: CRITICAL
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-01
    title: Sign in to Splitwise
script_status: approved
script_framework: playwright-python
script_updated_at: '2026-11-04T06:53:48.610Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-04T06:30:23.493Z'
  error: null
---
## Description

Given a registered user, when they sign in with the right email and password, then the dashboard opens and shows their name.

## Preconditions

A registered user ${TEST_USERNAME} with password ${TEST_PASSWORD}. The user is signed out.

## Steps

1. Open the sign-in page.
2. Enter ${TEST_USERNAME} in Email.
3. Enter ${TEST_PASSWORD} in Password.
4. Click Sign in.

## Expected Result

The dashboard opens and the header shows the user's name.
