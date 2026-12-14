# 17558: not able to apply subs to expression with partial derivatives

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17558](https://github.com/sympy/sympy/issues/17558) |
| **State** | open |
| **Labels** | `calculus`, `core` |
| **Opened** | 2019-09-01 |
| **Updated** | 2019-09-05 |

## Body

Hi,

Given a function f, a function G, and a Symbol x, I'm using SymPy to compute:
```
eq = G(x, f(x)).diff(x)
```

Then, I would like to replace G with a given expression F (in the example below I use `F = 4 - 2 * x + x * exp(y)`) of two variables x and y (for which I know the formula). So I do:
```
eq = G(x, f(x)).diff(x)
eq = eq.doit()
eq = eq.subs(G(x, f(x)), F.subs(y, f(x)))
eq = eq.doit()
```
but the partial derivative G is not replaced in the equation. Any ideas how I could also replace it?

Also, I noticed that the output I obtain for `eq` after these 4 lines is different if I remove the first `eq = eq.doit()` (see screenshot). I find it a bit confusing, is that expected?
![image](https://user-images.githubusercontent.com/8885556/64079165-6627b980-cce4-11e9-9a0c-67cd6fa611b3.png)

Thank you!
