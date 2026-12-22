---
uuid: 8b7a3fbf-d90e-4aa3-8b33-ff2134843cda
id: TC-2475
title: 'Verify, In the PWA application Google pay should replace with Google wallet'
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-11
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
script_updated_at: '2026-12-22T11:15:27.063Z'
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

User should be in PWA application home screen

## Steps

1.Click on invite link 
2.Enter the OTP 
3.Click on submit 
4.Land onto landing screen 
5.Click on "Add to home screen "

## Expected Result

"Google Pay" should now be displayed as "Google Wallet". 
in the PWA application Screen.
