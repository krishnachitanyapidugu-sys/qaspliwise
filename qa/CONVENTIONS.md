# QA conventions — Splitwise

The QA agent reads this file before it plans and writes every script. Edit it like any other file:
the next generation follows what it says. Keep it short and concrete.

## Scripts

- One script per test case and framework, at `test-suites/<suite>/test-cases/TC-<id>-<slug>/scripts/`.
- Python Playwright, async API. Every step is a `step(...)` with a clear name; assertions use `expect`.
- Selectors, in order of preference: `data-testid`, accessible role + name, visible text read from the app's
  source, form `name`/`id`. A structural CSS/XPath selector only when nothing else exists, with a comment.
- Wait for state (`expect(...).to_be_visible()`, URL, network idle), never a fixed sleep.
- Assert on the exact text the app renders (read it from the source), not a paraphrase of the test case.

## Data

- No parameters. Every value a script uses comes from its test data file (`scripts/<framework>.data.yaml`),
  from a setup's outputs, or from the environment the portal provides (base URL, secrets by name).
- Test data describes only the rows the assertions need (at most 30), with foreign keys as references, never
  fixed ids. Expected totals are computed from those rows, never typed in.
- Secrets are referenced by name only. A secret value never appears in this repository.

## Setups

- Reuse a setup from `setups/` for any precondition it covers (sign in, create a record) instead of
  repeating that work in the script.

## Team rules

<!-- Add your own rules here, one bullet each. The agent treats them as requirements. -->
