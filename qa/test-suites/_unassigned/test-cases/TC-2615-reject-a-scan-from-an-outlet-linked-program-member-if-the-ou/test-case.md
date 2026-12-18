---
uuid: 59321200-6b5f-4333-985f-08736878dd79
id: TC-2615
title: >-
  Reject a scan from an outlet-linked program member if the outlet id in the
  request context does not match the outlet staff session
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

Verify outlet eligibility is enforced for the authenticated outlet context and not bypassed by using a valid member token at a different outlet.

## Preconditions

Authenticated outlet staff session exists for OUTLET_H. OUTLET_H is linked to Program H only. Member M8 exists and belongs to Program I only. A valid, unused, unexpired QR code for M8 exists. Another outlet OUTLET_I exists and is linked to Program I only.

## Steps

1. Authenticate as staff for OUTLET_H.
2. Scan M8's QR code while remaining in the OUTLET_H session.
3. Capture the response.
4. Confirm no check-in is recorded at OUTLET_H.

## Expected Result

The response is "Not eligible at this outlet". No check-in record is created for M8 at OUTLET_H.
