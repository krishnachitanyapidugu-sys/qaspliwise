---
uuid: 8bd9990f-6100-4374-a4a3-78a2e5c1a643
id: TC-2455
title: >-
  Verify that for mock cards for service provider OTP is a DDMMYY format date
  format ,ensure today date should be work
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-20
suite_order: null
tags:
  - Validation
requirements:
  - id: MY-OTP screen
    title: 'Imported Req: MY-OTP screen'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:48:07.163Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:48:13.085Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
---
## Description

_Not specified._

## Preconditions

User should have invite URL

## Steps

• Click on invitation URL 
• IKEA OTP screen screen should be displayed.
• Enter todays date in DDMMYY format

## Expected Result

Mock cards for service provider OTP is a DDMMYY format date format
