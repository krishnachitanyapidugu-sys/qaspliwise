---
uuid: ded73fc2-24e9-47a1-959c-de46d9aee3b3
id: TC-2552
title: >-
  Expired token remains valid until the 60-second refresh boundary, then is
  rejected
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

Confirm the old QR token still works immediately before refresh time and stops working after refresh occurs.

## Preconditions

Active member account exists for user U1. U1 is authenticated and the membership card is open showing QR token Token A. Test harness can validate check-in tokens and can control time precisely.

## Steps

1. Record the currently visible QR token as Token A.
2. At 59 seconds after Token A was first displayed, submit Token A to the check-in validation flow.
3. Advance time to exactly 60 seconds after Token A was first displayed.
4. Confirm the UI now shows a different QR token as Token B.
5. Submit Token A again to the check-in validation flow.
6. Submit Token B to the check-in validation flow.

## Expected Result

Token A is accepted at 59 seconds before refresh. At 60 seconds, the QR code refreshes to Token B. After refresh, Token A is rejected and Token B is accepted.
