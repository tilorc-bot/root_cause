# 26791: GF comparison broken with flint

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26791](https://github.com/sympy/sympy/issues/26791) |
| **State** | open |
| **Labels** | `Documentation`, `flint`, `polys` |
| **Opened** | 2024-07-10 |
| **Updated** | 2025-04-14 |

## Body

https://github.com/sympy/sympy/pull/25663 also broke the following code:

```python
> from sympy import FF, Integer
> K = FF(11)
> a = K(3)
> a == 3
  True
> a == -8
  True

# Currently (flint)
> a == Integer(3)
  True
> a == Integer(-8)
  False

# Before
> a == Integer(3)
  True
> a == Integer(-8)
  True
```

A simple wrapping of `Integer` around a pure int breaks comparisons. This is a significant regressionin a rather basic feature.
