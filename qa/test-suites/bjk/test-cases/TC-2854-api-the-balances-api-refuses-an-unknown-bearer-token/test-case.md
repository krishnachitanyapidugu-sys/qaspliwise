---
uuid: 15fe575c-c9f8-4840-98ca-9a718b13910c
id: TC-2854
title: 'API: the balances API refuses an unknown Bearer token'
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
script_updated_at: '2026-11-19T10:47:08.725Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

A token that is not in api_tokens must be treated like no token at all.

## Preconditions

The app is running at ${TEST_BASE_URL}. No sign-in is needed: the call uses a made-up token.

## Steps

1. Send GET /api/groups/1/balances to ${TEST_BASE_URL} with header "Authorization: Bearer not-a-real-token".
2. Read the response status and the JSON body.
3. Check the body has no "members" field.

## Expected Result

Status 401 with JSON {"error": "A valid Bearer token is required."}.
