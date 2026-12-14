# 7168: series(log(x)**a*exp(-b*x), x, x0=1, n=2) wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7168](https://github.com/sympy/sympy/issues/7168) |
| **State** | open |
| **Labels** | `imported`, `series` |
| **Opened** | 2013-10-23 |
| **Updated** | 2019-04-15 |

## Body

```
a, b, x = symbols('a b x', real=True)
series(log(x)**a*exp(-b*x), x, x0=1, n=2)

returns wrong result: O(log(x)**2)


@XFAIL
def test_X12():
    # Look at the generalized Taylor series around x = 1
    # Result => (x - 1)^a/e^b [1 - (a + 2 b) (x - 1) / 2 + O((x - 1)^2)]
    # http://www.wolframalpha.com/input/?i=Series%5BLog%5Bx%5D%5Ea*Exp%5B-b*x%5D%2C+%7Bx%2C1%2C0%7D%5D a, b, x = symbols('a b x', real=True)
    # series returns O(log(x)**2)
    assert (series(log(x)**a*exp(-b*x), x, x0=1, n=2) ==
            (x - 1)**a/e**b*(1 - (a + 2*b)*(x - 1)/2 + O((x - 1)**2))
```

Original issue for #7168: http://code.google.com/p/sympy/issues/detail?id=4069
Original author: https://code.google.com/u/118279007905392951376/

