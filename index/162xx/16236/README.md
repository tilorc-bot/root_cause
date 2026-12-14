# 16236: local regression with codecoverage

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16236](https://github.com/sympy/sympy/issues/16236) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2019-03-11 |
| **Updated** | 2019-03-11 |

## Body

After codecoverage testing was added to SymPy, my local codecoverage testing breaks because the file it is trying to write the output to is not (locally) valid:

formerly
```
C:\Users\cps\sympy\.coverage
```
now
```
C:\.coverage.chris-lt.1864.496994
```

Perhaps we need a switch to know if codecoverage is being run locally or if it is being run on Travis.
