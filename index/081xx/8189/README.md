# 8189: `1/3 == S(1)/3` must be false

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8189](https://github.com/sympy/sympy/issues/8189) |
| **State** | open |
| **Labels** | `Needs Decision`, `core`, `floats` |
| **Opened** | 2014-10-03 |
| **Updated** | 2019-03-24 |

## Body

`1/3 == S(1)/3`  has value  `True` but `1/3`  is a float, and `S(1)/3` a rational.

