---
uuid: 481f85c8-2fdf-4c4d-b9c3-0439d8d37434
id: TC-2441
title: >-
  Verify google wallet push notiifcation should not tirgger when the user is add
  and removed the card, even though push notification is not triggered in the
  Postman
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Googlewallet_PN-17
suite_order: null
tags:
  - Negative flow
requirements:
  - id: PH-Google Wallet-PN
    title: 'Imported Req: PH-Google Wallet-PN'
  - id: '358'
    title: Imported Test Cases
---
## Description

_Not specified._

## Preconditions

User should have installed the card and reinstall

## Steps

1.Click on invite 
2.Enter OTP 
3.Click on Add to home screen 
4.Install the app 
5.Open the app 
6.Click on 'Add to Google wallet' 
7.Installed Google wallet 
8.Reinstalled the card or pwa app

## Expected Result

Google wallet push notiifcation should not tirgger when the user is add and removed the card
