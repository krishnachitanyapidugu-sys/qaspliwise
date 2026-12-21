---
uuid: bf8be680-6f18-49ef-a170-1d4612fdcc76
id: TC-2438
title: >-
  Verify if CardNumber related validations are ignored while uploading campaign
  data
suite: null
priority: MEDIUM
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc_009
suite_order: null
tags:
  - Alternate flow
requirements:
  - id: MY-Offer Message & Push Notification
    title: 'Imported Req: MY-Offer Message & Push Notification'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:47:59.286Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:48:07.669Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
---
## Description

_Not specified._

## Preconditions

user should have data to upload

## Steps

1.login into cmt 
2.click on upload campaign 
3.upload file with data 
4.click on submit

## Expected Result

CardNumber validation should be ignored
