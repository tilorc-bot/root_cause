# 30441: `manualintegrate` / wrong result: `integrate(x**m * (a + b * x**n) ** p, x, manual=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30441](https://github.com/sympy/sympy/issues/30441) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-08 |
| **Updated** | 2026-09-28 |

## Body

sympy commit hash: d701e5949291fcff55903d13dd2b711d75d4ee42 (current master)
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: x, a, b = symbols('x a b')

In [2]: m, n, p = -1, 2, -S(3)/2

In [3]: f = x**m * (a + b * x**n) ** p

In [4]: F = integrate(f, x, manual=True)

In [5]: f.subs({x: 4, a: 0, b: 1}) - diff(F, x).subs({x: 4, a: 0, b: 1})
Out[5]: 1/256
expected result = 0
```

Inspired by https://github.com/sympy/sympy/pull/30161, https://github.com/sympy/sympy/issues/29327#issuecomment-4040285637.

