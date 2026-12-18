---
uuid: 72e35501-a383-423d-8b93-f8c61badd0fb
id: TC-2581
title: Reject scan from a user who is signed in but not outlet staff
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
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

Ensure only authenticated outlet staff can perform verification, not other authenticated roles.

## Preconditions

'- An authenticated user exists with a role other than outlet staff.
- A valid member QR code/token exists for a member linked to the outlet's program.

## Steps

1. Sign in with an authenticated account that is not an outlet staff account.
2. Open the verify/check-in screen or call the verify flow.
3. Scan a valid member QR code.
4. Observe the result.

## Expected Result

The app denies verification and does not show member status, first name, or offers.
