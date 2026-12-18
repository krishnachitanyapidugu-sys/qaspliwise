---
uuid: a378b3b7-5cfa-400f-b668-49c33fd18331
id: TC-2575
title: 'Verify valid member QR shows status, first name, and eligible offers'
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Happy path for a signed-in outlet staff member scanning a current, valid member QR code at an outlet linked to the member's program.

## Preconditions

'- Outlet staff user exists and is authenticated in the app.
- Outlet exists and is linked to the member's program.
- Member exists with a first name and active membership status.
- A valid check-in token/QR code exists for that member, is less than 2 minutes old, has not been used, and is not tampered.
- The member has at least one eligible offer at this outlet.

## Steps

1. Sign in to the outlet staff account.
2. Open the verify/check-in screen in the app.
3. Scan a QR code generated for a member whose token is current, unused, and linked to the outlet's program.
4. Observe the verification result returned to the app.

## Expected Result

The app displays member status as 'valid', shows the member's first name, and lists the offers the member is eligible for.
