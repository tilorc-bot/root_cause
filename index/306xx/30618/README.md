# 30618: Extended real numbers should be not closed under addition or multiplication

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30618](https://github.com/sympy/sympy/issues/30618) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2026-09-29 |
| **Updated** | 2026-09-29 |

## Body

```python
>>> x, y = symbols('x y')
>>> ask(Q.extended_real(x + y), Q.extended_real(x) & Q.extended_real(y))   # True
True
>>> ask(Q.extended_real(x * y), Q.extended_real(x) & Q.extended_real(y))   # True
True
```

If x=oo and y=-oo then x+y is nan. Similarly, if x=0 and y=oo then x*y is nan. 
