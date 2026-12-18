# QA — Splitwise

This repository is the home of this project's QA automation. ADIS keeps it in sync with the
Hub both ways: a change approved in the Hub is committed here, and a change pushed here shows
up in the Hub. Test runs and their results live in the Hub, not here.

## Layout

| Path | Contents |
| --- | --- |
| `project.yaml` | Project identity and sync layout version |
| `CONVENTIONS.md` | Your rules for the QA agent: it reads this before writing any script |
| `parameters/global.yaml` | Values shared by every environment (secret values are never written here) |
| `parameters/environments/*.yaml` | Per-environment values |
| `setups/<key>.yaml` | Reusable setups (sign in, create a record…) that tests run first |
| `test-suites/<suite>/suite.yaml` | Suite definition |
| `test-suites/<suite>/test-cases/TC-*/test-case.md` | Test case, as front matter + prose |
| `test-suites/<suite>/test-cases/TC-*/scripts/*` | The latest automation script, one file per framework, whatever its review stage (`script_status` in test-case.md) |
| `test-suites/<suite>/test-cases/TC-*/scripts/*.data.yaml` | The test data that script needs |

Test cases with no suite live under `test-suites/_unassigned/`.

## Rules

- The `uuid` in each file's front matter is the permanent identity of that object.
  Renaming a file or folder is fine; **deleting the `uuid` line is not** — it makes the
  object look new and creates a duplicate on the next pull.
- Secret parameter values are written as `***`. Pull ignores that
  placeholder, so it can never overwrite a real secret. Add secrets in the Hub, not here.
- Scripts are stored verbatim. Whatever is in the file is what runs.
- Every script ADIS writes is here, at every stage: `script_status` in test-case.md says whether it
  is a draft, awaiting review, sent back, approved, blocked or a failed generation. A script edited
  here becomes a new version in the Hub; it is approved only if its last version was approved and it
  passes the approval check (data file, only TEST_BASE_URL and DATABASE_URL from outside).
