---
uuid: 98f944ff-dbd4-45bf-8267-33da5d35042e
id: TC-2613
title: Do not persist outlet check-in data when eligibility fails for a valid QR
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

Ensure that a valid QR scan for an outlet-ineligible member does not create partial persistence such as outlet id, timestamp, or member status rows.

## Preconditions

Authenticated outlet staff user exists for OUTLET_F. OUTLET_F is linked to Program F only. Member M6 exists, is active, and belongs to Program G only. A valid, unused, unexpired QR code for M6 exists. Access to the check-in datastore or audit trail is available for verification.

## Steps

1. Log in as outlet staff for OUTLET_F.
2. Scan M6's QR code.
3. Inspect the response.
4. Inspect the check-in datastore/audit trail for any row or event related to M6 and OUTLET_F.

## Expected Result

The response is "Not eligible at this outlet". No check-in row, timestamp, outlet id, or partial check-in event is persisted for M6 at OUTLET_F.
