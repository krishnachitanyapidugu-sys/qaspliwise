---
uuid: bb0b29de-2fea-4dbd-8af0-eaddffd41156
id: TC-2516
title: Check the Ikea family card should be in blue colour
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-03
suite_order: null
tags:
  - Happy flow
requirements:
  - id: MX-Apple Wallet
    title: 'Imported Req: MX-Apple Wallet'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T08:10:51.050Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-21T08:10:57.195Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should be On Landing Screen

## Steps

1. Click on 'Add to Apple Wallet' button 
2. Confirm the prompt and Click on Add on Right above of the Screen

## Expected Result

Ikea family card should dispaly 
in blue colour
