# 10804: 1/limit(airybi(x)*root(x, 4)*exp(-2*x**(S(3)/2)/3), x, oo)**2 is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10804](https://github.com/sympy/sympy/issues/10804) |
| **State** | open |
| **Labels** | `Wrong Result`, `series` |
| **Opened** | 2016-03-11 |
| **Updated** | 2016-03-21 |

## Body

```
In [4]: 1/limit(airybi(x)*root(x, 4)*exp(-2*x**(S(3)/2)/3), x, oo)**2
Out[4]: zoo
```

The answer should be `pi`. c.f.

```
In [7]: 1/mpmath.limit(lambda x: mpmath.airybi(x)*x**0.25*mpmath.exp(-2*x**1.5/3), mpmath.inf, exp=True)**2
Out[7]: mpf('3.1415926535897936')
```

