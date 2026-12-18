---
uuid: 6ab3985c-e0b1-41e1-bdfb-702b656013e6
id: TC-2490
title: >-
  Delete the generated fcm token in the db and trigger the push notification and
  campagins ensure that user should not receive any push notification.
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: API-03
suite_order: null
tags:
  - Security
requirements:
  - id: TH-BULK-API
    title: 'Imported Req: TH-BULK-API'
  - id: '358'
    title: Imported Test Cases
---
## Description

_Not specified._

## Preconditions

User should add 
card to the wallet

## Steps

1.Click on the invitation link 
2.enter the otp 
3.Click on add to home screen 
4.nstall the app 
5.click on add to google wallet button 
6.add the card to the wallet 
7.Trigger the push notification 
8.Delete fcm token in DB 
9 ,Again trigger the Push notiifcation

## Expected Result

After deleteing fcm token , user should not
