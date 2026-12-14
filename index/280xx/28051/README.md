# 28051: cse optimization opportunity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28051](https://github.com/sympy/sympy/issues/28051) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2025-05-08 |
| **Updated** | 2025-11-06 |

## Body

Looking at the cse of the [solutions to a cubic equation](https://stackoverflow.com/a/79608138/1089161) I get

```python
>>> cse(solve(polyeq,x))
[(x0, 8*a + 817/9), (x1, (-556*a + sqrt(-4*x0**3 + (70450/27 - 1112*a)**2)/2 + 35225/27)**(1/3)), (x2, x1/3), (x3, x0/(3*x1)), (x4, sqrt(3)*I/2), (x5, -x4 - 1/2), (x6, x4 - 1/2)], [-x2 - x3 - 41/9, -x2*x5 - x3/x5 - 41/9, -x2*x6 - x3/x6 - 41/9])
>>> _[-1]
[-x2 - x3 - 41/9, -x2*x5 - x3/x5 - 41/9, -x2*x6 - x3/x6 - 41/9]
```

The missed opportunity is to recognize that x6 is just -x5 so the solutions could be written with one less variable as

```python
[-x2 - x3 - 41/9, -x2*x5 - x3/x5 - 41/9, x2*x5 + x3/x5 - 41/9]
```
I am not sure if doing that would allow it to reduce it to

```python
[-x2 - x3 - 41/9, -x6 - 41/9, x6 - 41/9] # x6 = x2*x5 + x3/x5
```
