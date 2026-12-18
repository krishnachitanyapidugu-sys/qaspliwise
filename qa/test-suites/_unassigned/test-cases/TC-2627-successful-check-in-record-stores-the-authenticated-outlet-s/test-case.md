---
uuid: 25638908-70a5-49a3-9ee1-7ac6cbfd3eaa
id: TC-2627
title: >-
  Successful check-in record stores the authenticated outlet staff's outlet, not
  the member's outlet
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: PRJ_001-EPIC-01-STORY-02
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-02'
  - id: '358'
    title: Imported Test Cases
---
## Description

Ensure the persisted outlet id reflects the outlet where the staff member performed the scan.

## Preconditions

'- Outlet staff user 'staff_08' is authenticated and assigned to outlet 'OUTLET-800'.
- The member's profile may reference a different outlet or home outlet.
- Token 'TOKEN-VALID-008' is valid and unused.

## Steps

1. Submit the verify request for 'TOKEN-VALID-008' as 'staff_08'.
2. Retrieve the created record from the database or API.
3. Compare the stored outlet id with the staff outlet and member outlet fields.

## Expected Result

'- The check-in is recorded successfully.
- The stored outlet id equals 'OUTLET-800'.
- The stored outlet id does not equal any member home outlet value unless it is the actual scanned outlet.
