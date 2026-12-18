---
uuid: 8530f84f-04da-4590-863a-270c80faf590
id: TC-2483
title: >-
  Verify OTP message text content should display as "Your Ikea Family eCard OTp
  is 645678
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: TC-12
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

1. Trigger OTP generation. 
2. Check the message content received.

## Expected Result

OTP message should contain proper text, OTP code, and expiry details.
