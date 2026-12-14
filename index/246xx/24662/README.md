# 24662: Sage tests failing due to repository not found

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24662](https://github.com/sympy/sympy/issues/24662) |
| **State** | open |
| **Labels** | `CI`, `Testing` |
| **Opened** | 2023-02-05 |
| **Updated** | 2023-02-25 |

## Body

CC @mkoeppe 

After merging #24661 I see failures of the Sage job:
```
  remote: Repository not found.
  Error: fatal: repository 'https://github.com/sagemath/sage/' not found
  Error: The process '/usr/bin/git' failed with exit code 128
```
Is this due to the migration of Sage to GitHub?

failure log (I tried rerunning this but same result):
https://github.com/sympy/sympy/actions/runs/4098648356/jobs/7067954082
