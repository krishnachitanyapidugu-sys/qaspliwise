---
uuid: 29cb381c-c097-4b36-960a-7a7c6d6f38b3
id: TC-2524
title: 'Verify , Card should be readable'
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-14
suite_order: null
tags:
  - Non-functional
requirements:
  - id: MY-Google Wallet
    title: 'Imported Req: MY-Google Wallet'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:48:15.538Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-21T07:48:18.292Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should be in card screen

## Steps

1.Click on the invite link 
2.Enter valid OTP. 
3.Click on "Submit ". 
4.Click on "Add to Gpay" button. 
5.Open wallet 
6.Add to wallet

## Expected Result

Card should be readable
