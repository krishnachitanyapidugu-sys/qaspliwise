---
uuid: 5938cf44-dacc-4a04-8373-15bc97c5c732
id: TC-2643
title: Reject reused token without creating a second record
suite: >-
  Imported Test Cases · Functional + Security + Performance · HIGH + CRITICAL +
  MEDIUM + LOW priority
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

Ensure a token that was already successfully used does not generate another check-in timestamp or outlet record.

## Preconditions

'- Outlet staff user 'staff_22' is authenticated and assigned to outlet 'OUTLET-2200'.
- Token 'TOKEN-REUSED-022' has already been successfully checked in once.
- The first successful check-in already created a persisted record.

## Steps

1. Submit the verify request again for 'TOKEN-REUSED-022'.
2. Observe the rejection response.
3. Confirm the data store still contains only the original record.

## Expected Result

'- The reused token is rejected.
- No second check-in record is created.
- The original record remains unchanged with its original timestamp and outlet id.
