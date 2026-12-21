---
uuid: 7ca7edb5-ca91-43f2-83d6-da28e05a6e52
id: TC-2539
title: Check for language change on OTP screen
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-04
suite_order: null
tags:
  - Alternate flow
requirements:
  - id: MX-OTP screen
    title: 'Imported Req: MX-OTP screen'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T08:13:04.614Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-21T08:13:07.975Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should be on OTP screen.

## Steps

1.Click on languages dropdown 
2.Select any language

## Expected Result

Selected language should be displeyed.
