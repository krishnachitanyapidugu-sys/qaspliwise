---
uuid: 7d9e1566-3314-471b-b980-ff1f6a76e2b2
id: TC-2482
title: Verify OTP expiry time
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-11
suite_order: null
tags:
  - Edge / boundary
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
3. Wait for the OTP to expire. 
4. Attempt to use the OTP.

## Expected Result

OTP should get Expired after 4 minutes
