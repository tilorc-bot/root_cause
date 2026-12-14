# 10462: solve(check=True) loses solutions due to accuracy loss

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10462](https://github.com/sympy/sympy/issues/10462) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2016-01-25 |
| **Updated** | 2016-02-08 |

## Body

See https://stackoverflow.com/questions/34937450/sympy-seems-to-break-down-with-higher-numbers. An example is

```
In [4]: FV, n = sp.symbols("FV n")

In [5]: eq = sp.Eq(FV, sp.S("500 * 1.02 ** n"))

In [7]: for fv in range(1870, 1875, 1):
...:         sols = sp.solve(eq.subs({FV:fv}))
...:         print("{}: {}".format(fv, sols))
...:
1870: [66.6116466112007]
1871: [66.6386438584579]
1872: []
1873: []
1874: []
```

The same happens if you use an exact value instead of 1.02. If you use `solve(check=False)` you get all the solutions

```
In [8]: for fv in range(1870, 1875, 1):
        sols = sp.solve(eq.subs({FV:fv}), check=False)
        print("{}: {}".format(fv, sols))
...:
1870: [66.6116466112007]
1871: [66.6386438584579]
1872: [66.6656266802551]
1873: [66.6925950919998]
1874: [66.7195491090752]
```

