---
uuid: 0c50eb96-c117-4156-84ae-9bbc0d6e8947
id: TC-2610
title: >-
  Do not create a check-in when the scanned member belongs to no program linked
  to the outlet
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

Ensure a member who is valid in the system but not enrolled in any program connected to the outlet receives the outlet eligibility rejection and is not checked in.

## Preconditions

Authenticated outlet staff user exists for OUTLET_C. OUTLET_C is linked to Program C. Member M3 exists, is active, and is not enrolled in Program C or any other program linked to OUTLET_C. A valid, unexpired, unused QR code for M3 exists.

## Steps

1. Sign in as outlet staff for OUTLET_C.
2. Scan M3's QR code.
3. Capture the response.
4. Verify the outlet's check-in records for M3.

## Expected Result

The scan returns "Not eligible at this outlet". No check-in is recorded for M3 at OUTLET_C.
