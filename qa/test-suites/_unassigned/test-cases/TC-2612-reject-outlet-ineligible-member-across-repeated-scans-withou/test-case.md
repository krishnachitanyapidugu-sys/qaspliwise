---
uuid: ecbfa19c-d52d-42ba-affd-760512c3a2cb
id: TC-2612
title: >-
  Reject outlet-ineligible member across repeated scans without ever recording a
  check-in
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

Verify the outlet eligibility response is consistent if the same valid member QR is scanned multiple times at an outlet not linked to their program, and that no check-in is recorded on either attempt.

## Preconditions

Authenticated outlet staff user exists for OUTLET_E. OUTLET_E is linked to Program E only. Member M5 exists and belongs to Program F only. A valid, unused, unexpired QR code for M5 exists.

## Steps

1. Sign in as outlet staff for OUTLET_E.
2. Scan M5's valid QR code.
3. Note the response.
4. Scan the same QR code again immediately.
5. Check check-in records for M5 at OUTLET_E after both scans.

## Expected Result

Both scans return "Not eligible at this outlet". No check-in record exists for either attempt at OUTLET_E.
