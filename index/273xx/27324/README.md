# 27324: bug in `S('0.5').round()`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27324](https://github.com/sympy/sympy/issues/27324) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2024-11-28 |
| **Updated** | 2024-12-10 |

## Body

A bug in round function which breaks the previous implementation of round and otherwise expected behaviour.

```python
from sympy import S

## sympy's round
S('0.005').round(2)
# 0.0
S('0.5').round()
# 0

```

Expected answer is  `S('0.005, 2').round(2) == 0.01` and `S('0.5').round() == 1`, which is what sympy used to give before the PR https://github.com/sympy/sympy/pull/16608/files
I even tried in https://www.geogebra.org/classic and https://www.desmos.com/calculator, they also give same output

This case isn't mentioned in the PR description or conversation, that's why I'm thinking it is an unnoticed bug.
