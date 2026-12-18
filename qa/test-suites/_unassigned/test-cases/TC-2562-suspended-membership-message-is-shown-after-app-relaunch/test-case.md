---
uuid: 97eca200-1d11-4d84-bec0-cb334fa7e643
id: TC-2562
title: Suspended membership message is shown after app relaunch
suite: null
priority: MEDIUM
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Alternate flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Ensure suspension handling is consistent after the app is closed and reopened.

## Preconditions

A member account exists with membership status set to Suspended, the member is authenticated, and the app session persists across a standard app relaunch.

## Steps

Open Membership Card and verify the suspension message.
Close the app fully.
Relaunch the app and navigate to Membership Card from the home screen.

## Expected Result

The Membership Card view still shows the suspended status message and never shows a QR code.
