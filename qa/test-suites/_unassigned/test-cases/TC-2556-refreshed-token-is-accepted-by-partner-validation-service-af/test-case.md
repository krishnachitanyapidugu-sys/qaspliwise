---
uuid: fb01e9fb-8cf1-4c1f-82e3-5b464f580995
id: TC-2556
title: Refreshed token is accepted by partner validation service after 60 seconds
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Integration
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Validate that the new QR token produced after refresh is recognized by the downstream check-in verifier.

## Preconditions

Active member account U1 exists. The app is connected to the same backend environment used by the partner outlet validation service. U1 is authenticated and the card is open. The validation service can be invoked with the scanned token value.

## Steps

1. Open the membership card and record the QR token as Token A.
2. Wait 60 seconds until the app displays a new QR token Token B.
3. Submit Token B to the partner validation service.
4. Submit Token A to the partner validation service.

## Expected Result

The validation service accepts Token B as a current check-in token and rejects Token A as expired or invalid.
