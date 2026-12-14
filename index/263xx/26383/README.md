# 26383: suboptimal equals checking of tan(2*x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26383](https://github.com/sympy/sympy/issues/26383) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-03-21 |
| **Updated** | 2024-03-29 |

## Body

```python
>>> ans = 2*tan(x)/(1 - tan(x)**2)
>>> assert (tan(2*x)).equals(ans) is None
True
>>> tan(2*x).expand(trig=1) == ans
True

