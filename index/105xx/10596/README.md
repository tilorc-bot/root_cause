# 10596: factor(Integer/Rationals) does not

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10596](https://github.com/sympy/sympy/issues/10596) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2016-02-15 |
| **Updated** | 2019-03-20 |

## Body

```
In [1]: factor(987)
Out[1]: 987

In [2]: factor(S(987)/4)
Out[2]: 987/4
```

Is there a reason for this? I know there is the specialized `factorint`. It would be convenient to have it all in one command.

```
sage: factor(987)
3 * 7 * 47
sage: factor(987/4)
2^-2 * 3 * 7 * 47
sage: factor(x^2-1)
(x + 1)*(x - 1)
```

Also, there is this inconsistency:

```
In [7]: S(1).factors()
Out[7]: {1: 1}

In [8]: factorint(S(1))
Out[8]: {}
```

