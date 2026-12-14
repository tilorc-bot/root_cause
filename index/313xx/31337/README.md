# 31337: non-Integer Range indexing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31337](https://github.com/sympy/sympy/issues/31337) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2026-11-25 |
| **Updated** | 2026-11-25 |

## Body

In addition to what is listed in #31288, Range does not flag invalid index values:
```python
>>> Range(10)[1.5]
1.50000000000000
>>> Range(10)[Rational(3, 2)]
3/2
>>> Range(0, 10, 2)[Rational(3, 2)]
3
```
None of those results are in the given Range.
