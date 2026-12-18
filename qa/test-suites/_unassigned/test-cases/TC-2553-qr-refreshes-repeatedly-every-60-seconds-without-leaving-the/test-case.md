---
uuid: 0dc20ad4-75e9-4d83-b4a9-4e5f2e469e42
id: TC-2553
title: QR refreshes repeatedly every 60 seconds without leaving the card screen
suite: null
priority: HIGH
severity: MEDIUM
status: DRAFT
automation: MANUAL
automation_id: null
suite_order: null
tags:
  - Integration
requirements:
  - id: PRJ_001-EPIC-01-STORY-01
    title: 'Imported Req: PRJ_001-EPIC-01-STORY-01'
  - id: '358'
    title: Imported Test Cases
---
## Description

Verify multiple refresh cycles continue to replace the QR token as long as the membership card stays open.

## Preconditions

Active member account exists for user U1. U1 is authenticated on a connected device. The membership card screen can remain open for several minutes. Test harness can capture each QR token and validate it.

## Steps

1. Open the membership card and record the first QR token as Token 1.
2. Wait 60 seconds and record the newly displayed QR token as Token 2.
3. Wait another 60 seconds and record the newly displayed QR token as Token 3.
4. Validate Token 1, Token 2, and Token 3 using the check-in validation flow.
5. Compare the tokens against each other.

## Expected Result

Each 60-second interval produces a different QR token. Token 1 becomes invalid after Token 2 appears, Token 2 becomes invalid after Token 3 appears, and only the latest displayed token is valid at each point in time.
