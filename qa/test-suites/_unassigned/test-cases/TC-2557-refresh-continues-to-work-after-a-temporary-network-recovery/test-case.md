---
uuid: c7da264e-81b3-48aa-8a57-a9c73a35129c
id: TC-2557
title: >-
  Refresh continues to work after a temporary network recovery while card stays
  open
suite: null
priority: MEDIUM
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

Confirm that once connectivity returns, the next 60-second refresh produces a valid new token and invalidates the previous one.

## Preconditions

Active member account U1 exists. U1 is authenticated. The membership card can be opened while online, then the device network can be temporarily disabled and re-enabled. The current QR token can be recorded and validated later.

## Steps

1. Open the membership card and record Token A.
2. Disable network connectivity for 30 seconds while leaving the card open.
3. Re-enable network connectivity before the 60-second mark.
4. Wait until 60 seconds from Token A first display.
5. Record Token B shown after refresh.
6. Validate Token A and Token B using the check-in validation flow.

## Expected Result

After connectivity is restored, the card refreshes at the 60-second mark. Token B is displayed as the new QR token, Token A is rejected, and Token B is accepted.
