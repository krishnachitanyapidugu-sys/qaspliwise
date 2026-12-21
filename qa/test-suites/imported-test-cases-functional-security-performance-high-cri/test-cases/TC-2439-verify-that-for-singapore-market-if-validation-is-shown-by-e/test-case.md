---
uuid: d9bd0c1c-d9a4-4b3d-8efb-5ff8b6772de1
id: TC-2439
title: Verify that for singapore market if validation is shown by entering wrong OTP
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc_06
suite_order: null
tags:
  - Validation
requirements:
  - id: Wrong OTP text update
    title: 'Imported Req: Wrong OTP text update'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:47:37.584Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:47:43.864Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
---
## Description

_Not specified._

## Preconditions

user should be in the OTP screen

## Steps

1.Enter wrong OTP

## Expected Result

Validation should be shown and screen should not be redirected
