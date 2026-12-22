---
uuid: d1634317-ff69-4aa7-b370-ca5623d63aa9
id: TC-2462
title: >-
  Ensure After clearing the cache, the user should not need to reinstall the
  card. The blank PWA issue should resolve automatically, and the card should
  refresh on its own.
suite: null
priority: HIGH
severity: MEDIUM
status: APPROVED
automation: MANUAL
automation_id: PWA_07
suite_order: null
tags:
  - Happy flow
requirements:
  - id: >-
      Imported Req: PWA application goes blank , when the user clear the cache
      in any of the web browsers; PWA-Home screen
    title: >-
      Imported Req: Imported Req: PWA application goes blank , when the user
      clear the cache in any of the web browsers; PWA-Home screen
  - id: '358'
    title: Imported Test Cases
script_status: awaiting_review
script_framework: playwright-python
script_updated_at: '2026-12-22T11:11:20.320Z'
last_run:
  status: failed
  environment: development
  at: '2026-12-22T11:11:30.596Z'
  error: >-
    The script did not pass against the app (an assertion, selector or step in
    the script).
---
## Description

_Not specified._

## Preconditions

User should have 
install application

## Steps

1.Just check the PWA blank went issue

## Expected Result

After clearing the cache, the user should not need to reinstall the card. The blank PWA issue should resolve automatically, and the card should refresh on its own.
