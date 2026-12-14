# 22290: sympify with evaluate=False is leaving an artifact of `1*`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22290](https://github.com/sympy/sympy/issues/22290) |
| **State** | open |
| **Labels** | `parsing`, `printing.pretty` |
| **Opened** | 2021-10-15 |
| **Updated** | 2021-11-18 |

## Body

```python
>>> S('x-3',evaluate=False)
x - 1*3
```
should be `x - 3`
