---
uuid: 362a5a33-de49-4d82-8968-ff779b5f7238
id: TC-2459
title: 'Verify , User will be able to enter the OTP'
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: PWA_03
suite_order: null
tags:
  - Negative flow
requirements:
  - id: >-
      Imported Req: PWA application goes blank , when the user clear the cache
      in any of the web browsers; PWA-Home screen
    title: >-
      Imported Req: Imported Req: PWA application goes blank , when the user
      clear the cache in any of the web browsers; PWA-Home screen
  - id: '358'
    title: Imported Test Cases
script_status: draft
script_framework: playwright-python
script_updated_at: '2026-12-22T12:23:13.275Z'
last_run:
  status: failed
  environment: development
  at: null
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should have 
install application

## Steps

1.Click on invite 
2.Enter OTP 
3.Land onto landing home screen

## Expected Result

Relogin page 
should be get load
