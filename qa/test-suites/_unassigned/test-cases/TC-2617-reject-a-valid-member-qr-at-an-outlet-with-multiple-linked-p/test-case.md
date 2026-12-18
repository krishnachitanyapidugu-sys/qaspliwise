---
uuid: 8879ee4c-7c42-4e9e-a9d9-a24cec05b273
id: TC-2617
title: >-
  Reject a valid member QR at an outlet with multiple linked programs when the
  member is in none of them
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Security
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify outlet eligibility across outlets linked to more than one program when the member is not eligible for any linked program.

## Preconditions

Authenticated outlet staff user exists for OUTLET_K. OUTLET_K is linked to Program K and Program L. Member M10 exists and belongs only to Program M. A valid, unused, unexpired QR code for M10 exists.

## Steps

1. Log in as outlet staff for OUTLET_K.
2. Scan M10's QR code.
3. Observe the response message.
4. Check the check-in store for any record of M10 at OUTLET_K.

## Expected Result

The response is exactly "Not eligible at this outlet". No check-in record is stored for M10 at OUTLET_K.
