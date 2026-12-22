---
uuid: acbfa29e-336b-4562-8423-c8d9f9f8060b
id: TC-2474
title: >-
  Verify the label change on UI should "Google Pay" should now be displayed as
  "Google Wallet".
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-09
suite_order: null
tags:
  - Happy flow
requirements:
  - id: SG-Ecard Landing Screen
    title: 'Imported Req: SG-Ecard Landing Screen'
  - id: '358'
    title: Imported Test Cases
script_status: draft
script_framework: playwright-python
script_updated_at: '2026-12-22T11:15:42.718Z'
last_run:
  status: failed
  environment: development
  at: null
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should be in Ecard landing screen

## Steps

1.Click on invite link 
2.Enter the OTP 
3.Click on submit 
4.Land onto landing screen

## Expected Result

"Google Pay" should now be displayed as "Google Wallet".
