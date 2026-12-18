---
uuid: d6efe109-f3fb-4e1a-9c29-f5014edb638e
id: TC-2589
title: Do not expose member details to unauthenticated direct endpoint access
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

Security check that the verify capability does not reveal status, name, or offers if invoked without authentication outside the normal app session.

## Preconditions

'- No authenticated outlet staff session exists.
- A valid member check-in token exists for a member linked to an outlet's program.

## Steps

1. Do not sign in.
2. Attempt to invoke the verify endpoint with a valid member check-in token using a direct API request.
3. Observe the response.

## Expected Result

The request is denied and no member status, first name, or eligible offers are returned.
