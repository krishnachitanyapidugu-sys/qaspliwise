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
script_updated_at: '2026-12-21T07:47:58.566Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:48:05.333Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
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
