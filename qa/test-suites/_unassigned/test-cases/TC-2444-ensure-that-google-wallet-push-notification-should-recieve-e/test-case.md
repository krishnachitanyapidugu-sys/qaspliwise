---
uuid: ca48e1b3-2121-4eb3-9fe5-4b16ff1787b8
id: TC-2444
title: >-
  Ensure that google wallet push notification should recieve even though user
  has not installed the google wallet in the device
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Googlewallet_PN-08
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

User should have installed the app

## Steps

1.Click on invite 

2.Enter OTP 

3.Click on Add to home screen 

4.Install the app 

5.Open the app 

6.Open postman 

7.Trigger the push notification

## Expected Result

Google wallet push notification should recieve 

as a pop up
