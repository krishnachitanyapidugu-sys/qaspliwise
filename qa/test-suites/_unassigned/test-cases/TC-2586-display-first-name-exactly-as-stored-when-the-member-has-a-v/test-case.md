---
uuid: 5d893774-4d56-48fa-9047-b1a37a77cf09
id: TC-2586
title: >-
  Display first name exactly as stored when the member has a very short first
  name
suite: null
priority: HIGH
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

Boundary-style positive check for minimal non-empty name data.

## Preconditions

'- Authenticated outlet staff user exists.
- Outlet is linked to the member's program.
- Member exists with a one-character or similarly minimal first name value.
- A valid, unused, current token exists for that member.

## Steps

1. Sign in as outlet staff.
2. Scan a valid QR code for a member whose first name is a single character or very short name.
3. Review the displayed member details.

## Expected Result

The app displays status as 'valid', shows the short first name exactly as stored, and lists eligible offers.
