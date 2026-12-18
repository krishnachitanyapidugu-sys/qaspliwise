---
uuid: 4b9cc178-76d9-4b4b-9a80-2a069b87e4dc
id: TC-2491
title: >-
  Verify , by running the Bulk API script in the DB and recheck for push
  notification
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: API-04
suite_order: null
tags:
  - Integration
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
7.Run the script 
8.Trigger the push notification

## Expected Result

Pushnotiifcation and campaigns should receive as a popup 
after re running the bulk api
