# 19752: gammasimp can be improved for integer variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19752](https://github.com/sympy/sympy/issues/19752) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-12 |
| **Updated** | 2020-07-12 |

## Body

For `a1, b1` being `integers`:

```
In [113]: y1
Out[113]:
Gamma(a1)*Gamma(1 - a1)
-----------------------
Gamma(b1)*Gamma(1 - b1)

In [114]: y1.gammasimp()
Out[114]:
Gamma(a1)*Gamma(1 - a1)
-----------------------
Gamma(b1)*Gamma(1 - b1)
```

Ideally, this should be `(-1)**(a1 - b1)` rather being unevaluated. 

So, I think `gammasimp` can be improved for such cases.
