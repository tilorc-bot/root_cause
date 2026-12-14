# 20566: Infinite Recursion in Periodicity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20566](https://github.com/sympy/sympy/issues/20566) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2020-12-09 |
| **Updated** | 2020-12-15 |

## Body

I get infinite recursion in the periodicity function (Sympy 1.7), same as in resolved issue https://github.com/sympy/sympy/issues/12620

```python
>>> import sympy as S
>>> S.__version__
'1.7'
>>> x = S.Symbol('x', real=True)
>>> expression = S.exp(S.asin(x))
>>> S.periodicity(expression, x)
```
