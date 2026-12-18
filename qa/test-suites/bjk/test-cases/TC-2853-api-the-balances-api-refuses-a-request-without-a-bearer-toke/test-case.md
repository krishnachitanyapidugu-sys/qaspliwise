---
uuid: d76a33c8-a763-491c-9669-3037c0e62248
id: TC-2853
title: 'API: the balances API refuses a request without a Bearer token'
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
script_updated_at: '2026-11-19T10:54:44.086Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

GET /api/groups/:id/balances is the only JSON API. Without an Authorization header it must answer 401 and never return balances.

## Preconditions

The app is running at ${TEST_BASE_URL}. No sign-in is needed: this call sends no credentials on purpose.

## Steps

1. Send GET /api/groups/1/balances to ${TEST_BASE_URL} with no "Authorization" header.
2. Read the response status and the JSON body.
3. Check the body has no "members" field.

## Expected Result

Status 401 with JSON {"error": "A valid Bearer token is required."} and no balances in the body.
