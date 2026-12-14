# 24831: Enable code coverage Github Actions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24831](https://github.com/sympy/sympy/issues/24831) |
| **State** | open |
| **Labels** | `CI`, `Coverage` |
| **Opened** | 2023-03-02 |
| **Updated** | 2026-08-27 |

## Body

Since we are now on Github Actions, it would be nice if we enabled automated code coverage reports for PRs to find bugs where test cases aren't actually testing the right functionality etc. Codecov.io is a popular website to upload code coverage reports and has good Github action integration (https://github.com/codecov/codecov-action), but there are various other tools that can be used instead. We already have scripts that generate the codecov reports: https://github.com/sympy/sympy/blob/c7fe006d84d846a548e17aa4707e3639573b7a51/bin/coverage_report.py so we might as well display it on PR and show the diff in coverage that each PR is adding to the codebase.
