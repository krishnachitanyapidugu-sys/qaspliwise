---
uuid: e9bbcb18-2277-4a4c-8208-8d4fdbeae184
id: TC-2512
title: Check for user can stop campaigns
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-15
suite_order: null
tags:
  - Happy flow
requirements:
  - id: MX-CMT
    title: 'Imported Req: MX-CMT'
  - id: '358'
    title: Imported Test Cases
---
## Description

_Not specified._

## Preconditions

campaign should be upload

## Steps

1. click on Stop icon corresponding to campaign 
2. enter comments and Click on Confirm

## Expected Result

1. Confirm alert should popup 
2. Campaign should be stopped and Stopped status should update in Stop column
