---
uuid: c4a136ee-18a5-42e5-8b2a-90b2538c1e0a
id: TC-2481
title: Verify OTP format
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-10
suite_order: null
tags:
  - Validation
requirements:
  - id: MY-OTP screen
    title: 'Imported Req: MY-OTP screen'
  - id: '358'
    title: Imported Test Cases
---
## Description

_Not specified._

## Preconditions

User should be in OTP screen

## Steps

1.Click on Invite link 
2.User should receive OTP as a sms 
3. Check the OTP format (e.g., numeric).

## Expected Result

OTP should be in the correct format (numeric).
