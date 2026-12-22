---
uuid: c633026a-ec98-4f06-b70c-3a9258cd581c
id: TC-2454
title: >-
  Verify that OTP text changes should be changes based on the apha numeric
  ddmmyy format replace with 0 with o, 1 with i and 5 with s
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-21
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
script_updated_at: '2026-12-22T11:13:49.772Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-22T11:14:04.116Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should be in OTP screen

## Steps

• Click on inviation link 
• Enter OTP
• In the format of alpha numeric

## Expected Result

OTP text changes should be changes based on the apha numeric 
ddmmyy format replace with 
0 with o, 
1 with i and 5 with s
