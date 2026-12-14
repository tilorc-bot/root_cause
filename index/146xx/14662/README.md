# 14662: Assumption fails unless common factor is extracted

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14662](https://github.com/sympy/sympy/issues/14662) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2018-04-26 |
| **Updated** | 2019-02-11 |

## Body

Thanks for working on this great package. I believe I have found a bug, and I have a workaround but I am not familiar with the sympy codebase, so maybe this reproducible example can be useful for someone to fix it:

This reproducible example has been tested with the current git master (as well as versions 1.1.1 and 0.7.6) leading to the same results (albeit different speeds, current version being slower).

Given `a`, `b`, `c` with `a-b > 0` and `c > 0`, we know `(a-b)*c > 0`.
However the expression `a*c - b*c > 0` is not resolved to `True`.
As a workaround I can simplify the expression before `ask`ing. Is this a bug?

```python
from sympy.abc import a,b,c
from sympy.assumptions import assuming, Q, ask
from sympy import simplify

with assuming(Q.positive(a-b), Q.positive(c)):
    # This works:
    print("Should be True and it is:", ask(Q.positive((a-b)*c))) # True!
    # Expand the product: (a-b)*c = a*c - b*c
    # Now this fails:
    print("Should be True and it is:", ask(Q.positive(a*c - b*c))) # None :-(
    # Workaround: Simplify the expansion
    print("Should be True and it is:", ask(Q.positive(simplify(a*c - b*c)))) # True
```
