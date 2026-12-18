---
uuid: 135a4e84-e3ad-4a51-b9c2-eedb662a2558
id: TC-2587
title: Display valid status and offers when the member has a long first name
suite: null
priority: LOW
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Edge / boundary
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Confirm the result layout still renders the required fields for a long but valid first name.

## Preconditions

'- Authenticated outlet staff user exists.
- Outlet is linked to the member's program.
- Member exists with a long first name.
- A valid, unused, current token exists for that member.

## Steps

1. Sign in as outlet staff.
2. Scan a valid QR code for a member with a long first name.
3. Review the verification result display.

## Expected Result

The app displays 'valid' status, shows the full first name, and lists eligible offers without truncating the required information.
