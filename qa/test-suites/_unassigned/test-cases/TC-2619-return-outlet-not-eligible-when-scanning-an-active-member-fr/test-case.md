---
uuid: ccbd135f-d08b-48f4-9288-9008f0b28748
id: TC-2619
title: >-
  Return outlet-not-eligible when scanning an active member from an excluded
  program during peak outlet hours
suite: null
priority: MEDIUM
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

Confirm the eligibility decision is unaffected by time-of-day operational conditions and still blocks the check-in.

## Preconditions

Authenticated outlet staff user exists for OUTLET_M. OUTLET_M is linked to Program M only. Member M12 exists, is active, and belongs to Program N only. A valid, unused, unexpired QR code for M12 exists. System time is set to a normal business-hour timestamp.

## Steps

1. Log in as outlet staff for OUTLET_M.
2. Scan M12's QR code.
3. Read the response.
4. Verify no check-in entry exists.

## Expected Result

The response is "Not eligible at this outlet". No check-in is recorded for M12 at OUTLET_M.
