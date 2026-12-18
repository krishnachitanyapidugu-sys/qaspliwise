---
uuid: 108b6022-f8a4-4903-b35e-6d9f159b6493
id: TC-2618
title: >-
  Reject outlet-ineligible member without exposing member status or offers in
  the response
suite: null
priority: CRITICAL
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

Ensure the outlet-eligibility rejection does not leak membership details that are only intended for successful scans.

## Preconditions

Authenticated outlet staff user exists for OUTLET_L. OUTLET_L is linked to Program L only. Member M11 exists, is active, and belongs to Program N only. A valid, unused, unexpired QR code for M11 exists.

## Steps

1. Sign in as outlet staff for OUTLET_L.
2. Scan M11's QR code.
3. Capture the full response payload or message.
4. Verify that no check-in is recorded.

## Expected Result

The response contains only the outlet-eligibility rejection message "Not eligible at this outlet" and does not include member first name, member status, or offers. No check-in is recorded.
