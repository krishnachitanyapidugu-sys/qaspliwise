---
uuid: 7e6d76c7-e06b-4eef-b518-7eab88231e6b
id: TC-2423
title: A wrong password shows an error and stays on the sign-in page
suite: bjk
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags:
  - Negative flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-01
    title: Sign in to Splitwise
script_status: approved
script_framework: playwright-python
script_updated_at: '2026-11-04T06:55:44.825Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-04T06:40:09.534Z'
  error: null
---
## Description

Given a registered user, when they sign in with a wrong password, then "Email or password is incorrect" is shown and they stay on the sign-in page.

## Preconditions

A registered user ${TEST_USERNAME}. The user is signed out.

## Steps

1. Open the sign-in page.
2. Enter ${TEST_USERNAME} in Email.
3. Enter a wrong password.
4. Click Sign in.

## Expected Result

"Email or password is incorrect" is shown and the sign-in page stays open.
