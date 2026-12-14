# 25705: simplification strategy needed to handle expressions like `cos(2)**2+sin(2)**2+Rational(1, 10**120)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25705](https://github.com/sympy/sympy/issues/25705) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2023-09-20 |
| **Updated** | 2023-09-20 |

## Body

While the expressions `eq = cos(2)**2+sin(2)**2+x` simplifies quickly when `x` is a symbol or Rational not too small, it takes several seconds to evaluate if `x = 1/S(10**120)`. A potential simplification strategy could be to separate Function-related terms from non-Function terms:
```python
>>> eq.as_independent(Function, as_Add=True)
(x, cos(2)**2 + sin(2)**2)
```
Simplifying both of those expressions is fast (as is adding them back together).
