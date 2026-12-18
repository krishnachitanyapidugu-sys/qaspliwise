---
uuid: af9ba742-3405-4c1a-83b9-04d0ee19dad8
id: TC-2599
title: Reject a reused token after the original check-in was recorded successfully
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

Verify that once a successful check-in exists for a token, any later scan is rejected and logged as invalid.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-108 exists and is linked to the member's program.
- Member M-209 has token T-POST-CHECKIN that already has one successful check-in record.
- The successful check-in record includes a timestamp and outlet id.
- Audit/log storage is available.

## Steps

1. Scan QR code token T-POST-CHECKIN again after the original check-in is present.
2. Observe the response.
3. Inspect the log entry for the failed scan.

## Expected Result

'- The scan is rejected.
- The response shows 'Invalid code'.
- The original successful check-in remains unchanged.
- The second attempt is logged as rejected.
