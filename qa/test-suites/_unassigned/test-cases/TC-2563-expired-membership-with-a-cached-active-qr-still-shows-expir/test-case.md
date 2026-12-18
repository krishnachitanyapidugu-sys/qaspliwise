---
uuid: 0102f2fd-fd05-4342-8216-715c7c12c16b
id: TC-2563
title: >-
  Expired membership with a cached active QR still shows expired status instead
  of cached QR
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Negative flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify stale cached QR content is not shown for an expired membership when the card opens.

## Preconditions

A member account exists whose membership is currently Expired, the device has previously cached a QR-capable membership card for the same account, and the member is authenticated.

## Steps

From the home screen, open Membership Card.
Observe the rendered card content.

## Expected Result

The screen shows the expired membership status message and does not display the previously cached QR code.
