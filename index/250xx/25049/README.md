# 25049: how to prevent Piecewise from appearing when simplifying a expression with sign func?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25049](https://github.com/sympy/sympy/issues/25049) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-13 |
| **Updated** | 2023-04-13 |

## Body

Hi, I want to simplify an expression that may contain a `sign` function, but it will give me a `Piecewise` function. I used `my_measure` to stop this from happening, but it didn't work, what should I do?

Here is my code

```python
from sympy import simplify, sign, count_ops, symbols, sin, cos

def my_measure(expr):
    from sympy import Symbol, S
    SIGN = Symbol('SIGN')
    PIECEWISE = Symbol('PIECEWISE')
    count = count_ops(expr, visual=True).subs(SIGN, 0).subs(PIECEWISE, 1000)
    count = count.replace(Symbol, type(S.One))
    return count

x = symbols('x')
expr = x + sign(x) + (x + x**2)/(x*sin(x)**2 + x*cos(x)**2)
expr2 = simplify(expr,measure=my_measure)
print(expr2)
```

Output:
```python
Piecewise((1, Eq(x, 0)), (2*x + x/Abs(x) + 1, True))
```
