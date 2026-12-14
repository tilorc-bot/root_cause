# 24150: BUG: parse_mathematica uses wrong operation priority with negative numbers in the exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24150](https://github.com/sympy/sympy/issues/24150) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-10-21 |
| **Updated** | 2026-08-14 |

## Body

Correct:
```
>>> parse_mathematica("2^10*x")
1024*x
```

Incorrect:
```
>>> parse_mathematica("2^-10*x")
2**(-10*x)
```
