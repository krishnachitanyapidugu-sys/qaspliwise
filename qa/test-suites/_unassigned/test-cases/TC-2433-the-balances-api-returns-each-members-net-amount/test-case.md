---
uuid: 4ed8e6d5-e243-4fd1-8eca-ee762ab6a567
id: TC-2433
title: The balances API returns each member's net amount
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

Given a group, when the balances API is called, then it returns each member's net amount.

## Preconditions

An API token ${TEST_API_TOKEN} for ${TEST_USERNAME}. A group ${TEST_GROUP_ID} where the user paid 1200.00 split equally with one friend.

## Steps

1. Send GET ${TEST_BASE_URL}/api/groups/${TEST_GROUP_ID}/balances with header Authorization: Bearer ${TEST_API_TOKEN}.

## Expected Result

Status 200; the JSON lists the user with net 600.00 and the friend with net -600.00.
