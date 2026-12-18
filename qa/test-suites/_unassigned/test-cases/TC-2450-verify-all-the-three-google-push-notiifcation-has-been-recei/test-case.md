---
uuid: c037ea3a-e69a-46bc-9639-19c36daed1d2
id: TC-2450
title: >-
  Verify , All the three google push notiifcation has been received when the
  user trigger the notification from the postman
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Googlewallet_PN-16
suite_order: null
tags:
  - Happy flow
requirements:
  - id: PH-Google Wallet-PN
    title: 'Imported Req: PH-Google Wallet-PN'
  - id: '358'
    title: Imported Test Cases
---
## Description

_Not specified._

## Preconditions

User should have installed the card

## Steps

1.Click on invite 
2.Enter OTP 
3.Click on Add to home screen 
4.Install the app 
5.Open the app 
6.Click on 'Add to Google wallet' 
7.Installed Google wallet 
8.Open postman 
9.Trigger the push notification

## Expected Result

All the three push notification should be get triggered to the devices
