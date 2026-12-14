# 30998: integrate hangs on some float exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30998](https://github.com/sympy/sympy/issues/30998) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-08 |
| **Updated** | 2026-11-08 |

## Body

This integral never returns. I'm leaning toward the cause that it hangs rather than that it's super slow, because wolframalpha gives the answer in an instant while this one runs 15 minutes without finishing.

```python

from sympy import integrate, symbols
y = symbols('y', real=True)
integrate(1/(y**0.5 + 1), y)

```

Trying to see if I can debug and fix it.
