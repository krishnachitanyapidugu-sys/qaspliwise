---
uuid: c8c1a6b5-28e5-40a6-949d-cbcc82827b07
id: TC-2555
title: >-
  Two devices logged in as the same member do not share a stale token after
  refresh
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

Verify a token visible on one device becomes invalid after the card refreshes on that device, even if another device still shows an older screen state.

## Preconditions

Same active member account U1 is authenticated on Device A and Device B. Both devices can open the membership card. The partner validation flow can test tokens from either device. Device A and Device B have independent app sessions and stable network connectivity.

## Steps

1. Open the membership card on Device A and record Token A1.
2. Open the membership card on Device B and record Token B1.
3. Keep Device B on the card screen and wait 60 seconds so it refreshes to Token B2.
4. Submit Token A1 to the validation flow.
5. Submit Token B1 to the validation flow.
6. Submit Token B2 to the validation flow.

## Expected Result

After Device B refreshes, Token B1 is rejected and Token B2 is accepted. Token A1 is also rejected once it is stale. Each device must reflect the current validity window independently, with only the latest token accepted.
