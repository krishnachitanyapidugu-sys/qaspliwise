---
uuid: 3c949bd9-2004-4ace-a6cc-02285724e7f9
id: TC-2432
title: The person paid gets an email when a settlement is recorded
suite: null
priority: MEDIUM
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Integration
requirements:
  - id: SPLITWISE-EPIC-01-STORY-04
    title: See balances and settle up
---
## Description

Given a settlement is recorded, when it is saved, then the person who was paid gets an email about it.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}. ${TEST_FRIEND_EMAIL} owes the user 600.00 in ${TEST_GROUP_NAME} and can read their mailbox.

## Steps

1. Record a cash settlement of 600.00 from ${TEST_FRIEND_EMAIL} in ${TEST_GROUP_NAME}.
2. Open the mailbox of ${TEST_FRIEND_EMAIL}.

## Expected Result

An email "You settled up in ${TEST_GROUP_NAME}" arrives within 2 minutes, showing 600.00.
