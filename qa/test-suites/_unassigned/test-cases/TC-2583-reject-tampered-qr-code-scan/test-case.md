---
uuid: 725c7022-85e6-4b6d-a227-87507e8e7a60
id: TC-2583
title: Reject tampered QR code scan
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

Confirm that a modified token is not treated as valid and no member details are shown.

## Preconditions

'- Authenticated outlet staff user exists.
- A valid member token exists.
- A tampered version of that token/QR code is available for scanning.

## Steps

1. Sign in as outlet staff.
2. Open the verify/check-in screen.
3. Scan a QR code whose token has been altered from the original valid value.
4. Observe the response.

## Expected Result

The app rejects the scan and does not show member status, first name, or eligible offers.
