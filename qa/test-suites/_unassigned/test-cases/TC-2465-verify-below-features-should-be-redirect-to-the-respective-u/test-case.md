---
uuid: 40de11a7-abc4-488b-aa84-54cc44e9b41e
id: TC-2465
title: >-
  Verify , below features should be redirect to the respective URL link .
  1.memberlogin 2.benefits 3.offers 4.membership T&C.
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-21
suite_order: null
tags:
  - Integration
requirements:
  - id: SG-Google wallet
    title: 'Imported Req: SG-Google wallet'
  - id: '358'
    title: Imported Test Cases
script_status: draft
script_framework: playwright-python
script_updated_at: '2026-12-22T11:14:57.977Z'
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

User should installed google wallet in the device

## Steps

• Click on the invitation link
• enter the otp
• Click on add to home screen
• Install the app
• click on gpay button
• add the card to the wallet

## Expected Result

Below features should be redirect to the MY URL link . 
1.memberlogin 
2.benefits 
3.offers 
4.membership T&C.
