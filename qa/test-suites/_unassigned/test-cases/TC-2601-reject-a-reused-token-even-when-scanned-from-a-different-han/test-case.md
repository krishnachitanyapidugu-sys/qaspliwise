---
uuid: 2f0f6779-d092-44d4-b6ac-770ad31ca8f7
id: TC-2601
title: Reject a reused token even when scanned from a different handheld scanner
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

Verify that one-time-use enforcement is independent of the scanning device and that the attempt is logged.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-110 exists and is linked to the member's program.
- Member M-211 has token T-DIFF-DEVICE that was already used successfully earlier.
- A second handheld scanner/device is available and connected to the same staff account.
- Audit/log storage is available.

## Steps

1. Using the second handheld scanner, scan QR code token T-DIFF-DEVICE.
2. Capture the response.
3. Verify the log entry for the scan attempt.

## Expected Result

'- The token is rejected.
- The response message is 'Invalid code'.
- No additional check-in is created.
- The rejected attempt is logged regardless of the scanner device used.
