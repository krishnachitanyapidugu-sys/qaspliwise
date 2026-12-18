---
uuid: fc8f9ee9-6539-4077-879f-9778e9d0fadf
id: TC-2447
title: >-
  Verify the push notification handles scenarios where the user's device is
  offline when the notification is sent.
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Googlewallet_PN-13
suite_order: null
tags:
  - Alternate flow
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

6.Click on "Add to Google wallet" 

7.Installed Google wallet 

8.Disconnect the internet in the device 

9.Open postman 

10.Trigger the push notification 

11.Click on Tap to view pass

## Expected Result

Notification is received when the device goes back online.
