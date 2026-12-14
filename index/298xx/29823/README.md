# 29823: Simplify using sympy.physics.units

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29823](https://github.com/sympy/sympy/issues/29823) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-02 |
| **Updated** | 2026-06-02 |

## Body

I try to simplify an expression:
```python
(a+s.sqrt(a*(a*s.sqrt(1/a) * micrometer**0.5+micrometer-a))).subs([(a, micrometer)]).simplify()
```

Error: This results in:
``` um**1 + um```

I would expect to simplify to:
```2 * um```

What is strange that somehow um**1 and um are seen as different.
