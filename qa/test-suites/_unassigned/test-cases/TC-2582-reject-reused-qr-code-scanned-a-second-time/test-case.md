---
uuid: ce573717-e5a6-462e-8ab2-3b2cd539c7c6
id: TC-2582
title: Reject reused QR code scanned a second time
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

Validate that a token already used for a successful check-in cannot be used again and does not return membership details.

## Preconditions

'- Authenticated outlet staff user exists.
- Member exists with a valid first name and eligible offer(s).
- A valid token exists and has already been used once successfully.

## Steps

1. Sign in as outlet staff.
2. Scan a valid member QR code and complete one successful verification.
3. Scan the same QR code again.
4. Observe the second response.

## Expected Result

The second scan is rejected and the app does not display valid status, first name, or offers.
