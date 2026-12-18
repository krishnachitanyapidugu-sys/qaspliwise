---
uuid: 599a1364-ec90-4018-82c0-1e2c5e4d1df7
id: TC-2425
title: Create a trip group with a name
suite: bjk
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: AUTOMATED
automation_id: null
suite_order: null
tags:
  - Happy flow
requirements:
  - id: SPLITWISE-EPIC-01-STORY-02
    title: Create a group and add members
script_status: approved
script_framework: playwright-python
script_updated_at: '2026-11-04T06:53:27.131Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-04T06:44:53.415Z'
  error: null
---
## Description

Given a signed-in user, when they create a group with a name and a type, then the group opens with them as its admin.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}.

## Steps

1. Click New group.
2. Enter "Goa Trip" in Name.
3. Choose Trip as the type.
4. Click Save.

## Expected Result

The group "Goa Trip" opens and the signed-in user is listed as its admin.
