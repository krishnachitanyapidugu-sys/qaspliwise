---
uuid: ade0fc27-d79f-4ccb-a147-881ef68eb576
id: TC-2480
title: 'Verify OTP length, should have 6 digit'
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-09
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
3. Verify the length of the OTP text.

## Expected Result

OTP should have the 6 digit length (e.g., 4/6 digits).
