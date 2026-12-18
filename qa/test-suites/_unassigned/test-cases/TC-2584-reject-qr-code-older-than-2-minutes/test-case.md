---
uuid: 1619d0f5-0789-4fb0-bcae-5cffc7b9b944
id: TC-2584
title: Reject QR code older than 2 minutes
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

Validate the token age limit when scanning a valid-looking but expired token.

## Preconditions

'- Authenticated outlet staff user exists.
- Member exists with a valid first name.
- A QR code token for that member exists and is older than 2 minutes.

## Steps

1. Sign in as outlet staff.
2. Wait until a test token is more than 2 minutes old, or prepare a token timestamped older than 2 minutes.
3. Scan the QR code.
4. Review the app response.

## Expected Result

The app rejects the scan and does not display valid status, first name, or offers.
