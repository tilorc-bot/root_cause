# 23385: Handling of arg() and real variables in integration is incomplete

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23385](https://github.com/sympy/sympy/issues/23385) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2022-04-19 |
| **Updated** | 2022-05-07 |

## Body

Suppose I want to integrate `exp(-x**2 * y)` from 0 to infinity. If I set `y` to be positive, I get the expected result:

```
>>> y = symbols("y", positive=True)
>>> integrate(exp(-x**2 * y), (x, 0, oo))
 √π
────
2⋅√y
````

Similarly, the negative version is as expected:
```
>>> y = symbols("y", negative=True)
>>> integrate(exp(-x**2 * y), (x, 0, oo))
∞
```

However, if I set `y` to be real (or integer), SymPy gives me the following output:

```
>>> y = symbols("y", real=True)
>>> integrate(exp(-(x**2) * y), (x, 0, oo))
⎧    √π                      π
⎪   ────      for │arg(y)│ ≤ ─
⎪   2⋅√y                     2
⎪
⎪∞
⎨⌠
⎪⎮    2
⎪⎮  -x ⋅y
⎪⎮ ℯ      dx     otherwise
⎪⌡
⎩0
```

The expected output is `√π/(2⋅√y) for y > 0, ∞ otherwise`.

SymPy appears to be using the `arg()` function to check things, but in the case of real numbers, it's failing to recognize that there are only three possibilities for `arg(y)` : `NaN` for `y = 0`, `0` for `y > 0`, and `π` for `y < 0`. Instead, SymPy should be evaluating the three cases separately.
