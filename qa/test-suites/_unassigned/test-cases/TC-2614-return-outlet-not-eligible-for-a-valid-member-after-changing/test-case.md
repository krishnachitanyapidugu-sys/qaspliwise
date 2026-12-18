---
uuid: 9697874a-3324-4fc1-988c-d536fcb972a3
id: TC-2614
title: >-
  Return outlet-not-eligible for a valid member after changing outlet linkage to
  another program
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

Confirm the decision is based on the outlet's current program linkage, not on member validity alone.

## Preconditions

Authenticated outlet staff user exists for OUTLET_G. OUTLET_G is linked to Program G only. Member M7 exists and belongs to Program H only. A valid, unused, unexpired QR code for M7 exists. OUTLET_G has no linkage to Program H.

## Steps

1. Sign in as outlet staff for OUTLET_G.
2. Scan M7's valid QR code.
3. Observe the returned message.
4. Verify no check-in was created in the outlet's records.

## Expected Result

The response is exactly "Not eligible at this outlet". No check-in is recorded for M7 at OUTLET_G.
