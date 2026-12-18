---
uuid: 21274c07-9afa-42cd-8cea-3aa8b0a91de9
id: TC-2526
title: 'Verify,PN should be present in the card when the user trigger the PN'
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-16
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

PN should be present in the card when the user trigger the PN
