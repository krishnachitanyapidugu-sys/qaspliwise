---
uuid: 832da9af-5bd0-4a12-b16d-0c77f117ceaf
id: TC-2541
title: >-
  Ensure that the membership card number is masked correctly (e.g., showing only
  the last 4 digits, like **** **** **** 1234).
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-01
suite_order: null
tags:
  - Happy flow
requirements:
  - id: Masking Memebership
    title: 'Imported Req: Masking Memebership'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T08:17:05.301Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-21T08:17:10.457Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should have installed google 
wallet card

## Steps

1.Click on the invite link 
2.Enter valid OTP. 
3.Click on "Submit ". 
4.Click on "Add to Gpay" button. 
5.Open wallet 
6.Add to wallet

## Expected Result

Membership number should be masked in the details page.
