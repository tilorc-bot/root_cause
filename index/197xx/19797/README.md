# 19797: Weird thing is Pow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19797](https://github.com/sympy/sympy/issues/19797) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-07-18 |
| **Updated** | 2020-07-26 |

## Body

```
z = Symbol('z', real=True)
(z**2)**x
```

It is automatically rewritten as `abs(z)**(2x)`. How to avoid it? And is absolute value necessary here?
