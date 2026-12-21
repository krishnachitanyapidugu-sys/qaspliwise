---
uuid: bb72793e-59db-4f02-bdf4-fcfd22ace45c
id: TC-2504
title: Check for the Ui of Home screen
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: Tc-05
suite_order: null
tags:
  - Happy flow
requirements:
  - id: MX-CMT
    title: 'Imported Req: MX-CMT'
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-21T07:43:11.603Z'
last_run:
  status: blocked
  environment: development
  at: '2026-12-21T07:43:22.427Z'
  error: >-
    Splitwise Dev's site could not be reached — check its address, and that it
    is up.
---
## Description

_Not specified._

## Preconditions

User should login through valid microsoft account

## Steps

Ensure that Home screen has following fields: 
1. Home,Upload Campaign,Edit Campaign,Pure Notifications menu in Header 
2.Logout icon on right top side 
3.Campaigns table

## Expected Result

Home screen should have following fields: 
1. Home,Upload Campaign,Edit Campaign,Pure Notifications menu in Header 
2.Logout icon on right top side 
3.Campaigns table
