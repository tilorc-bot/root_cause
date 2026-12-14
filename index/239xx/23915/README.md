# 23915: Limit can't handle complex base with magnitude less than 1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23915](https://github.com/sympy/sympy/issues/23915) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2022-08-11 |
| **Updated** | 2022-08-14 |

## Body

```
from sympy import sympify, gruntz, limit

def try_limit(expr):
    try:
        L = limit(sympify(expr), sympify("k"), sympify("oo"))
        print(f"Solved {expr} : {L}")
    except NotImplementedError as err:
        print(f"Could not solve {expr}")
        print(err)

try_limit("(0.1 + 0.1*I)^k") # == 0 --- solved
try_limit("(0.1 + 0.1*I)^k / (0.2 + 0.2*I)^k") # == 0 --- fails
try_limit("(1 + (0.1 + 0.1*I)^k) / (2 + (0.2 + 0.2*I)^k)") # == 1/2 --- fails
```
Under what conditions can I manually replace these terms with 0? If |z| < 1 and z appears as term in a non-zero sum, is it always safe to replace z with 0? I can see why the second limit is tricky, but the other two seem like they could be handled with heuristics.
