---
uuid: b5f70bc9-b60f-4f2d-b614-22708d83f6fd
id: TC-2458
title: 'Verify , that user will be again with the OTP flow'
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: PWA_02
suite_order: null
tags:
  - Alternate flow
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
script_updated_at: '2026-12-22T12:22:54.318Z'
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

1.Click on invite 2.Enter a membership and password 3.Add a card 4.Enter OTP 
5.Land onto landing home screen'

## Expected Result

user will be again with the OTP flow after clearing the cache
