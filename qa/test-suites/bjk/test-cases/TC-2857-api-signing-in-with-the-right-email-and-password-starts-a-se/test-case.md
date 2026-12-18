---
uuid: f073addf-17e0-40fb-8be0-2fefe947ce4f
id: TC-2857
title: 'API: signing in with the right email and password starts a session'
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
script_updated_at: '2026-11-19T10:54:22.129Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

The sign-in form posts to /login; on success the app redirects to the dashboard and sets a session cookie that opens it.

## Preconditions

A registered user ${TEST_USERNAME} with password ${TEST_PASSWORD} who is signed out and not locked.

## Steps

1. Send POST /login to ${TEST_BASE_URL} with form fields "email" = ${TEST_USERNAME} and "password" = ${TEST_PASSWORD}, without following redirects.
2. Check the response status and its "Location" header.
3. Send GET / with the session cookie from step 1.

## Expected Result

Step 1 answers 302 with "Location: /" and sets a session cookie. Step 3 answers 200 with the dashboard (not a redirect to "/login").
