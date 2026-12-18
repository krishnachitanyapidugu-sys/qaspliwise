---
uuid: 3deca157-3020-44eb-8c9d-78241167634e
id: TC-2588
title: Display verification result correctly when eligible offers list is large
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

Check that the app still returns and displays all eligible offers for a member with many offers.

## Preconditions

_None._

## Steps

1. Sign in as outlet staff.
2. Scan a valid member QR code for a member eligible for many offers at the outlet.
3. Review the offers section in the result.

## Expected Result

The app displays 'valid' status, the member first name, and the complete list of eligible offers.
