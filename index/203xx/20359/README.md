# 20359: Make parse_expr() faster for large expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20359](https://github.com/sympy/sympy/issues/20359) |
| **State** | open |
| **Labels** | `Performance`, `core`, `core.sympify`, `parsing` |
| **Opened** | 2020-10-29 |
| **Updated** | 2020-10-30 |

## Body

```
In [1]: %time a = sympify(' + '.join(['x%i' % i for i in range(1000)]))
CPU times: user 4.64 s, sys: 20.3 ms, total: 4.66 s
Wall time: 4.68 s

In [2]: %time a = sympify(' & '.join(['x%i' % i for i in range(1000)]))
CPU times: user 46.8 s, sys: 165 ms, total: 47 s
Wall time: 47.1 s
```

```
In [1]: %time a = And(*[Symbol("x%i" % i) for i in range(1000)])
CPU times: user 178 ms, sys: 2.21 ms, total: 180 ms
Wall time: 179 ms

In [2]: %time a = Add(*[Symbol("x%i" % i) for i in range(1000)])
CPU times: user 44.4 ms, sys: 3.06 ms, total: 47.4 ms
Wall time: 51.4 ms
```

The problem is that things get parsed pairwise, which then have to be flattened. This should itself be faster, but the parser can at least work around this by unflattening manually. 

I think And is slow because of the use of `ordered`. I've talked about this on other issues, but we should figure out how to remove this. `ordered` calls in the core slow things down a lot. 
