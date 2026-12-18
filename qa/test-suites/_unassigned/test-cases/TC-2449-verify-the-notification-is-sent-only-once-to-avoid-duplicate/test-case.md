---
uuid: 367329c6-7a88-47d2-b92c-b1be9a41a081
id: TC-2449
title: >-
  Verify the notification is sent only once to avoid duplicate notifications for
  the same event.
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Googlewallet_PN-15
suite_order: null
tags:
  - Non-functional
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

8.Open postman 

9.Trigger the push notification

## Expected Result

Only one notification is received for a single event.
