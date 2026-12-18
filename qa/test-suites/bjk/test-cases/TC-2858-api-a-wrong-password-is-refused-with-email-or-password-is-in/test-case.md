---
uuid: 994c62d8-d2e3-4a7a-bca8-ef4803bb0d26
id: TC-2858
title: 'API: a wrong password is refused with "Email or password is incorrect"'
suite: bjk
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags: []
requirements:
  - id: SPLITWISE-EPIC-01-STORY-01
    title: Sign in
script_status: approved
script_framework: playwright-ts
script_updated_at: '2026-11-19T10:54:11.480Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

Posting the sign-in form with a wrong password must not start a session.

## Preconditions

A registered user ${TEST_USERNAME} who is signed out and not locked.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = "wrong-password-1".
2. Read the response status and the page text.
3. Send GET / with any cookie the response set, without following redirects.

## Expected Result

Step 1 answers 401 and the page shows "Email or password is incorrect". Step 3 answers 302 to "/login": no session was started.
