---
uuid: c1533b39-208f-45ff-aef8-480a0870746d
id: TC-2855
title: 'API: the balances API answers 404 for a group the token''s user is not in'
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
script_updated_at: '2026-11-19T10:47:23.019Z'
last_run:
  status: not_run
  environment: null
  at: null
  error: null
---
## Description

A valid token must only see groups its user belongs to; any other group id is reported as not found.

## Preconditions

Authenticated with the API token ${TEST_API_TOKEN}, which belongs to ${TEST_USERNAME}. Group id 999999 does not exist.

## Steps

1. Send GET /api/groups/999999/balances to ${TEST_BASE_URL} with header "Authorization: Bearer ${TEST_API_TOKEN}".
2. Read the response status and the JSON body.
3. Check the body has no "members" field.

## Expected Result

Status 404 with JSON {"error": "Group not found."}.
