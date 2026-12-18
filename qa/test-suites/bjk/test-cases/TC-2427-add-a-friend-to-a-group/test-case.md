---
uuid: 4e3b065c-2111-470a-91c7-ac90b251aead
id: TC-2427
title: Add a friend to a group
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
script_updated_at: '2026-11-04T07:23:05.158Z'
last_run:
  status: passed
  environment: development
  at: '2026-11-04T06:33:09.085Z'
  error: null
---
## Description

Given a group the user admins, when they add a friend, then the friend is listed as a member.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. The user admins a group ${TEST_GROUP_NAME}. ${TEST_FRIEND_EMAIL} is their friend and not yet in the group.

## Steps

1. Open the group ${TEST_GROUP_NAME}.
2. Click Add member.
3. Choose ${TEST_FRIEND_EMAIL}.
4. Click Add.

## Expected Result

${TEST_FRIEND_EMAIL} is listed as a member of ${TEST_GROUP_NAME}.
