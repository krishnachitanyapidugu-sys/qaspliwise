---
uuid: 00d47ba6-d0d7-41a8-8083-fd433c26a640
id: TC-2486
title: Verify OTP retry limit
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-15
suite_order: null
tags:
  - Security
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
3. Enter incorrect OTP multiple times. 
4. Verify lock behavior after max attempts.

## Expected Result

User should be blocked after exceeding retry attempts.
