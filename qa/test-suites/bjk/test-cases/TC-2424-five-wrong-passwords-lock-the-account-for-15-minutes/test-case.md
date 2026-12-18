---
uuid: 25520984-9188-4582-a6b5-0ef382010071
id: TC-2424
title: Five wrong passwords lock the account for 15 minutes
suite: bjk
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags:
  - Security
requirements:
  - id: SPLITWISE-EPIC-01-STORY-01
    title: Sign in to Splitwise
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-11-04T07:10:06.567Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-04T07:10:09.596Z'
  error: null
---
## Description

Given five wrong passwords in a row, when the user tries again, then the account is locked for 15 minutes and a message says so.

## Preconditions

A registered user ${TEST_LOCKOUT_USERNAME} that may be locked. The user is signed out.

## Steps

1. Open the sign-in page.
2. Sign in as ${TEST_LOCKOUT_USERNAME} with a wrong password five times.
3. Sign in a sixth time with the right password ${TEST_LOCKOUT_PASSWORD}.

## Expected Result

The sixth attempt is refused with "Your account is locked for 15 minutes".
