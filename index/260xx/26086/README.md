# 26086: equals doesn't always simplify powers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26086](https://github.com/sympy/sympy/issues/26086) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-01-16 |
| **Updated** | 2024-01-26 |

## Body

`equals` sometimes doesn't cancel things that *seem* obvious. With
```
a, b, c, x, y = symbols('a b c x y', real=True)
n = symbols('n', integer=True, positive=True)
```
and
```
d = (a * x**n + b * x**(n-1)) / x**n
test = a + b / x
```
the expression `d.equals(test)` returns `True`. With the slightly simpler but complex-valued expression
```
d = (b * (x + I * y)**(n-1) + c) / (x + I * y)**n
test = b / (x + I * y) + c / (x + I * y)**n
```
`d.equals(test)` returns `True`. But with
```
d = (a * (x + I * y)**n + b * (x + I * y)**(n-1)) / (x + I * y)**n
test = a + b / (x + I * y)
```
the expression `d.equals(test)` returns `None`. 

I think we'd like it to return `True` in all of these cases. [Others](https://stackoverflow.com/questions/77823657/sympy-equality-test-with-complex-rational-functions-gives-none-unknown/77824284#77824284) have pointed out that you can call  `expand` and `simplify` on `d - test` and get `0`, so `equals` could have done something like that. I can't call it a bug, since it occurs to me that the job of `equals` can be difficult. Is there a practical way for it to do better?
