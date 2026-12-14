# 14117: Run out of coefficient configurations in primitive_element()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14117](https://github.com/sympy/sympy/issues/14117) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-08 |
| **Updated** | 2019-02-26 |

## Body

While working on #8623 I got this example:
```
In [1]: primitive_element([I*sqrt(2*sqrt(2) + 3), I*sqrt(-2*sqrt(2) + 3), I], ex=True)
~/src/sympy/sympy/polys/numberfields.py in primitive_element(extension, x, **args)
    881             break
    882     else:  # pragma: no cover
--> 883         raise RuntimeError("run out of coefficient configurations")
    884 
    885     _, g = g.clear_denoms()

RuntimeError: run out of coefficient configurations
```

BTW, see #13849, where such issue was "fixed".
