---
uuid: 0d15d52b-f3f2-4b5c-9b18-d1d82821b92e
id: TC-2485
title: Verify invalid OTP entry
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-14
suite_order: null
tags:
  - Negative flow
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
3. Enter an incorrect OTP. 
4. Verify the behavior.

## Expected Result

Application should reject invalid OTP.
