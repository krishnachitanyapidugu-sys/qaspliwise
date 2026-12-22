---
uuid: 97c011d8-5e68-48df-9b69-87cd1339c8eb
id: TC-2467
title: >-
  Verify , after adding the card to the wallet ensure that slogan which is
  requested by client should be get display "El programa de lealtad para tu
  hogar"
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: MX_Slogan-02
suite_order: null
tags:
  - Happy flow
requirements:
  - id: 'Imported Req: IKMX eCard new slogan changes; MX-Slogan changes'
    title: >-
      Imported Req: Imported Req: IKMX eCard new slogan changes; MX-Slogan
      changes
  - id: '358'
    title: Imported Test Cases
script_status: draft
script_framework: playwright-python
script_updated_at: '2026-12-22T11:13:50.662Z'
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

User should have installed app

## Steps

1.Click on invitation 
2.Enter an otp 
3.Click on "Add to home screen" 
4.Open app 
5.Click on "Add to wallet ".

## Expected Result

New slogan which is requested by client 
should be get display 
"El programa de lealtad para tu hogar"
