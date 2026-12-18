---
uuid: 80ae600c-f33b-459f-859f-7ac084db437a
id: TC-2484
title: Verify OTP delivery time
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-13
suite_order: null
tags:
  - Non-functional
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
3. Check the time taken for delivery.

## Expected Result

OTP should be delivered within a few seconds.
