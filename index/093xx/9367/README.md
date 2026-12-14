# 9367: Sympy does not integrate (x**n-1)/ln(x) vs Wolfram

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9367](https://github.com/sympy/sympy/issues/9367) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-05-02 |
| **Updated** | 2021-11-19 |

## Body

Using sympy for [$\int_0^1 \frac{x^n-1}{\ln(x)} $](http://gamma.sympy.org/input/?i=integrate%28%28x**n-1%29%2Fln%28x%29%2C+x%29) output the same integral without solve. Wolfram output [this](http://www.wolframalpha.com/input/?i=integrate%28%28x**n-1%29%2Flog%28x%29%2C+x%29).

