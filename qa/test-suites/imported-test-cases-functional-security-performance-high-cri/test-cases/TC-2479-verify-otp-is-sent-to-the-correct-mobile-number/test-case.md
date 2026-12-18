---
uuid: 8b5b7feb-7410-4bcc-9420-6b8bcb957aa5
id: TC-2479
title: Verify OTP is sent to the correct mobile number
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-08
suite_order: null
tags:
  - Happy flow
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
3. Verify OTP is sent to the registered mobile number.

## Expected Result

OTP should be delivered to the correct number.
