---
uuid: be71bfc3-436a-49e2-b3fd-37e33cfdf21c
id: TC-2531
title: >-
  Verify , once the user click on 'Add to google wallet' , user should redirect
  to 'Google wallet' screen where he can able to add the cart or open the cart
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-10
suite_order: null
tags:
  - Happy flow
requirements:
  - id: MY-Google Wallet
    title: 'Imported Req: MY-Google Wallet'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T08:11:25.116Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-21T08:11:29.852Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should be On Landing Screen

## Steps

1.Click on the invite link 
2.Enter valid OTP. 
3.Click on 'Submit '. 
4.Click on 'Add to google wallet' button.

## Expected Result

user should redirect to 'Google 
wallet' screen where he can 
able to add the cart or open the cart
