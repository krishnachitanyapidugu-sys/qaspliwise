---
uuid: e0af3290-4d22-44ea-ac28-9e62316d66a8
id: TC-2608
title: >-
  Return outlet-not-eligible message for a valid member from a different program
  outlet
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

Verify that scanning a syntactically valid, unexpired QR code for a member who belongs to a different program than the outlet is rejected with the outlet-specific eligibility message and does not create a check-in.

## Preconditions

Outlet staff user exists and is authenticated for outlet OUTLET_A. Outlet OUTLET_A is linked to Program A only. Member M1 exists, is active, and belongs to Program B only (not linked to OUTLET_A). A valid check-in token/QR code for M1 is available and is less than 2 minutes old and unused.

## Steps

1. As authenticated outlet staff for OUTLET_A, open the verify QR code flow.
2. Scan the valid QR code for member M1.
3. Inspect the response displayed by the app/API.
4. Check the check-in records for M1 at OUTLET_A.

## Expected Result

The response is exactly "Not eligible at this outlet". No check-in record is created for M1 at OUTLET_A, and no timestamp/outlet-id entry exists for this scan.
