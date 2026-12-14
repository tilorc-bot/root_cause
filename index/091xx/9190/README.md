# 9190: 1x1 Matrix + scalar should be valid

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9190](https://github.com/sympy/sympy/issues/9190) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2015-03-23 |
| **Updated** | 2024-04-25 |

## Body

Some calculations I've beren doing lately involve both matrices and scalars. An example calculation would be:

```
w = Matrix([1, 2, 3])
x = symbols('x')
x + w.T*w
```

This results in an error:

```
TypeError: cannot add matrix and <class 'sympy.core.symbol.Symbol'>
```

In my mind, this should be valid. Currently, I can get around it by indexing out the solution, but ideally I wouldn't have to do this. Two solutions:
1. expr + 1x1 Matrix -> expr
2. expr + 1x1 Matrix -> Matrix

I would prefer solution 1, as matrix operations that map to scalars I would most likely want to use as a scalar. However, an argument for 2 could be made, because then all matrix operations always result in matrices. Either way, this shouldn't error (IMO).

