---
uuid: d944b791-7dd4-4fd3-99a4-7fee8ea87930
id: TC-2473
title: >-
  Verify , slogan changes should get reflected in 'Google wallet ' as per the
  client request
suite: null
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-17
suite_order: null
tags:
  - Happy flow
requirements:
  - id: MX-Ecard Landing Screen
    title: 'Imported Req: MX-Ecard Landing Screen'
  - id: '358'
    title: Imported Test Cases
script_status: draft
script_framework: playwright-python
script_updated_at: '2026-12-22T11:15:26.179Z'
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

User should have installed google wallet

## Steps

• Click on invite
• Enter Otp 
• Click on add to home screen 
• Open app
• CLick on add to google wallet
• Open wallet

## Expected Result

slogan changes should get reflected in 'Google wallet ' as per the client request
