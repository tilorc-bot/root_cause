# 27112: Double sums are not created or evaluated in the correct order in evalf and lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27112](https://github.com/sympy/sympy/issues/27112) |
| **State** | open |
| **Labels** | `concrete`, `utilities.lambdify` |
| **Opened** | 2024-09-25 |
| **Updated** | 2024-09-26 |

## Body

To demonstrate, I create a simple double sum:

```
from sympy import lambdify, abc, Sum

expr = Sum(Sum(1, (abc.j, 0, abc.i)), (abc.i, 0, 10))
fun = lambdify((), expr)
print(fun.__doc__)
fun()
```

Output is :
```
...
Expression:
Sum(1, (j, 0, i), (i, 0, 10))
Source code:
def _lambdifygenerated():
    return (builtins.sum(1 for j in range(0, i+1) for i in range(0, 10+1)))
...
```

And the code throws an error, because the python code should be:

```
def _lambdifygenerated():
    return (builtins.sum(1 for i in range(0, 10+1) for j in range(0, i+1)))
```

So, either the translation of two individual Sums into one Sum produces the wrong order. Or the lamdification order needs to be swapped.

Also, I found that evalf and lamdify do not handle double sums in the same way:

```
expr = sympy.Sum(1, (abc.i, 0, 10), (abc.j, 0, abc.i))

print(expr.evalf()) # -> Sum(1, (i, 0, 10), (j, 0, i))
print(lambdify((), expr)()) # -> 66
```

