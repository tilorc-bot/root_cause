# 10228: cse optimizations don't handle x**2 == x*x and 2*x == x + x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10228](https://github.com/sympy/sympy/issues/10228) |
| **State** | open |
| **Labels** | `simplify`, `utilities.codegen` |
| **Opened** | 2015-12-10 |
| **Updated** | 2017-06-27 |

## Body

```
In [11]: cse([x*y, x*x*y], optimizations='basic')
Out[11]:
⎛    ⎡      2  ⎤⎞
⎝[], ⎣x⋅y, x ⋅y⎦⎠

In [13]: cse([x + y, 2*x + y], optimizations='basic')
Out[13]: ([], [x + y, 2⋅x + y])
```

We should add optimizations to split out integer powers to multiplications and integer multiples to additions. Some care must be taken to avoid unnecessary splitting for very large powers or multiples. 

