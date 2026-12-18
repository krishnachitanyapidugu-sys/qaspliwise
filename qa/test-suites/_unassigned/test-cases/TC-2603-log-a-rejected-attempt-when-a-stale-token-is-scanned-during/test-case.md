---
uuid: 1964ff7a-dab6-4a8d-bc9f-1247b3eb4e09
id: TC-2603
title: >-
  Log a rejected attempt when a stale token is scanned during outlet peak
  activity
suite: null
priority: MEDIUM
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

Verify that the system still records the rejection when multiple valid operations are happening around the same time.

## Preconditions

'- An authenticated outlet staff user exists and is signed in.
- Outlet O-112 exists and is linked to the member's program.
- Member M-213 has token T-PEAK-STALE issued 15 minutes ago.
- At least three other successful check-ins for different valid tokens are occurring in the same time window.
- Audit/log storage is available and time-stamped entries can be reviewed.

## Steps

1. While other valid check-ins are in progress, scan QR code token T-PEAK-STALE.
2. Capture the response.
3. Review the audit log for the rejected scan entry.

## Expected Result

'- The stale token is rejected with 'Invalid code'.
- The rejected scan is logged even during concurrent outlet activity.
- No check-in is created for T-PEAK-STALE.
