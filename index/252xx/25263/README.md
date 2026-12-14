# 25263: simplify(x/x) simplifies to 1 instead of 1 when x is not 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25263](https://github.com/sympy/sympy/issues/25263) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2023-06-20 |
| **Updated** | 2024-04-02 |

## Body

Edit:  The simplify function has nothing to with this issue as Oscar points out: x/x automatically simplifies to 1 which is very confusing and probably not a good idea.

---

```
>>> from sympy import simplify
>>> from sympy.abc import x
>>> simplify(x/x)
1
```

See [this stack exchange post](https://math.stackexchange.com/questions/804139/is-x-x-equal-to-1).

[Wolframalpha agrees](https://www.wolframalpha.com/input?i=x%2Fx+where+x%3D0).
