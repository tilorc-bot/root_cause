# 27322: Why this equation `sign(1-1/x**2)/x**3` hasn't solution. But wolfram has solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27322](https://github.com/sympy/sympy/issues/27322) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-11-27 |
| **Updated** | 2024-11-27 |

## Body

```python
>>> from sympy import Eq, sign, Symbol, solveset
>>> x = Symbol('x', real=True)
>>> solveset(Eq(sign(1-1/x**2)/x**3, 0))
Complement(ConditionSet(x, Eq(sign((x**2 - 1)/x**2), 0), Complexes), {0})
```

Wolfram: https://www.wolframalpha.com/input?i=2*sign%283+-+1%2Fx%5E2%29%2Fx%5E3+%3D+0

![Image](https://github.com/user-attachments/assets/3d4fea1e-da62-4841-8ed3-aba5cdb18e72)

