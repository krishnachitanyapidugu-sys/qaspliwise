---
uuid: 04735405-86c9-4c89-b413-d1e1c88de69e
id: TC-2609
title: Reject a member from an unlinked program when scanned at a second outlet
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

Confirm the outlet eligibility rule is enforced per outlet by scanning a valid member QR at an outlet outside the member's program network.

## Preconditions

Authenticated outlet staff user exists for OUTLET_B. OUTLET_B is linked to Program B only. Member M2 exists and belongs only to Program A. A valid, unused, unexpired QR code for M2 exists.

## Steps

1. Log in as outlet staff for OUTLET_B.
2. Scan M2's valid QR code at OUTLET_B.
3. Observe the returned message.
4. Query the check-in audit/log or check-in table for any record created for M2 at OUTLET_B.

## Expected Result

The response is exactly "Not eligible at this outlet". No check-in is recorded for M2 at OUTLET_B.
