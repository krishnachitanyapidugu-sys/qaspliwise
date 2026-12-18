---
uuid: 2a9eaceb-bebb-4c7b-b2cd-287bbf7fccd1
id: TC-2521
title: Ensure the PN should be disappear after 6 days in UAT card
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-17
suite_order: null
tags:
  - Integration
requirements:
  - id: MY-Google Wallet
    title: 'Imported Req: MY-Google Wallet'
  - id: '358'
    title: Imported Test Cases
---
## Description

_Not specified._

## Preconditions

User should be in card screen

## Steps

1.Click on the invite link 
2.Enter valid OTP. 
3.Click on "Submit ". 
4.Click on "Add to Gpay" button. 
5.Open wallet 
6.Add to wallet 
7.Trigger PN from backend API.

## Expected Result

PN should be disappear after 6 days in UAT card
