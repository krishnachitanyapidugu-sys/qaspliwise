---
uuid: aa704651-a1a1-4dc6-926e-5763e7cd84b7
id: TC-2611
title: >-
  Reject valid member QR when outlet is not part of the member's multi-program
  eligibility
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

Verify that even if a member belongs to multiple programs, scanning at an outlet linked to none of those programs returns the outlet-specific message and persists nothing.

## Preconditions

Authenticated outlet staff user exists for OUTLET_D. OUTLET_D is linked to Program D only. Member M4 exists and belongs to Program A and Program B, but not Program D. A valid, unused, unexpired QR code for M4 exists.

## Steps

1. Authenticate as staff for OUTLET_D.
2. Scan M4's valid QR code.
3. Read the message shown.
4. Check whether any check-in was stored for M4 at OUTLET_D.

## Expected Result

The response is exactly "Not eligible at this outlet". No check-in record is created for M4 at OUTLET_D.
