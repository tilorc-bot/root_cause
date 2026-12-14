# 22898: Add on MatrixSymbol and AppliedUndef does not raise TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22898](https://github.com/sympy/sympy/issues/22898) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2022-01-21 |
| **Updated** | 2022-02-23 |

## Body

Hey,

I was trying to build an expression and ran into multiple problems. I made a post on [stack-overflow](https://stackoverflow.com/questions/70792062/questions-around-sympy-undeffunction-and-matmul-dotproduct) about it.

One of the questions (Q2) could be considered a issue that's why I open this here. I will extract the relevant code here:

```python
from sympy import MatrixSymbol
from sympy import Symbol
from sympy import Function
from sympy import Add

n = Symbol('n', integer=True, positiv=True)
m = Symbol('m', integer=True, positiv=True)
y = MatrixSymbol('y', m, 1)
x = MatrixSymbol('x', n, 1)
K = Function('K')  # should be a function from R^n to R^m

# Why is it that Add(...).doit() works but ... + ... not
works = Add(y, K(x)).doit()
print(f"works: {works}")
try:
    _ = y + K(x)
except TypeError as e:
    print(f"Addition fails for MatrixSymbol {y} and AppliedUndef "
            f"{K(x)} due to: {e}")
```

I always thought `__add__` and `Add(...).doit()` execute the same code at the end of the day. But apparently that is not the case here.

Also if anyone has comments about the other questions in the stack-overflow post especially Q4 please let me know.

