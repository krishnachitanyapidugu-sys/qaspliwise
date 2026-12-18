---
uuid: 45a333f6-2192-4458-9e80-11dc09615295
id: TC-2616
title: Prevent a non-linked outlet from recording check-in through the verify action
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

Ensure the system does not allow an outlet to record a check-in for a member whose program is not linked to that outlet, even if the QR token is otherwise valid.

## Preconditions

Authenticated outlet staff user exists for OUTLET_J. OUTLET_J is linked to Program J only. Member M9 exists and belongs to Program K only. A valid, unused, unexpired QR code for M9 exists. Monitoring of created check-in events is available.

## Steps

1. Sign in as staff for OUTLET_J.
2. Scan M9's QR code.
3. Check the response.
4. Review created check-in events for M9.

## Expected Result

The scan responds with "Not eligible at this outlet". No check-in event is created for M9 at OUTLET_J.
