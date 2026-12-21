---
uuid: 5a469957-92e9-4a9a-949a-dd0d98bfb835
id: TC-2505
title: Check for the Campaign table
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-06
suite_order: null
tags:
  - Happy flow
requirements:
  - id: MX-CMT
    title: 'Imported Req: MX-CMT'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:42:27.084Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:42:30.431Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
---
## Description

_Not specified._

## Preconditions

User should be on Home screen

## Steps

Ensure that Campaign table has following columns: 
Campaign Name,Start Date,End Date,Active,Market,Type

## Expected Result

Campaign table should have following columns: 
Campaign Name,Start Date,End Date,Active,Market,Type
