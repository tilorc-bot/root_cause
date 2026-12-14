# 16187: Deprecating 'cls' in special matrix constructors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16187](https://github.com/sympy/sympy/issues/16187) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-03-07 |
| **Updated** | 2019-03-07 |

## Body

https://github.com/sympy/sympy/blob/9cb8736a8ab2495e8833de1f2a2b936f922f8111/sympy/matrices/common.py#L654-L903


From #16102

> Also cls seems really awkward. When was it introduced? It seems like if someone wants a certain class, they should do something like TargetClass.jordon_block(size, eigenvalue) instead of passing in TargetClass to the cls kwarg.

> (And I agree about the cls option. I'm not sure what merit there is in passing this rather than using it as the calling class -- either way you have to type it.)

There were some discussions about the keyword argument, and I also think that the keyword would not be any useful at all.
