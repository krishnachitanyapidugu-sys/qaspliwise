---
uuid: a21d8517-2c8d-4bf8-93b1-1d2528905cce
id: TC-2426
title: Saving a group without a name shows "Name is required"
suite: null
priority: MEDIUM
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Validation
requirements:
  - id: SPLITWISE-EPIC-01-STORY-02
    title: Create a group and add members
---
## Description

Given the new group form, when the name is left empty, then "Name is required" is shown and no group is created.

## Preconditions

The user is signed in as ${TEST_USERNAME} with password ${TEST_PASSWORD}.

## Steps

1. Click New group.
2. Leave Name empty.
3. Click Save.

## Expected Result

"Name is required" is shown under Name and no group is created.
