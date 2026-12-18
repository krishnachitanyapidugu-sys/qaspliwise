---
uuid: 3eb443b4-c6e0-45da-93e6-4ebefd743dcf
id: TC-2580
title: Reject scan attempt when outlet staff are not signed in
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

Verify that the verify flow cannot be used without an authenticated outlet staff session.

## Preconditions

'- No authenticated outlet staff session exists.
- A valid member QR code/token exists, but the actor attempting verification is not signed in.

## Steps

1. Ensure no staff user is signed in.
2. Open the verify/check-in screen or attempt to scan a member QR code.
3. Submit the scanned token to the verify endpoint through the app flow.

## Expected Result

The app does not display member validity, first name, or offers; the user is prompted to authenticate or is denied access to verification.
